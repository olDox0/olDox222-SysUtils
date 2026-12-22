# Runbook — testes de comunicação ORN ↔ doxcom (N2 e N3)

Pré-requisito: N0/N1 já verdes (rodam em qualquer máquina, sem modelo):

    python -m pytest test_doxcom_characterization.py test_doxcom_channel_fixes.py test_doxcom_firewall.py test_doxcom_orn_comm.py -q

Regra de sessão (blitzplan v2 §1): cada bloco começa com `cd /d` do repo dono; comandos SYS no repo SysUtils, comandos ORN no repo ORN.

## 0. Os dois PCs (Amaranth e Bluebaby)

**Os dois nós precisam estar no MESMO commit**: o handshake compara o commit do repo e responde `SHA_DRIFT` se diferir. Enquanto o PR do `orn-ask` não for mergeado, use a branch `feat/orn-ask` nos dois; depois do merge, `main` nos dois.

    cd /d <repo SysUtils>
    git fetch origin && git checkout feat/orn-ask && git pull
    git rev-parse --short HEAD              (anote: tem que ser igual nos dois PCs)

**Shim `sysutils.cmd`** (use-o em todos os comandos abaixo e no painel). NÃO use `python -m cli.main`: o bloco `__main__` do `cli/main.py` roda um auto-teste a cada chamada, apaga o `PORT_MANIFEST` e cria/remove `test_syntax_check.py` no diretório atual. Crie `C:\Tools\sysutils.cmd` (e ponha `C:\Tools` no PATH, ou chame pelo caminho completo):

    @echo off
    cd /d "<repo SysUtils>"
    "<repo SysUtils>\venv\Scripts\python.exe" -c "from cli.main import main; main()" %*

(Ajuste o caminho do python se o venv do repo tiver outro nome.) Depois:

    sysutils doxnet provision --name <amaranth|bluebaby>
    sysutils doxnet firewall --migrate            (dry-run: mostra o plano)
    sysutils doxnet firewall --migrate --apply    (só se o plano fizer sentido; pede UAC)
    sysutils doxnet doctor                        (esperado: "nó saudável")

Checagem rápida de que o código certo está ativo: `sysutils doxnet --help` deve listar `provision`, `doctor` e `orn-ask`.

## 1. Bluebaby — host ORN

O bridge e o `NativeLLMBridge` estão na branch `research/numpyless-llama-backend` do repo ORN (não na `main`).

    cd /d <repo ORN>
    git checkout research/numpyless-llama-backend && git pull
    echo teste > %TEMP%\r.txt
    python scripts\orn_panel_bridge.py --req %TEMP%\r.txt --resp %TEMP%\o.txt --tokens 32 --direct
    type %TEMP%\o.txt                      (esperado: texto do Qwen, não "ERROR:")

Contrato `%USERPROFILE%\.doxoade\orn_panel.json` com `python`, `bridge`, `workdir` (os 3 caminhos precisam existir):

    {"python": "...\\python.exe", "bridge": "...\\scripts\\orn_panel_bridge.py", "workdir": "<repo ORN>", "direct": true}

Subir o nó:

    cd /d <repo SysUtils>
    sysutils doxnet run --name bluebaby

## 2. N2 — loopback com ORN real (no Bluebaby, orn-server DESLIGADO)

    cd /d <repo SysUtils>
    python test_orn_communication.py bluebaby

DoD: 5/5 "Resposta recebida"; log do nó com `[ORN] RESP ... em ~1-3s`.

## 3. N3 — Amaranth → Bluebaby

Primeiro por IP fixo (broadcast não atravessa Tailscale/VPN), depois por codinome:

    cd /d <repo SysUtils>
    python test_orn_communication.py bluebaby <IP-do-Bluebaby>
    python test_orn_communication.py bluebaby

DoD: 5/5; latência ≤ 5s; sem janela de console.

## 3b. D1 — `orn-ask` (o que o painel Doxly chama)

    echo Explique recursao em 1 frase > %TEMP%\r.txt
    sysutils doxnet orn-ask bluebaby --host-ip <IP> --req %TEMP%\r.txt --resp %TEMP%\o.txt --tokens 32
    type %TEMP%\o.txt

Sucesso: exit 0 e texto no `--resp`. Erro: arquivo com `ERROR: <CODE>: <msg>` e exit 2 (SHA) · 3 (peer/discovery) · 4 (timeout) · 5 (quota) · 6 (servidor/bridge) · 7 (protocolo).

## 3c. Painel Doxly no Amaranth (modo relay)

O painel vive no repo Doxoade (branch `feat/doxly-orn-relay-panel`). No Amaranth NÃO há ORN: o painel chama `orn-ask`, que fala com o Bluebaby.

1. Use o mesmo shim `C:\Tools\sysutils.cmd` da seção 0 (o painel chama `"<shim>" doxnet orn-ask ...`).

2. Contrato `%USERPROFILE%\.doxoade\orn_panel.json` no Amaranth (barras duplas no JSON):

       {"mode":"relay","host_codename":"bluebaby","host_ip":"<IP Tailscale do Bluebaby>","sysutils":"C:\\Tools\\sysutils.cmd"}

   `host_ip` é opcional (sem ele usa discovery por broadcast, que não atravessa Tailscale). `workdir` é opcional.
3. `sysutils doxnet provision` (cria `~/.doxoade/orn_panel`, onde o painel grava o pedido).
4. No Lite XL: Alt+I → pergunta → Enter. Cabeçalho mostra `relay→bluebaby`; após uma resposta, `ON`.
5. Erro: aparece `❌ CODIGO: mensagem`, o cabeçalho vira `PARADO (CODIGO)` e **não há retry**. Corrija a causa e rode o comando `doxoade:orn-rearm` (paleta).

No Bluebaby o nó precisa estar rodando (`doxnet run --name bluebaby`) e com o contrato local do bridge (seção 1).

## 4. Matriz de falhas (F4) — cada linha deve dar o código nomeado, sem travar

| Provocar | Código esperado |
|---|---|
| Parar o nó no Bluebaby (Ctrl+C) | `PEER_GONE` |
| Commit diferente nos dois nós | `SHA_DRIFT` (mensagem manda dar `git pull`) |
| Firewall fechado na porta 47881 | `TIMEOUT` (com dica de firewall) |
| Apagar/estragar `orn_panel.json` | `SERVER_OFFLINE` |
| Prompt > 256 KB | `QUOTA` |
| Bridge travado além do `timeout_s` | `TIMEOUT` |

## Rollback

Base antes do rename: commit `a0fbbed` (tag local `pre-rename-doxcom`; o rename já está na `main` pelo PR #2). Firewall: `doxnet firewall --migrate` imprime os comandos de volta.

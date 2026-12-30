# 🧠 Doxoade Intelligence Report

**Target:** `Projeto SysUtils`
**Generated:** 2026-12-17T01:31:13.586781+00:00
**Focus:** NONE

## 📊 Project Summary

- **Files Scanned:** 19
- **Files in Report:** 19
- **Avg Complexity:** 15.84
- **Debt Tags:** 0
- **Graph Edges:** 0 (Depth: 1)

## 🏛️ God Glossary

- **Zeus**: ⚡ Kernel / Orquestrador / Root. Controla permissões e roteamento (CLI, __main__).
- **Hera**: 🦚 Consistência / Contratos / Estado. Mantém a integridade de dados inter-sistemas.
- **Poseidon**: 🌊 Streams / I/O / Caos controlável. Lida com I/O de arquivos e redes.
- **Hades**: 💀 Persistência / Arquivamento. Armazena histórico e logs profundos (banco de dados, cache).
- **Atena**: 🦉 Estratégia / Arquitetura. Define design patterns e lógica de análise profunda.
- **Ares**: ⚔️ Força Bruta / Hack. Ofensiva, scripts rígidos e de execução agressiva (segurança, check).
- **Apolo**: ☀️ Ordem / Código Limpo. Responsável por UI/UX clara no terminal (display, telemetry).
- **Ártemis**: 🏹 Ferramentas Autônomas. Espírito original do Doxoade, independência e precisão.
- **Hefesto**: 🔨 Construção / Engenharia. Build systems, compilação C/Cython (Vulcan).
- **Hermes**: 🪽 Comunicação. APIs, bridges inter-sistemas (integração, middlewares).
- **Dionísio**: 🍷 Caos Criativo. Prototipagem, laboratórios de experimentação, documentação.
- **Rá**: ☀️ Loop Principal. Fonte de energia, clock do sistema.
- **Osíris**: 🌱 Persistência e Renascimento. Snapshots e recovery.
- **Ísis**: ✨ Integração. Magia de juntar partes quebradas (Middlewares).
- **Hórus**: 🦅 Observabilidade. O olho que tudo vê (Telemetria, Chronos).
- **Ma'at**: ⚖️ Ordem e Invariantes. O que nunca pode quebrar (Asserções, auditoria).
- **Anúbis**: 🐺 Validação e Auditoria. O juiz que decide o que passa ou morre (check, security).
- **Thoth**: 📖 Linguagem e Lógica. AST Parsers, Inteligência Simbólica.
- **Set**: 🏜️ Entropia. Falhas esperadas, inputs maliciosos. O sistema maduro espera por Set.
- **Vulcan**: 🔥 Metalurgia Nativa. Compilação C/Cython de alta performance.

## 🗺️ Codebase Map

### ⚡ [Dionísio] `android_sys/A2MS.md`
- **Complexity:** 9 | **Status:** stable_md
- **Functions:** A2MS — Android Audio Management System, 1. Arquitetura e Limitações (ProDeNov 0.x), Tier 1 — Sandbox Nativo (100% Self-Contained), Tier 2 — Shizuku / ADB (Observabilidade Profunda), 2. CLI — Gerenciamento e Reversibilidade, Comandos Principais:, 3. SysUtils Mobile (App Android), Diagnóstico Shizuku, 4. Próximos Passos (Fora do Escopo Atual)

```markdown
# A2MS — Android Audio Management System
**Status:** Base Consolidada (RIT-A & RIT-B concluídos)
**Módulos:** `android_sys/core/audio_*`, `android_sys/templates/benzaiten_shell`
## 1. Arquitetura e Limitações (ProDeNov 0.x)
O ecossistema de áudio do Android é dividido em duas camadas de acesso:
### Tier 1 — Sandbox Nativo (100% Self-Contained)
*   **Como funciona:** Usa a API nativa `AudioManager` dentro do próprio app.
*   **O que vê:** `isMusicActive`, volumes de stream, modo de áudio, ringer mode.
*   **Limitação:** O Android proíbe que um app veja o foco de áudio de *outros* apps.
*   **Uso:** App Mobile (SysUtils Mobile) e lógica de sobrevivência.
### Tier 2 — Shizuku / ADB (Observabilidade Profunda)
*   **Como funciona:** Usa `appops` e `dumpsys audio` via shell (PC via ADB ou Mobile via Shizuku).
*   **O que vê:** Pilha de foco completa (quem está com `GAIN`, `LOSS`, `DUCK`).
*   **Limitação:** Requer app externo (Shizuku) ou PC conectado. Não é self-contained.
*   **Uso:** CLI (`sysutils android audio`).
## 2. CLI — Gerenciamento e Reversibilidade
O CLI permite manipular o `TAKE_AUDIO_FOCUS` via ADB. A regra empírica descoberta:
*   Apps como **VLC** toleram `ignore` (continuam tocando).
*   Apps como **Vivaldi / Firefox** quebram com `ignore` (param de tocar). Para eles, usar `allow`.
### Comandos Principais:
*   `sysutils android audio patch --apps <pkg> --mode mix --apply`
    *   Aplica `ignore` no pacote. Tira snapshot automático antes.
*   `sysutils android audio restore --apps <pkg>`
    *   Devolve para `allow` (comportamento padrão).
*   `sysutils android audio snapshot --apps <pkg>`
    *   Salva o estado atual em `data/audio_state/last_snapshot.json`.
*   `sysutils android audio verify`
    *   Compara o estado atual com o último snapshot.
*   `sysutils android audio rollback`
    *   Reverte todos os pacotes ao estado do snapshot.
*   `sysutils android audio history`
    *   Lê o log JSONL de operações (audit trail).
*   `sysutils android audio probe`
    *   Lê o `dumpsys audio` via ADB e mostra a pilha atual.
## 3. SysUtils Mobile (App Android)
O app é construído sem Gradle via `sysutils android build --apply`.
*   **MainActivity.java:** Contém a ponte `HermesBridge` e o monitor de áudio (Handler de 2s).
*   **Interface:** `assets/index.html` com design escuro e `dx_bridge.js`.
*   **Dependências:** JARs do Shizuku são baixados automaticamente pelo `sdk_installer.py` e injetados via classpath no `javac`.
### Diagnóstico Shizuku
Se o status estiver `NOT_RUNNING`, use o botão "🩺 Diagnóstico Shizuku" no app. Ele mostrará se o pacote Shizuku está instalado e se o Binder está ativo.
## 4. Próximos Passos (Fora do Escopo Atual)
1.  Instalar o app Shizuku no celular para ativar o Tier 2 no Mobile.
2.  Refinar o parser do `dumpsys audio` para o padrão da Samsung (One UI Core).
3.  Adicionar controle de volume (Tier 1) na UI do app.
```

### ⚡ [Dionísio] `android_sys/blitzplan_android_dev_env.md`
- **Complexity:** 52 | **Status:** stable_md
- **Functions:** [BLITZPLAN & BLUEPRINT: INFRAESTRUTURA ANDROID / BENZAITEN NEOGUI], 0. Avaliação de Complexidade (ProDeNov 0.x), 1. Planejamento & Análise de Viabilidade (ProDeNov 1.x), 1.1. Contexto e Motivação Técnica, 1.2. Planos de Contingência (ProDeNov 1.2.1), 2. Topologia & Placeholders do Módulo `android_sys` (ProDeNov 2.x), 3. Especificação Técnica dos Componentes (ProDeNov 2.1 & 3.x), 3.1. O Pipeline Cirúrgico de Build (Sem Gradle / Sem Android Studio), 3.2. Esboço dos Placeholders Principais, Placeholder 1: `android_sys/core/sdk_installer.py`, android_sys/core/sdk_installer.py, URL das Command-Line Tools oficiais headless da Google (~120 MB), Placeholder 2: `android_sys/core/apk_builder.py`, android_sys/core/apk_builder.py, Placeholder 3: `android_sys/core/hermes_android.py`, android_sys/core/hermes_android.py, 4. Diagnóstico Forense & Rastreabilidade (ProDeNov 3.1.4), 5. Roteiro de Implementação & RIT (Ritual de Testes — ProDeNov 5.6), [DOX-NEXUS: ROTEIRO DE IMPLEMENTAÇÃO E TESTAGEM (RIT 1 & RIT 2)], 0. Matriz de Complexidade Preliminar (ProDeNov 0.x)

````markdown
# [BLITZPLAN & BLUEPRINT: INFRAESTRUTURA ANDROID / BENZAITEN NEOGUI]
**Projeto:** `Projeto SysUtils` / `Doxoade Benzaiten`  
**Conformidade:** `ProDeNov` (Protocolo de Desenvolvimento Novíssimo — Seções 0 a 7)  
**Ambiente:** Windows 10/11 (Amaranth: Celeron N2808 2GB RAM; Bluebaby: i5-1235U 12 Threads) ➔ Android Target (Termux / Wireless ADB).
---
## 0. Avaliação de Complexidade (ProDeNov 0.x)
* **0.0. Thirdparty:** **Média-Alta.** Não usaremos o Android Studio nem o daemon do Gradle (que consomem 4GB a 8GB de RAM e quebrariam o Amaranth). Empregaremos ferramentas autônomas de linha de comando: `aapt2`, `d8`, `apksigner` (Android Build-Tools) e o compilador C nativo `clang` do Android NDK ou OpenJDK headless.
* **0.1. Devflow:** O fluxo precisa ser transparente: `Escrever código (C / HTML / JS) ➔ Compilar ➔ Assinar ➔ Envio Wireless ➔ Auto-Launch ➔ Scrcpy Mirror`.
* **0.2. Rabbit Hole:** **Risco Crítico.** Evitar cair na armadilha de tentar construir um ecossistema Gradle completo via CLI. O empacotamento deve ser cirúrgico: bytecode compilado para `.dex`, empacotado via `aapt2` direto no `.apk`.
* **0.3. Sensibilidade:** Alta no Amaranth (2 GB RAM). O compilador local não pode alocar heap pesada. A execução e renderização são transferidas 100% para o SoC do smartphone via Wi-Fi.
* **0.4. Revisitar:** Construir templates prontos de casca (*Shell APK*) reutilizáveis para que uma alteração em HTML/JS/C não exija reconfigurar manifestos ou chaves criptográficas.
---
## 1. Planejamento & Análise de Viabilidade (ProDeNov 1.x)
### 1.1. Contexto e Motivação Técnica
O objetivo não é apenas gerar APKs genéricos, mas viabilizar o **NeoGUI do Doxoade Benzaiten**:
* No Desktop, o Benzaiten usa `dxgui_win.c` (Webview2 / GDI / Software Render) conectado ao Python via `HermesRouter` (`__dx_send__` e `__dx_receive__`).
* No Android, o equivalente nativo perfeito é o componente **`android.webkit.WebView`** com **`addJavascriptInterface`**, permitindo rodar a mesmíssima interface HTML5/CSS3 (como o `thoth_gui.html`) trocando mensagens de mão dupla com o backend em C ou Kotlin sem reescrever a UI.
### 1.2. Planos de Contingência (ProDeNov 1.2.1)
* **Plano A (Recomendado — Benzaiten Web-Shell Cirúrgico / Headless SDK):**
  * Uma casca APK ultraleve (~800 KB) com suporte a WebView em tela cheia e offline.
  * O `SysUtils` baixa apenas as ferramentas puras de linha de comando (`aapt2`, `d8`, `android.jar`, `zipalign`, `apksigner`) totalizando menos de 100 MB.
  * Ao rodar `sysutils android build`, o sistema injeta os assets (HTML/CSS/JS do Benzaiten) e compila o APK em 3 segundos.
* **Plano B (PWA Nativo / TWA Standalone via Bubblewrap):**
  * Utilizar o motor oficial da Google (Trusted Web Activity) que encapsula a aplicação web com ícone, tela cheia, permissões e isolamento completo sem precisar tocar em código Java/Kotlin.
* **Plano C (Termux On-Device Bridge / Fallback Local):**
  * Utilizar o ambiente que você já tem no celular: compilar binários C e scripts dentro do próprio Termux usando o `clang` nativo do ARM64, controlando tudo remotamente via `sysutils android shell` ou espelhamento wireless.
---
## 2. Topologia & Placeholders do Módulo `android_sys` (ProDeNov 2.x)
```text
Projeto SysUtils/
├── bin/
│   └── android/
│       ├── adb.exe
│       ├── scrcpy.exe
│       └── build-tools/        # aapt2, d8, zipalign, apksigner, android.jar
└── android_sys/
    ├── __init__.py
    ├── cli/
    │   ├── __init__.py
    │   └── cmd_android.py      # Zeus: CLI click (build, deploy, run, bridge)
    ├── core/
    │   ├── __init__.py
    │   ├── adb_manager.py      # Conexão TCP/IP, envio wireless de APKs
    │   ├── sdk_installer.py    # Hefesto: Baixa apenas build-tools mínimos
    │   ├── apk_builder.py      # Hera/Hefesto: Pipeline aapt2 + d8 + apksigner
    │   └── hermes_android.py   # Hermes: Bridge de mensagens Python/C <-> JS Mobile
    └── templates/
        └── benzaiten_shell/    # Casca nativa minimalista do WebView
            ├── AndroidManifest.xml
            └── src/MainActivity.java
```
---
## 3. Especificação Técnica dos Componentes (ProDeNov 2.1 & 3.x)
### 3.1. O Pipeline Cirúrgico de Build (Sem Gradle / Sem Android Studio)
Em vez de baixar gigabytes de dependências, o `apk_builder.py` executa o pipeline direto:
```text
[Benzaiten HTML/CSS/JS] ──┐
[AndroidManifest.xml]   ──┼─► aapt2 compile/link ──► [resources.apk]
                          │                                │
[MainActivity.java]     ──┴─► javac ─► d8 (dex) ───────────┼─► zip / zipalign ─► apksigner ─► [app-release.apk]
```
### 3.2. Esboço dos Placeholders Principais
#### Placeholder 1: `android_sys/core/sdk_installer.py`
```python
# android_sys/core/sdk_installer.py
"""
Hefesto: Obtenção cirúrgica das ferramentas de linha de comando do Android.
Baixa apenas aapt2, d8, android.jar e apksigner (ignora Android Studio e Gradle).
"""
from __future__ import annotations
import urllib.request
import zipfile
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SDK_TOOLS_DIR = PROJECT_ROOT / "bin" / "android" / "build-tools"
# URL das Command-Line Tools oficiais headless da Google (~120 MB)
CMDLINE_TOOLS_URL = "https://dl.google.com/android/repository/commandlinetools-win-11076708_latest.zip"
def is_sdk_ready() -> bool:
    """Verifica se aapt2, d8 e android.jar estão presentes."""
    required = ["aapt2.exe", "d8.bat", "android.jar", "apksigner.jar"]
    return all((SDK_TOOLS_DIR / f).exists() for f in required)
def ensure_minimal_sdk() -> tuple[bool, str]:
    """Baixa e extrai apenas os binários vitais para compilação sem Gradle."""
    if is_sdk_ready():
        return True, f"SDK mínimo pronto em {SDK_TOOLS_DIR}"
    # Fluxo de download e extração cirúrgica...
    return True, "SDK configurado com sucesso."
```
#### Placeholder 2: `android_sys/core/apk_builder.py`
```python
# android_sys/core/apk_builder.py
"""
Hefesto: Compilador e empacotador de APKs sem Gradle.
Executa aapt2 link + javac + d8 + zipalign + apksigner.
"""
from __future__ import annotations
import subprocess
from pathlib import Path
def compile_benzaiten_apk(
    app_name: str,
    web_assets_dir: Path,
    output_apk: Path
) -> tuple[bool, str]:
    """
    Empacota uma interface web do Benzaiten dentro da casca APK nativa.
    1. Injeta web_assets_dir na pasta assets/ da casca.
    2. Compila recursos via aapt2.
    3. Gera classes.dex via d8.
    4. Assina o APK com keystore de debug local.
    """
    # Execução controlada dos binários sem travar terminal...
    return True, f"APK gerado com sucesso: {output_apk}"
```
#### Placeholder 3: `android_sys/core/hermes_android.py`
```python
# android_sys/core/hermes_android.py
"""
Hermes: Bridge de comunicação entre a interface Webview e o backend.
Replica a assinatura do HermesRouter do Benzaiten Desktop no Android.
"""
from __future__ import annotations
import json
class HermesMobileBridge:
    """
    Permite que o frontend HTML/JS envie comandos como:
    window.__dx_send__('sensor', { read: 'accel' })
    e receba respostas estruturadas sem recarregar a tela.
    """
    pass
```
---
## 4. Diagnóstico Forense & Rastreabilidade (ProDeNov 3.1.4)
O sistema de diagnóstico do `android_sys build` deve responder estritamente:
* **O quê falhou?** (Sintaxe XML no Manifesto, erro de tipos no JS ou falha de compilação `.dex`).
* **Onde?** Arquivo exato e linha do asset (`thoth_gui.html`, `MainActivity.java` ou `assets/`).
* **Quando e Quanto?** Tempo de compilação, tamanho do APK resultante e consumo de banda Wi-Fi.
* **Reversibilidade:** Caso a compilação ou deploy falhe, o último APK funcional permanece intocado e o celular mantém a versão anterior.
---
## 5. Roteiro de Implementação & RIT (Ritual de Testes — ProDeNov 5.6)
1. **RIT 1 — Fundação Headless:**
   - Criar estrutura de diretórios e validar a presença das ferramentas em `bin/android/`.
   - Adicionar o comando `sysutils android sdk setup`.
2. **RIT 2 — Casca Minimalista Benzaiten:**
   - Montar o template `benzaiten_shell` (um `MainActivity` ultraleve com `WebView` configurado para tela cheia e hardware acceleration ativado).
3. **RIT 3 — Compilação e Deploy Sem Fio:**
   - Implementar `sysutils android build --source <pasta_html>`.
   - Conectar o pipeline ao `adb install -r` via Wi-Fi e auto-abrir no celular via `scrcpy`.
4. **RIT 4 — Homologação da Ponte Hermes:**
   - Testar um botão HTML na tela do celular disparando um comando no PC pelo espelhamento.
---
Se aprovar o planejamento, avançaremos para o **RIT 1** para validar a extração do SDK cirúrgico sem instalar nenhum software pesado no Windows.
# [DOX-NEXUS: ROTEIRO DE IMPLEMENTAÇÃO E TESTAGEM (RIT 1 & RIT 2)]
**Projeto:** `Projeto SysUtils` ➔ Módulo `android_sys`  
**Conformidade:** `ProDeNov.md` (Seções 0 a 7)  
**Ambiente:** Windows 10/11 (Amaranth: Celeron N2808 2GB / Bluebaby: i5-1235U) ➔ Android 11+ (Termux / Wireless ADB)  
**Contexto de Engenharia:** Construção de infraestrutura ultraleve de compilação, empacotamento e ponte de comunicação móvel para o **NeoGUI do Doxoade Benzaiten** sem dependência do Android Studio ou do daemon do Gradle.
---
## 0. Matriz de Complexidade Preliminar (ProDeNov 0.x)
* **0.0. Thirdparty (Média):** `aapt2`, `d8`, `zipalign`, `apksigner`, `android.jar` (API 33/34). Evitar dependência de JDK completa pesada (>300 MB); priorizar ferramentas isoladas ou compilação desacoplada.
* **0.1. Devflow (Otimizado):** O ciclo de desenvolvimento deve ser contínuo:
  $$\text{Editar HTML/JS/C} \xrightarrow{\text{1 comando CLI}} \text{Gerar APK} \xrightarrow{\text{Wi-Fi}} \text{Instalar} \xrightarrow{\text{Scrcpy Auto-Launch}}$$
* **0.2. Rabbit Hole (Alerta Vermelho):** Tentar montar um parser completo de Gradle na mão é um *rabbit hole* fatal. A compilação deve usar o pipeline atômico puro do Android SDK de linha de comando.
* **0.3. Sensibilidade:** O Amaranth tem apenas **2 GB de RAM**. O pipeline de build deve consumir menos de **150 MB de RAM** de pico durante o empacotamento.
* **0.4. Revisitar:** Arquitetura desacoplada em duas partes: a *Casca Nativa* (estável, raramente muda) e os *Assets Benzaiten* (voláteis, mudam a cada edição de tela).
---
# PARTE I: PLANEJAMENTO DO RIT 1 — FUNDAÇÃO HEADLESS (SDK CIRÚRGICO)
### 1.1. Objetivo do RIT 1
Estabelecer o ferramental mínimo de compilação em `bin/android/build-tools/`, provendo comandos de auditoria e download automatizado sem que o desenvolvedor precise instalar gigabytes no sistema operacional.
### 1.2. Plano A vs. Plano B (ProDeNov 1.2.1)
* **Plano A (Headless CLI Standalone Oficial):**
  * Baixa o pacote oficial das **Android Command-Line Tools** (~120 MB) e extrai estritamente: `aapt2.exe`, `d8.bat`, `zipalign.exe`, `apksigner.bat` e um único `android.jar` (API 33).
  * Peso total em disco: **~85 MB** (em vez dos 15 GB do Android Studio).
* **Plano B (Pre-baked Core Fallback / Casca Pré-Compilada):**
  * Se o computador estiver sem internet ou o download falhar, o `SysUtils` utiliza uma casca `classes.dex` universal já forjada embutida no repositório.
  * O empacotador precisa apenas do `aapt2` e de um zip-aligner para injetar os arquivos HTML/JS na pasta `assets/`, **dispensando qualquer compilador Java/Kotlin no PC**.
### 1.3. Tabela de Previsão de Falhas do RIT 1 (ProDeNov 5.4 - Err Table)
| ID | Sintoma | Causa Raiz | Ação Preventiva / Mitigação |
| :--- | :--- | :--- | :--- |
| **E-101** | `java.exe not found` ao rodar `d8` ou `apksigner` | PC não tem JRE no PATH | Usar fallback do Java do sistema ou compilar via *Plano B* (Dex Pré-assado). |
| **E-102** | Download corrompido ou abortado por Wi-Fi | Oscilação de rede durante fetch do zip | Download em buffer com validação de hash SHA-256 e retentativa atômica. |
| **E-103** | Caminho com espaços no Windows quebra `d8.bat` | `C:\Users\Victor Alexandre\...` | Execução com argumentos em lista (`shell=False`) e caminhos via `Path.resolve()`. |
### 1.4. Tasklist do RIT 1
- [ ] Criar módulo `android_sys/core/sdk_installer.py`.
- [ ] Implementar verificação de integridade dos 4 binários-chave (`aapt2`, `d8`, `zipalign`, `android.jar`).
- [ ] Implementar comando `sysutils android sdk status` com laudo visual no terminal.
- [ ] Implementar comando `sysutils android sdk setup --dry-run` e `--apply`.
---
# PARTE II: PLANEJAMENTO DO RIT 2 — CASCA MINIMALISTA BENZAITEN (`benzaiten_shell`)
### 2.1. Objetivo do RIT 2
Projetar o template da aplicação Android que servirá de hospedeiro para qualquer interface webview do Benzaiten (como o `thoth_gui.html` ou o futuro NeoGUI), espelhando a arquitetura desktop `dxgui_win.c`.
### 2.2. Arquitetura da Casca & Mapeamento de Paridade Desktop ➔ Mobile
| Recurso | Benzaiten Desktop (`dxgui_win.c`) | Benzaiten Mobile (`benzaiten_shell`) |
| :--- | :--- | :--- |
| **Janela / Render** | Win32 HWND + Webview2 Runtime | Android `Activity` + `android.webkit.WebView` |
| **Aceleração Gráfica** | DirectComposition / GDI | Hardware Acceleration (`android:hardwareAccelerated="true"`) |
| **Armazenamento Local** | SQLite local / Sistema de Arquivos | DOM Storage / IndexedDB habilitados |
| **Bridge JS ➔ Backend** | `window.__dx_send__(action, payload)` | `@JavascriptInterface public void __dx_send__(...)` |
| **Bridge Backend ➔ JS** | `dxgui_eval_js("window.__dx_receive__(...)")` | `webView.evaluateJavascript("window.__dx_receive__(...)", null)` |
### 2.3. Plano A vs. Plano B (ProDeNov 1.2.1)
* **Plano A (Compilação On-Demand via Java + D8):**
  * O código-fonte `MainActivity.java` fica aberto na pasta de templates.
  * O `apk_builder.py` compila o Java com `javac` contra o `android.jar` e gera o `classes.dex` via `d8`.
* **Plano B (Casca Universal Dex Imutável - Zero-Compile):**
  * O `MainActivity` é compilado uma única vez e gera um `classes.dex` genérico de 18 KB.
  * Todas as aplicações móveis do Benzaiten passam a ser puramente a substituição da pasta `assets/` (HTML/CSS/JS) e a reescrita do `AndroidManifest.xml` via `aapt2 link`.
  * **Vantagem:** O tempo de build cai para **menos de 1 segundo**, ideal para o processador Celeron do Amaranth.
### 2.4. Tasklist do RIT 2
- [ ] Criar estrutura do template `android_sys/templates/benzaiten_shell/`.
- [ ] Escrever `AndroidManifest.xml` estritamente delimitado (sem permissões abusivas, tela cheia, rotação adaptativa).
- [ ] Escrever `MainActivity.java` implementando o contrato `HermesMobileBridge` (`__dx_send__` e `__dx_receive__`).
- [ ] Criar o injetor de assets (`index.html`, estilos e scripts).
- [ ] Validar a paridade do bridge com o `HermesRouter.py` existente no desktop.
---
# PARTE III: ESBOÇO DOS PLACEHOLDERS (ProDeNov 2.x)
Os arquivos a seguir definem o contrato estrutural das duas fases, contendo cabeçalhos relativos, docstrings de responsabilidade e imports declarativos.
### Placeholder 1: `android_sys/core/sdk_installer.py`
```python
# -*- coding: utf-8 -*-
# android_sys/core/sdk_installer.py
"""
Hefesto: Gerenciador de Instalação e Auditoria do Android SDK Mínimo (Headless).
Responsável pela aquisição cirúrgica de aapt2, d8, zipalign e android.jar
sem necessidade de instalação do Android Studio ou do daemon do Gradle.
"""
from __future__ import annotations
import os
import sys
import shutil
import urllib.request
import zipfile
from pathlib import Path
from typing import Dict, Tuple
# Constantes de Topologia
PROJECT_ROOT = Path(__file__).resolve().parents[2]
BIN_ANDROID_DIR = PROJECT_ROOT / "bin" / "android"
BUILD_TOOLS_DIR = BIN_ANDROID_DIR / "build-tools"
# URLs oficiais e fixas dos binários headless
AAPT2_STANDALONE_URL = "https://dl.google.com/dl/android/maven2/com/android/tools/build/aapt2/8.2.2-10154469/aapt2-8.2.2-10154469-windows.jar"
COMMANDLINE_TOOLS_URL = "https://dl.google.com/android/repository/commandlinetools-win-11076708_latest.zip"
def get_required_tools() -> Dict[str, Path]:
    """Retorna o dicionário de ferramentas essenciais para build sem Gradle."""
    return {
        "aapt2": BUILD_TOOLS_DIR / "aapt2.exe",
        "d8": BUILD_TOOLS_DIR / "d8.bat",
        "zipalign": BUILD_TOOLS_DIR / "zipalign.exe",
        "apksigner": BUILD_TOOLS_DIR / "apksigner.bat",
        "android_jar": BUILD_TOOLS_DIR / "android.jar",
    }
def audit_sdk_tools() -> Dict[str, bool]:
    """Inspeciona o disco e verifica quais ferramentas estão presentes e executáveis."""
    tools = get_required_tools()
    return {name: path.exists() and path.stat().st_size > 1024 for name, path in tools.items()}
def is_sdk_ready() -> bool:
    """Retorna True se todo o kit cirúrgico estiver pronto para compilação."""
    return all(audit_sdk_tools().values())
def install_minimal_sdk(dry_run: bool = True) -> Tuple[bool, str]:
    """
    Executa o download e instalação cirúrgica dos componentes necessários.
    Suporta salvaguarda dry-run obrigatória (ProDeNov 5.3).
    """
    # Fluxo a ser implementado no RIT 1
    raise NotImplementedError("Implementação controlada no RIT 1.")
```
### Placeholder 2: `android_sys/core/apk_builder.py`
```python
# -*- coding: utf-8 -*-
# android_sys/core/apk_builder.py
"""
Hefesto / Hera: Motor de Compilação e Empacotamento Autônomo de APKs Benzaiten.
Executa o pipeline atômico:
  1. aapt2 compile/link (Manifesto + Recursos)
  2. d8 (Conversão Java Bytecode ➔ classes.dex)
  3. Injeção de Assets HTML/JS/CSS do Benzaiten
  4. zipalign (Alinhamento de 4 bytes)
  5. apksigner (Assinatura com chave de debug criptográfica)
"""
from __future__ import annotations
import subprocess
import os
import shutil
from pathlib import Path
from typing import Tuple, Optional
from android_sys.core import sdk_installer
PROJECT_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_DIR = PROJECT_ROOT / "android_sys" / "templates" / "benzaiten_shell"
BUILD_CACHE_DIR = PROJECT_ROOT / "data" / "android_build"
def preflight_build_check(source_html_dir: Path) -> Tuple[bool, str]:
    """
    Valida a existência dos assets de frontend e integridade das ferramentas.
    Responde: O quê, Onde e Por quê antes de disparar o compilador.
    """
    if not sdk_installer.is_sdk_ready():
        return False, "Ferramentas do SDK incompletas. Execute 'sysutils android sdk setup'."
    if not source_html_dir.exists() or not (source_html_dir / "index.html").exists():
        return False, f"Diretório fonte '{source_html_dir}' não contém um 'index.html' válido."
    return True, "Preflight de build aprovado."
def build_benzaiten_apk(
    app_name: str,
    package_id: str,
    source_html_dir: Path,
    output_apk: Path,
    use_prebaked_dex: bool = True,
    dry_run: bool = False
) -> Tuple[bool, str]:
    """
    Executa o pipeline completo de compilação sem intervenção de IDE externa.
    """
    # Fluxo a ser implementado no RIT 2
    raise NotImplementedError("Implementação controlada no RIT 2.")
```
### Placeholder 3: `android_sys/templates/benzaiten_shell/AndroidManifest.xml`
```xml
<!-- android_sys/templates/benzaiten_shell/AndroidManifest.xml -->
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.doxoade.benzaiten"
    android:versionCode="1"
    android:versionName="1.0.0">
    <uses-sdk android:minSdkVersion="24" android:targetSdkVersion="34" />
    <!-- Permissões mínimas para inter-operabilidade local / dev -->
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <application
        android:label="Benzaiten NeoGUI"
        android:hardwareAccelerated="true"
        android:usesCleartextTraffic="true"
        android:theme="@android:style/Theme.NoTitleBar.Fullscreen">
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|keyboardHidden">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
```
### Placeholder 4: `android_sys/templates/benzaiten_shell/src/MainActivity.java`
```java
/* android_sys/templates/benzaiten_shell/src/MainActivity.java */
package com.doxoade.benzaiten;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.util.Log;
/**
 * Benzaiten Mobile Shell: Hospedeiro de UI ultraleve.
 * Espelha a funcionalidade do dxgui_win.c / HermesRouter no Android.
 */
public class MainActivity extends Activity {
    private WebView webView;
    private static final String TAG = "BenzaitenMobile";
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        webView = new WebView(this);
        WebSettings settings = webView.getSettings();
        // Habilitações vitais para UI reativa sem lag
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(true);
        // Bridge Hermes Mobile: JS chama window.__dx_native__.send(...)
        webView.addJavascriptInterface(new HermesBridge(), "__dx_native__");
        webView.setWebViewClient(new WebViewClient());
        webView.setWebChromeClient(new WebChromeClient());
        // Carrega o app empacotado nos assets locais
        webView.loadUrl("file:///android_asset/index.html");
        setContentView(webView);
    }
    public class HermesBridge {
        @JavascriptInterface
        public void send(String payload) {
            Log.d(TAG, "Hermes Message Received: " + payload);
            // Ponto de integração: redirecionamento para o sistema local ou ADB
        }
    }
}
```
---
# PARTE IV: RITUAL DE TESTES & HOMOLOGAÇÃO (RIT Loop — ProDeNov 5.6)
Seguindo o princípio de testagem calma e sem *development hell* (`Discussão ➔ Implementação ➔ Teste ➔ Validação`):
```text
[RIT 1: Ferramental]
   1. Executar: sysutils android sdk status
      - Confirmação visual do checklist das 5 ferramentas essenciais.
   2. Executar: sysutils android sdk setup
      - Baixa as ferramentas e confirma ausência de erros no PATH/diretórios.
[RIT 2: Casca e Compilação]
   3. Executar: sysutils android build --test-shell
      - Gera o primeiro APK teste (menos de 1 MB) na pasta data/android_build/.
   4. Executar: sysutils android deploy
      - Envia o APK pelo ar (Wi-Fi) para o celular 192.168.18.105 e abre a tela via Scrcpy.
```
Com esta base delimitada e validada segundo os cânones do `ProDeNov`, podemos avançar para a **codificação do RIT 1** com total segurança e clareza de escopo.
````

### ⚡ [Zeus] `android_sys/cli/cmd_android.py`
- **Complexity:** 31 | **Status:** stable
- **Functions:** cli, sdk_group, cmd_sdk_status, cmd_install_jdk, cmd_sdk_setup, cmd_pair, cmd_connect, cmd_mirror, cmd_otg, cmd_devices, cmd_build, cmd_run, audio_group, cmd_audio_patch, cmd_audio_restore, cmd_audio_probe, cmd_audio_monitor, cmd_audio_apps, cmd_telemetry, on_event

```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import click
from pathlib import Path
from android_sys.core import (
    installer, adb_manager, scrcpy_runner, sdk_installer, apk_builder, audio_policy,
    audio_monitor, hermes_android
)
@click.group(name="android")
def cli(): pass
@cli.group("sdk")
def sdk_group(): pass
@sdk_group.command("status")
def cmd_sdk_status():
    click.secho("\n" + "=" * 75, fg="cyan")
    click.secho(" 🛡️  AUDITORIA FORENSE: ANDROID SDK HEADLESS (SEM GRADLE)", fg="cyan", bold=True)
    click.secho("=" * 75, fg="cyan")
    audit = sdk_installer.audit_sdk_tools()
    click.echo(f"  {'FERRAMENTA':<15} | {'STATUS':<10} | {'TAMANHO':>10} | CAMINHO")
    click.echo("  " + "-" * 71)
    for name, info in audit.items():
        cor = "green" if "✔" in info["status"] else "yellow" if "⚠" in info["status"] else "red"
        status_styled = click.style(info["status"], fg=cor, bold=True)
        click.echo(f"  {name:<15} | {status_styled:<19} | {info['size_formatted']:>10} | {info['path']}")
    click.echo("=" * 75)
    if sdk_installer.is_sdk_ready(): click.secho("✔ [PRONTO] Todas as ferramentas essenciais para build estão operacionais!\n", fg="green", bold=True)
    else: click.secho("⚠ [INCOMPLETO] Execute 'sysutils android sdk setup' para simular ou '--apply' para baixar.\n", fg="yellow")
@sdk_group.command("install-jdk")
def cmd_install_jdk():
    ok, msg = sdk_installer.install_minimal_jdk_via_jlink()
    click.secho(f"[{'OK' if ok else 'FALHA'}] {msg}", fg="green" if ok else "red")
@sdk_group.command("setup")
@click.option("--apply", "apply_changes", is_flag=True, help="Efetua o download real. Sem isto roda em Dry-Run seguro.")
def cmd_sdk_setup(apply_changes: bool):
    modo = "EXECUÇÃO REAL" if apply_changes else "DRY-RUN (Simulação Segura)"
    click.secho(f"\n[*] Iniciando procedimento de setup do SDK Headless [{modo}]...", fg="cyan", bold=True)
    ok, msg, logs = sdk_installer.install_minimal_sdk(apply_changes=apply_changes)
    for l in logs: click.echo(f"  {l}")
    if ok:
        cor = "green" if apply_changes else "cyan"
        click.secho(f"\n[{'SUCESSO' if apply_changes else 'SIMULAÇÃO OK'}] {msg}", fg=cor, bold=True)
        if not apply_changes:
            click.secho("👉 Para autorizar o download cirúrgico dos ~83 MB, execute:", fg="yellow")
            click.secho("   sysutils android sdk setup --apply\n", fg="yellow", bold=True)
    else: click.secho(f"\n✘ [FALHA] {msg}\n", fg="red", bold=True)
@cli.command("pair")
@click.argument("target", required=False)
@click.argument("code", required=False)
def cmd_pair(target: str | None, code: str | None):
    installer.ensure_binaries()
    if not target: target = click.prompt("Digite o IP:Porta da caixa de pareamento (ex: 192.168.18.105:45817)")
    if not code: code = click.prompt("Digite o código de pareamento de 6 dígitos (ex: 271711)")
    click.secho(f"[*] Pareando com {target}...", fg="cyan")
    ok, msg = adb_manager.pair_device(target, code)
    if ok:
        click.secho(f"\n✔ [SUCESSO] Celular pareado com sucesso!", fg="green", bold=True)
        click.echo("👉 1. Feche a caixa de pareamento no celular.")
        click.echo("👉 2. Veja a porta principal na tela de Depuração sem fio.")
        ip = target.split(":")[0]
        click.secho(f"👉 3. Execute: sysutils android connect {ip}:<PORTA_PRINCIPAL>\n", fg="yellow", bold=True)
    else: click.secho(f"\n✘ [FALHA] {msg}", fg="red")
@cli.command("connect")
@click.argument("target", required=False)
def cmd_connect(target: str | None):
    installer.ensure_binaries()
    if not target:
        cfg = adb_manager.load_config()
        last_ip = cfg.get("last_ip", "192.168.18.105")
        target = click.prompt("Digite a porta (ou IP:porta)", default=f"{last_ip}:5555")
    click.secho(f"[*] Conectando ao Android em {target}...", fg="cyan")
    ok, msg = adb_manager.connect_device(target)
    if ok:
        click.secho(f"✔ [CONECTADO] {msg}", fg="green", bold=True)
        click.echo("👉 Para abrir a tela no PC: sysutils android mirror")
    else: click.secho(f"✘ [FALHA] {msg}", fg="red")
@cli.command("mirror")
@click.option("--fps", default=60, show_default=True, help="Taxa de quadros máxima.")
@click.option("--size", default=1024, show_default=True, help="Resolução máxima.")
@click.option("--pc-audio", is_flag=True, help="Envia áudio para o PC (Padrão: mantém no celular).")
def cmd_mirror(fps: int, size: int, pc_audio: bool):
    installer.ensure_binaries()
    devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[ERRO] Nenhum celular conectado. Conecte primeiro com 'sysutils android connect'.", fg="red")
        return
    target = devs[0]
    click.secho(f"[*] Espelhando {target} ({fps} FPS) | Áudio no Celular...", fg="cyan")
    proc = scrcpy_runner.start_scrcpy(target, mode="mirror", max_fps=fps, max_size=size, forward_audio=pc_audio)
    proc.wait()
@cli.command("otg")
def cmd_otg():
    installer.ensure_binaries()
    devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[ERRO] Nenhum celular conectado.", fg="red")
        return
    target = devs[0]
    click.secho(f"[*] Modo KVM ativo em {target} (Zero uso de CPU/Vídeo)...", fg="cyan")
    proc = scrcpy_runner.start_scrcpy(target, mode="otg")
    proc.wait()
@cli.command("devices")
def cmd_devices():
    installer.ensure_binaries()
    devs = adb_manager.get_connected_devices()
    click.echo("\n--- DISPOSITIVOS ANDROID CONECTADOS ---")
    if not devs: click.secho("  ○ Nenhum aparelho conectado via Wi-Fi.", fg="yellow")
    for d in devs: click.secho(f"  ● {d} (Ativo)", fg="green", bold=True)
    click.echo("---------------------------------------\n")
@cli.command("build")
@click.option("--source", "src_dir", type=click.Path(exists=True, file_okay=False), default=None,
              help="Diretório de assets HTML/JS customizados. Padrão: template Benzaiten.")
@click.option("--out", "out_file", type=click.Path(dir_okay=False), default=None,
              help="Caminho de saída do APK gerado.")
@click.option("--apply", "apply_changes", is_flag=True, help="Efetua o build real. Padrão: Dry-Run seguro.")
@click.option("--require-shizuku", is_flag=True, help="Baixa libs Shizuku (só se o app usar)")
def cmd_build(src_dir, out_file, apply_changes, require_shizuku):
    modo = "EXECUÇÃO REAL" if apply_changes else "DRY-RUN (Simulação)"
    click.secho(f"\n[*] Iniciando pipeline de build Benzaiten NeoGUI [{modo}]...", fg="cyan", bold=True)
    source_path = Path(src_dir) if src_dir else None
    dest_path = Path(out_file) if out_file else None
    ok, msg, logs = apk_builder.build_apk(
        source_assets_dir=source_path,
        output_apk=dest_path,
        dry_run=not apply_changes,
    )
    for l in logs: click.echo(f"  {l}")
    if ok:
        cor = "green" if apply_changes else "cyan"
        click.secho(f"\n[{'SUCESSO' if apply_changes else 'SIMULAÇÃO OK'}] {msg}", fg=cor, bold=True)
        if not apply_changes: click.secho("👉 Para efetivar a geração do APK, execute: sysutils android build --apply\n", fg="yellow", bold=True)
    else: click.secho(f"\n✘ [FALHA] {msg}\n", fg="red", bold=True)
@cli.command("run")
@click.option("--source", "src_dir", type=click.Path(exists=True, file_okay=False), default=None,
              help="Diretório de assets customizados.")
def cmd_run(src_dir: str | None):
    click.secho("\n🚀 [AUTO-RUN] Disparando pipeline completo de desenvolvimento móvel...", fg="cyan", bold=True)
    source_path = Path(src_dir) if src_dir else None
    ok_b, msg_b, logs_b = apk_builder.build_apk(source_assets_dir=source_path, dry_run=False)
    if not ok_b:
        click.secho(f"✘ [FALHA NO BUILD] {msg_b}", fg="red")
        return
    apk_path = Path(apk_builder.BUILD_DIR / "benzaiten_app.apk")
    click.secho(f"✔ [BUILD OK] {apk_path.name} pronto para envio.", fg="green")
    devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[!] Celular desconectado. Tentando reconexão Wi-Fi...", fg="yellow")
        adb_manager.connect_device("192.168.18.105")
        devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[ERRO] Não foi possível localizar o celular na rede Wi-Fi. Conecte com 'sysutils android connect'.", fg="red")
        return
    target = devs[0]
    click.secho(f"[*] Instalando {apk_path.name} em {target} pelo ar...", fg="cyan")
    adb_manager.run_adb(["-s", target, "uninstall", "com.doxoade.benzaiten"])
    click.secho(f"[*] Instalando {apk_path.name} em {target} pelo ar...", fg="cyan")
    ok_i, msg_i = adb_manager.install_apk(target, apk_path)
    if not ok_i:
        click.secho(f"✘ [FALHA NA INSTALAÇÃO] {msg_i}", fg="red")
        return
    click.secho("✔ [INSTALADO] Iniciando espelhamento de tela e áudio no celular...", fg="green", bold=True)
    adb_manager.run_adb(["-s", target, "shell", "monkey", "-p", "com.doxoade.benzaiten", "-c", "android.intent.category.LAUNCHER", "1"])
    proc = scrcpy_runner.start_scrcpy(target, mode="mirror", max_fps=60, max_size=1024, forward_audio=False)
    proc.wait()
@cli.group("audio")
def audio_group(): pass
@audio_group.command("patch")
@click.option("--apps", "-a", required=True,
              help="Pacotes separados por vírgula (ex: com.spotify.music,com.google.android.youtube).")
@click.option("--mode", type=click.Choice(audio_policy.AUDIO_MODES),
              default="mix", show_default=True,
              help="mix=paralelismo total; duck=abaixa volume; exclusive=padrão Android.")
@click.option("--apply", "apply_changes", is_flag=True,
              help="Efetua a alteração real via ADB. Sem isto, DRY-RUN.")
def cmd_audio_patch(apps: str, mode: str, apply_changes: bool):
    pkg_list = [p.strip() for p in apps.split(",") if p.strip()]
    modo_str = "EXECUÇÃO REAL" if apply_changes else "DRY-RUN"
    click.secho(f"\n[*] AudioPatch [{modo_str}] modo='{mode}' pacotes={pkg_list}", fg="cyan", bold=True)
    ok, msg, logs = audio_policy.apply_audio_policy(
        packages=pkg_list, mode=mode, dry_run=not apply_changes
    )
    for l in logs: click.echo(f"  {l}")
    cor = "green" if ok and apply_changes else ("cyan" if ok else "red")
    click.secho(f"\n[{'OK' if ok else 'FALHA'}] {msg}\n", fg=cor, bold=True)
@audio_group.command("restore")
@click.option("--apps", "-a", required=True, help="Pacotes a reverter (separados por vírgula).")
def cmd_audio_restore(apps: str):
    pkg_list = [p.strip() for p in apps.split(",") if p.strip()]
    click.secho(f"\n[*] Restaurando foco padrão para {pkg_list}...", fg="cyan")
    ok, msg, logs = audio_policy.restore_audio_policy(pkg_list)
    for l in logs: click.echo(f"  {l}")
    click.secho(f"\n[{'OK' if ok else 'FALHA'}] {msg}\n",
                fg="green" if ok else "red", bold=True)
@audio_group.command("probe")
def cmd_audio_probe():
    click.secho("\n🔍 AudioProbe — Pilha de Foco Atual", fg="cyan", bold=True)
    holders = audio_policy.list_active_focus_holders()
    click.echo(audio_policy.format_probe_report(holders))
@audio_group.command("monitor")
@click.option("--interval", default=1.0, show_default=True, type=float,
              help="Intervalo de polling (segundos).")
@click.option("--duration", default=60.0, show_default=True, type=float,
              help="Duração total do monitoramento (segundos).")
def cmd_audio_monitor(interval: float, duration: float):
    click.secho(f"\n👁  AudioMonitor [{duration}s @ {interval}s]...", fg="cyan", bold=True)
    events = audio_monitor.monitor_focus(
        interval=interval, duration=duration,
        on_event=lambda e: click.echo(audio_monitor.format_event(e)),
    )
    click.secho(f"\n[*] {len(events)} evento(s) capturado(s).", fg="green")
@audio_group.command("apps")
@click.argument("needle")
def cmd_audio_apps(needle: str):
    devs = adb_manager.get_connected_devices()
    if not devs: click.secho("[ERRO] Nenhum dispositivo conectado.", fg="red"); return
    pkgs = adb_manager.list_packages_matching(devs[0], needle)
    if not pkgs: click.secho(f"○ Nenhum pacote contém '{needle}'.", fg="yellow"); return
    for p in pkgs: click.secho(f"  ● {p}", fg="green")
@cli.command("telemetry")
@click.option("--interval", default=2.0, show_default=True, type=float,
              help="Intervalo de atualização do dashboard (segundos).")
def cmd_telemetry(interval: float):
    from android_sys.core import hermes_android
    devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[ERRO] Nenhum celular conectado.", fg="red")
        return
    target = devs[0]
    click.secho(f"📡 Telemetria Hermes — {target} (Ctrl+C para sair)", fg="cyan", bold=True)
    latest = {"rt": [], "hb": "unknown", "tel": {}}
    def on_event(ev):
        if ev["kind"] == "roundtrip":
            latest["rt"].append(ev["rt_ms"])
            latest["rt"] = latest["rt"][-50:]
        elif ev["kind"] == "telemetry": latest["tel"] = ev["data"]
        elif ev["kind"] == "error": latest["hb"] = "error"
    t, stop = hermes_android.start_collector(target, on_event=on_event)
    try:
        while True:
            click.clear()
            rt = latest["rt"]
            p50 = sorted(rt)[len(rt)//2] if rt else 0
            p95 = sorted(rt)[int(len(rt)*0.95)] if rt else 0
            tel = latest["tel"]
            click.secho("═══ HERMES TELEMETRY ═══", fg="cyan", bold=True)
            click.echo(f"  Round-trip   : p50={p50}ms  p95={p95}ms  (n={len(rt)})")
            click.echo(f"  Heartbeat    : {tel.get('heartbeat',{}).get('state', latest['hb'])}")
            click.echo(f"  Throughput   : {tel.get('throughput_kbps','0')} kbps")
            click.echo(f"  Calls/Erros  : {tel.get('calls',0)} / {tel.get('errors',0)}")
            click.echo(f"  Uptime       : {tel.get('uptime_s',0)}s")
            click.echo(f"  Log          : {hermes_android.LOG_DIR}")
            import time; time.sleep(interval)
    except KeyboardInterrupt:
        stop.set()
        click.secho("\n[OK] Telemetria encerrada.", fg="green")
```

### ⚡ [Poseidon] `android_sys/core/adb_manager.py`
- **Complexity:** 20 | **Status:** stable
- **Functions:** save_last_ip, load_config, run_adb, pair_device, connect_device, get_connected_devices, install_apk, scan_and_auto_connect, set_appop, get_appop, dumpsys_audio, list_packages_matching

```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import json
import socket
import subprocess
from pathlib import Path
from typing import List, Optional, Tuple
from android_sys.core.installer import get_binary_paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_FILE = PROJECT_ROOT / "data" / "android_config.json"
def save_last_ip(ip: str):
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    cfg = load_config()
    cfg["last_ip"] = ip
    CONFIG_FILE.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
def load_config() -> dict:
    if CONFIG_FILE.exists():
        try: return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        except Exception: pass
    return {}
def run_adb(args: List[str]) -> subprocess.CompletedProcess:
    adb_bin = get_binary_paths()["adb"]
    cmd = [str(adb_bin)] + args
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
def pair_device(ip_port: str, code: str) -> Tuple[bool, str]:
    res = run_adb(["pair", ip_port, code])
    out = res.stdout.strip() or res.stderr.strip()
    success = "successfully paired" in out.lower() or res.returncode == 0
    if success and ":" in ip_port: save_last_ip(ip_port.split(":")[0])
    return success, out
def connect_device(target: str) -> Tuple[bool, str]:
    cfg = load_config()
    last_ip = cfg.get("last_ip", "192.168.18.105")
    if target.isdigit(): target = f"{last_ip}:{target}"
    elif target.startswith(":"): target = f"{last_ip}{target}"
    elif ":" not in target: target = f"{target}:5555"
    if ":" in target and not target.startswith(":"): save_last_ip(target.split(":")[0])
    res = run_adb(["connect", target])
    out = res.stdout.strip() or res.stderr.strip()
    success = "connected to" in out.lower()
    return success, out
def get_connected_devices() -> List[str]:
    res = run_adb(["devices"])
    devices = []
    for line in res.stdout.splitlines()[1:]:
        parts = line.strip().split()
        if len(parts) >= 2 and parts[1] == "device": devices.append(parts[0])
    return devices
def install_apk(device_target: str, apk_path: Path) -> Tuple[bool, str]:
    if not apk_path.exists(): return False, f"Arquivo não encontrado: {apk_path}"
    res = run_adb(["-s", device_target, "install", "-r", str(apk_path.resolve())])
    out = res.stdout.strip() or res.stderr.strip()
    success = "success" in out.lower()
    return success, out
def scan_and_auto_connect(ip: str | None = None) -> Tuple[bool, str]:
    target_ip = ip or load_config().get("last_ip", "192.168.18.105")
    if not target_ip: return False, "Nenhum IP registrado. Conecte ao menos uma vez informando IP:porta."
    print(f"[*] Varrendo portas ativas no celular ({target_ip})...")
    candidate_ports = []
    for port in range(35000, 45001):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.015)
        if s.connect_ex((target_ip, port)) == 0: candidate_ports.append(port)
        s.close()
        if len(candidate_ports) >= 2: break
    if not candidate_ports: return False, f"Nenhuma porta de depuração aberta detectada em {target_ip}."
    for p in candidate_ports:
        ok, msg = connect_device(f"{target_ip}:{p}")
        if ok: return True, f"Conectado com sucesso em {target_ip}:{p}!"
    return False, "Portas localizadas, mas o celular recusou a conexão."
def set_appop(
    device_target: str,
    package: str,
    op: str,
    mode: str,
) -> Tuple[bool, str]:
    res = run_adb(["-s", device_target, "shell", "appops", "set", package, op, mode])
    out = (res.stdout.strip() or res.stderr.strip())
    success = res.returncode == 0 and "error" not in out.lower()
    return success, out
def get_appop(
    device_target: str,
    package: str,
    op: str,
) -> Tuple[bool, str]:
    res = run_adb(["-s", device_target, "shell", "appops", "get", package, op])
    out = (res.stdout.strip() or res.stderr.strip())
    success = res.returncode == 0
    return success, out
def dumpsys_audio(
    device_target: str,
) -> Tuple[bool, str]:
    res = run_adb(["-s", device_target, "shell", "dumpsys", "audio"])
    out = (res.stdout or res.stderr or "")
    success = res.returncode == 0 and len(out) > 100
    return success, out
def list_packages_matching(
    device_target: str,
    needle: str,
) -> List[str]:
    res = run_adb(["-s", device_target, "shell", "pm", "list", "packages"])
    if res.returncode != 0: return []
    needle_lc = needle.lower()
    matches: List[str] = []
    for line in res.stdout.splitlines():
        line = line.strip()
        if not line.startswith("package:"): continue
        pkg = line[len("package:"):].strip()
        if needle_lc in pkg.lower(): matches.append(pkg)
    return sorted(matches)
```

### ⚡ [Dionísio] `android_sys/core/apk_builder.py`
- **Complexity:** 26 | **Status:** stable
- **Functions:** preflight_check, _clean_res_dir, _ensure_main_activity_source, build_apk, _sign_apk_official
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations

```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import os, sys, shutil, zipfile, subprocess
from pathlib import Path
from typing import Tuple, List, Optional
from android_sys.core import sdk_installer
PROJECT_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_DIR = PROJECT_ROOT / "android_sys" / "templates" / "benzaiten_shell"
BUILD_DIR = PROJECT_ROOT / "data" / "android_build"
def preflight_check(source_assets_dir: Path | None = None,
                    require_shizuku: bool = False) -> Tuple[bool, str]:
    sdk_installer.inject_java_env()
    ok_jdk, msg_jdk = sdk_installer.ensure_minimal_jdk()
    if not ok_jdk: return False, f"JDK mínimo ausente: {msg_jdk}"
    ok_shz, msg_shz = sdk_installer.ensure_shizuku_libs(required=require_shizuku)
    if not ok_shz: return False, msg_shz
    tools = sdk_installer.get_required_tools()
    for nm in ["aapt2", "zipalign", "android_jar"]:
        if not tools[nm].exists(): return False, f"Ferramenta '{nm}' ausente. Execute 'sysutils android sdk setup --apply'."
    return True, "Preflight aprovado."
def _clean_res_dir(res_dir: Path):
    for py_file in res_dir.rglob("*.py"):
        try: py_file.unlink()
        except: pass
    for cache_dir in res_dir.rglob("__pycache__"):
        try: shutil.rmtree(cache_dir)
        except: pass
def _ensure_main_activity_source(src_file: Path):
    src_file.parent.mkdir(parents=True, exist_ok=True)
    if not src_file.exists():
        src_file.write_text("""package com.doxoade.benzaiten;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.util.Log;
public class MainActivity extends Activity {
    private WebView webView;
    private static final String TAG = "BenzaitenMobile";
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        webView = new WebView(this);
        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(true);
        webView.addJavascriptInterface(new HermesBridge(), "__dx_native__");
        webView.setWebViewClient(new WebViewClient());
        webView.setWebChromeClient(new WebChromeClient());
        webView.loadUrl("file:///android_asset/index.html");
        setContentView(webView);
    }
    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) {
            webView.goBack();
        } else {
            super.onBackPressed();
        }
    }
    public class HermesBridge {
        @JavascriptInterface
        public void send(String payload) {
            Log.d(TAG, "Hermes Message Received: " + payload);
            webView.post(new Runnable() {
                @Override
                public void run() {
                    String echo = "{\\\"status\\\":\\\"success\\\",\\\"payload\\\":{\\\"pong\\\":true}}";
                    webView.evaluateJavascript("window.__dx_receive__('" + echo + "');", null);
                }
            });
        }
    }
}
""", encoding="utf-8")
def build_apk(
    app_name: str = "Benzaiten NeoGUI",
    package_id: str = "com.doxoade.benzaiten",
    source_assets_dir: Path | None = None,
    output_apk: Path | None = None,
    dry_run: bool = False
) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    ok_pre, err_pre = preflight_check(source_assets_dir)
    if not ok_pre: return False, err_pre, logs
    out_final = output_apk or (BUILD_DIR / "benzaiten_app.apk")
    assets_dir = source_assets_dir or (TEMPLATES_DIR / "assets")
    logs.append(f"Aplicação  : {app_name} ({package_id})")
    logs.append(f"Assets     : {assets_dir}")
    logs.append(f"Destino APK: {out_final}")
    if dry_run:
        logs.append("[DRY-RUN] Simulação das etapas:")
        logs.append("  1. aapt2 compile/link -> unaligned.apk")
        logs.append("  2. javac + d8 -> classes.dex")
        logs.append("  3. zip inject -> classes.dex + assets/")
        logs.append("  4. zipalign 4 -> aligned.apk")
        logs.append("  5. apksigner v2/v3 -> benzaiten_app.apk")
        return True, "Simulação de compilação bem-sucedida.", logs
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    tools = sdk_installer.get_required_tools()
    tmp_res_zip = BUILD_DIR / "res.zip"
    tmp_unaligned_apk = BUILD_DIR / "unaligned.apk"
    tmp_aligned_apk = BUILD_DIR / "aligned.apk"
    tmp_classes_dir = BUILD_DIR / "classes"
    res_dir = TEMPLATES_DIR / "res"
    _clean_res_dir(res_dir)
    logs.append("[*] Compilando recursos visuais com aapt2...")
    cmd_compile = [str(tools["aapt2"]), "compile", "--dir", str(res_dir), "-o", str(tmp_res_zip)]
    p_comp = subprocess.run(cmd_compile, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p_comp.returncode != 0: return False, f"Falha no aapt2 compile: {p_comp.stderr or p_comp.stdout}", logs
    logs.append("[*] Vinculando manifesto e gerando APK base...")
    manifest_path = TEMPLATES_DIR / "AndroidManifest.xml"
    cmd_link = [
        str(tools["aapt2"]), "link",
        "-I", str(tools["android_jar"]),
        "--manifest", str(manifest_path),
        str(tmp_res_zip),
        "-o", str(tmp_unaligned_apk),
        "--auto-add-overlay"
    ]
    p_link = subprocess.run(cmd_link, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p_link.returncode != 0: return False, f"Falha no aapt2 link: {p_link.stderr or p_link.stdout}", logs
    logs.append("[*] Compilando MainActivity.java e gerando classes.dex...")
    dex_out = BUILD_DIR / "classes.dex"
    java_src = TEMPLATES_DIR / "src" / "MainActivity.java"
    _ensure_main_activity_source(java_src)
    javac_bin = sdk_installer.find_java_tool("javac")
    libs_dir = TEMPLATES_DIR / "libs"
    libs_jars = [str(p) for p in libs_dir.glob("*.jar")] if libs_dir.exists() else []
    cp_list = [str(tools["android_jar"])] + libs_jars
    cp_str = os.pathsep.join(cp_list)
    if javac_bin:
        tmp_classes_dir.mkdir(parents=True, exist_ok=True)
        cmd_javac = [
            javac_bin, "-cp", cp_str,
            "-d", str(tmp_classes_dir),
            str(java_src)
        ]
        p_javac = subprocess.run(cmd_javac, capture_output=True, text=True)
        if p_javac.returncode != 0: return False, f"Falha no javac: {p_javac.stderr}", logs
        class_files = [str(p) for p in tmp_classes_dir.rglob("*.class")]
        cmd_d8 = [str(tools["d8"]), "--output", str(BUILD_DIR), "--min-api", "24"]
        cmd_d8.extend(libs_jars)
        cmd_d8.extend(class_files)
        p_d8 = subprocess.run(cmd_d8, shell=True, capture_output=True, text=True)
        if p_d8.returncode != 0: return False, f"Falha no d8: {p_d8.stderr}", logs
    else: return False, "Compilador 'javac' não encontrado.", logs
    logs.append("[*] Injetando classes.dex e assets HTML/JS...")
    with zipfile.ZipFile(tmp_unaligned_apk, "a", compression=zipfile.ZIP_DEFLATED) as z_out:
        if dex_out.exists(): z_out.write(dex_out, arcname="classes.dex")
        for root, _, files in os.walk(assets_dir):
            for file in files:
                f_path = Path(root) / file
                rel_path = f_path.relative_to(assets_dir)
                z_out.write(f_path, arcname=f"assets/{rel_path.as_posix()}")
    logs.append("[*] Alinhando memória de 4 bytes com zipalign...")
    tmp_aligned_apk.unlink(missing_ok=True)
    cmd_align = [str(tools["zipalign"]), "-p", "-f", "4", str(tmp_unaligned_apk), str(tmp_aligned_apk)]
    p_align = subprocess.run(cmd_align, capture_output=True, text=True)
    if p_align.returncode != 0: return False, f"Falha no zipalign: {p_align.stderr or p_align.stdout}", logs
    logs.append("[*] Assinando pacote com apksigner (v2/v3 compatível com Android 13)...")
    out_final.unlink(missing_ok=True)
    ok_sign, msg_sign = _sign_apk_official(tmp_aligned_apk, out_final, tools)
    if not ok_sign: return False, msg_sign, logs
    tmp_res_zip.unlink(missing_ok=True)
    tmp_unaligned_apk.unlink(missing_ok=True)
    tmp_aligned_apk.unlink(missing_ok=True)
    if tmp_classes_dir.exists(): shutil.rmtree(tmp_classes_dir, ignore_errors=True)
    size_kb = out_final.stat().st_size / 1024
    logs.append(f"✔ [OK] APK compilado e assinado: {out_final.name} ({size_kb:.1f} KB)")
    return True, f"APK gerado em {out_final}", logs
def _sign_apk_official(src_apk: Path, dest_apk: Path, tools: dict) -> Tuple[bool, str]:
    sdk_installer.inject_java_env()
    keystore_path = BUILD_DIR / "debug.keystore"
    keytool_bin = sdk_installer.find_java_tool("keytool")
    if keystore_path.exists():
        try:
            head = keystore_path.read_bytes()[:4]
            if head == b"\xfe\xed\xfe\xed" or keystore_path.stat().st_size < 2100: keystore_path.unlink()
        except Exception: pass
    if not keystore_path.exists() and keytool_bin:
        cmd_gen = [
            keytool_bin, "-genkeypair", "-v",
            "-keystore", str(keystore_path),
            "-storetype", "PKCS12",
            "-storepass", "android",
            "-alias", "androiddebugkey",
            "-keypass", "android",
            "-keyalg", "RSA",
            "-keysize", "2048",
            "-validity", "10000",
            "-dname", "CN=Android Debug,O=Android,C=US"
        ]
        res_key = subprocess.run(cmd_gen, capture_output=True, text=True)
        if res_key.returncode != 0: return False, f"Falha ao gerar debug.keystore: {res_key.stderr or res_key.stdout}"
    if keystore_path.exists():
        cmd_sign = [
            str(tools["apksigner"]), "sign",
            "--ks", str(keystore_path),
            "--ks-pass", "pass:android",
            "--ks-key-alias", "androiddebugkey",
            "--key-pass", "pass:android",
            "--out", str(dest_apk),
            str(src_apk)
        ]
        res = subprocess.run(cmd_sign, shell=True, capture_output=True, text=True)
        if res.returncode == 0: return True, "Assinatura v2/v3 oficial validada."
        else: return False, f"Falha no apksigner: {res.stderr or res.stdout}"
    return False, "Não foi possível assinar o APK. keytool ou apksigner indisponíveis."
```

### ⚡ [Poseidon] `android_sys/core/audio_monitor.py`
- **Complexity:** 0 | **Status:** stable
- **Functions:** snapshot_focus_state, diff_focus_states, monitor_focus, format_event

```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import time
from typing import Callable, Dict, List, Optional
def snapshot_focus_state() -> Dict: raise NotImplementedError("RIT-B: implementar snapshot_focus_state.")
def diff_focus_states(
    prev: Dict,
    curr: Dict,
) -> List[Dict]:
    raise NotImplementedError("RIT-B: implementar diff_focus_states.")
def monitor_focus(
    interval: float = 1.0,
    duration: float = 60.0,
    on_event: Optional[Callable[[Dict], None]] = None,
) -> List[Dict]:
    raise NotImplementedError("RIT-B: implementar monitor_focus.")
def format_event(event: Dict) -> str: raise NotImplementedError("RIT-B: implementar format_event.")
```

### ⚡ [Poseidon] `android_sys/core/audio_policy.py`
- **Complexity:** 31 | **Status:** stable
- **Functions:** load_audio_config, save_audio_config, resolve_audio_mode, build_appops_commands, _get_target_device, apply_audio_policy, restore_audio_policy, list_active_focus_holders, format_probe_report

```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from android_sys.core import adb_manager
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_FILE = PROJECT_ROOT / "data" / "android_config.json"
AUDIO_MODES = ("exclusive", "duck", "mix")
APPOP_KEY = "TAKE_AUDIO_FOCUS"
def load_audio_config() -> Dict:
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            audio = data.get("audio", {})
            if isinstance(audio, dict):
                return {
                    "mode": audio.get("mode", "mix"),
                    "packages": list(audio.get("packages", [])),
                }
        except Exception: pass
    return {"mode": "mix", "packages": []}
def save_audio_config(mode: str, packages: List[str]) -> Tuple[bool, str]:
    if mode not in AUDIO_MODES: return False, f"Modo inválido: {mode}. Use um de {AUDIO_MODES}."
    try:
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        data: Dict = {}
        if CONFIG_FILE.exists():
            try: data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            except Exception: data = {}
        data["audio"] = {"mode": mode, "packages": list(packages)}
        CONFIG_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        return True, f"Config de áudio salva (mode={mode}, {len(packages)} pacote(s))."
    except Exception as e: return False, f"Falha ao gravar config: {e}"
def resolve_audio_mode() -> str: return load_audio_config().get("mode", "mix")
def build_appops_commands(
    packages: List[str],
    mode: str = "mix",
) -> List[List[str]]:
    target_value = "allow" if mode == "exclusive" else "ignore"
    return [
        ["shell", "appops", "set", pkg, APPOP_KEY, target_value]
        for pkg in packages
    ]
def _get_target_device() -> Optional[str]:
    devs = adb_manager.get_connected_devices()
    return devs[0] if devs else None
def apply_audio_policy(
    packages: List[str],
    mode: str,
    dry_run: bool = True,
) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    if mode not in AUDIO_MODES: return False, f"Modo inválido: {mode}.", logs
    if not packages: return False, "Nenhum pacote fornecido.", logs
    target_value = "allow" if mode == "exclusive" else "ignore"
    logs.append(f"Modo: {mode} -> TAKE_AUDIO_FOCUS={target_value}")
    logs.append(f"Pacotes: {', '.join(packages)}")
    if dry_run:
        for pkg in packages: logs.append(f"  [DRY] adb shell appops set {pkg} {APPOP_KEY} {target_value}")
        return True, f"Simulação OK ({len(packages)} pacote(s)). Use --apply para efetivar.", logs
    device = _get_target_device()
    if not device: return False, "Nenhum dispositivo conectado. Use 'sysutils android connect'.", logs
    logs.append(f"Dispositivo: {device}")
    failed: List[str] = []
    for pkg in packages:
        ok, out = adb_manager.set_appop(device, pkg, APPOP_KEY, target_value)
        if ok: logs.append(f"  ✔ {pkg}: {target_value}")
        else:
            failed.append(pkg)
            logs.append(f"  ✘ {pkg}: {out or 'falha desconhecida'}")
    if failed: return False, f"{len(failed)}/{len(packages)} pacote(s) falharam: {', '.join(failed)}", logs
    ok_cfg, msg_cfg = save_audio_config(mode, packages)
    logs.append(f"  {msg_cfg}")
    return True, f"Política aplicada em {len(packages)} pacote(s). Reinicie os apps para efeito.", logs
def restore_audio_policy(
    packages: List[str],
) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    if not packages: return False, "Nenhum pacote fornecido.", logs
    device = _get_target_device()
    if not device: return False, "Nenhum dispositivo conectado.", logs
    logs.append(f"Dispositivo: {device}")
    failed: List[str] = []
    for pkg in packages:
        ok, out = adb_manager.set_appop(device, pkg, APPOP_KEY, "allow")
        if ok: logs.append(f"  ✔ {pkg}: allow")
        else:
            failed.append(pkg)
            logs.append(f"  ✘ {pkg}: {out or 'falha desconhecida'}")
    if failed: return False, f"{len(failed)}/{len(packages)} falharam: {', '.join(failed)}", logs
    return True, f"Foco restaurado em {len(packages)} pacote(s).", logs
def list_active_focus_holders() -> List[Dict]:
    device = _get_target_device()
    if not device: return []
    ok, raw = adb_manager.dumpsys_audio(device)
    if not ok: return []
    holders: List[Dict] = []
    in_focus_section = False
    current: Dict = {}
    for line in raw.splitlines():
        stripped = line.strip()
        if "Audio Focus stack entries" in line or "Audio Focus Stack" in line:
            in_focus_section = True
            continue
        if in_focus_section and not stripped:
            if current:
                holders.append(current)
                current = {}
            continue
        if not in_focus_section: continue
        m_pkg = re.search(r"pack[:\s]+([a-zA-Z0-9_.]+)", line)
        m_gain = re.search(r"gain[:\s]+([A-Z_]+)", line)
        m_state = re.search(r"state[:\s]+([A-Z_]+)", line)
        if m_pkg:
            if current and current.get("package"):
                holders.append(current)
                current = {}
            current["package"] = m_pkg.group(1)
        if m_gain: current["gain"] = m_gain.group(1)
        if m_state: current["state"] = m_state.group(1)
    if current: holders.append(current)
    return holders
def format_probe_report(holders: List[Dict]) -> str:
    if not holders: return "  (nenhum foco de áudio ativo, ou dispositivo não conectado)"
    lines = []
    for i, h in enumerate(holders, 1):
        pkg = h.get("package", "?")
        gain = h.get("gain", "?")
        state = h.get("state", "?")
        lines.append(f"  {i}. {pkg}")
        lines.append(f"       gain={gain}  state={state}")
    return "\n".join(lines)
```

### ⚡ [Poseidon] `android_sys/core/audio_state.py`
- **Complexity:** 20 | **Status:** stable
- **Functions:** _ensure_state_dir, _parse_appop_value, take_snapshot, load_snapshot, verify_state, rollback_to_snapshot, log_operation, read_history

```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import json
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from android_sys.core import adb_manager, audio_policy
PROJECT_ROOT = Path(__file__).resolve().parents[2]
STATE_DIR = PROJECT_ROOT / "data" / "audio_state"
SNAPSHOT_FILE = STATE_DIR / "last_snapshot.json"
HISTORY_FILE = STATE_DIR / "history.jsonl"
APPOP_KEY = "TAKE_AUDIO_FOCUS"
def _ensure_state_dir() -> None: STATE_DIR.mkdir(parents=True, exist_ok=True)
def _parse_appop_value(raw: str) -> str:
    raw = (raw or "").strip()
    if ":" in raw:
        value = raw.split(":", 1)[1].strip()
        value = value.split(";")[0].strip()
        return value.lower()
    return raw.split(";")[0].strip().lower()
def take_snapshot(
    packages: List[str],
    label: str = "auto",
) -> Tuple[bool, str, Dict]:
    device = audio_policy._get_target_device()
    if not device: return False, "Nenhum dispositivo conectado.", {}
    if not packages: return False, "Nenhum pacote fornecido.", {}
    snapshot: Dict = {
        "timestamp": time.time(),
        "iso": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "label": label,
        "device": device,
        "packages": {},
    }
    for pkg in packages:
        ok, val = adb_manager.get_appop(device, pkg, APPOP_KEY)
        snapshot["packages"][pkg] = {
            "ok": ok,
            "value": _parse_appop_value(val) if ok else None,
            "raw": (val or "").strip() if ok else None,
        }
    _ensure_state_dir()
    SNAPSHOT_FILE.write_text(
        json.dumps(snapshot, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return True, f"Snapshot de {len(packages)} pacote(s) salvo.", snapshot
def load_snapshot() -> Optional[Dict]:
    if not SNAPSHOT_FILE.exists(): return None
    try: return json.loads(SNAPSHOT_FILE.read_text(encoding="utf-8"))
    except Exception: return None
def verify_state(
    expected: Optional[Dict] = None,
) -> Tuple[bool, str, List[Dict]]:
    if expected is None: expected = load_snapshot()
    if not expected: return False, "Nenhum snapshot para comparar.", []
    device = audio_policy._get_target_device()
    if not device: return False, "Nenhum dispositivo conectado.", []
    diffs: List[Dict] = []
    for pkg, exp in expected.get("packages", {}).items():
        exp_val = exp.get("value")
        ok, curr_raw = adb_manager.get_appop(device, pkg, APPOP_KEY)
        curr_val = _parse_appop_value(curr_raw) if ok else None
        diffs.append({
            "package": pkg,
            "expected": exp_val,
            "actual": curr_val,
            "match": (curr_val == exp_val),
        })
    all_match = all(d["match"] for d in diffs)
    if all_match: return True, f"Estado confere com snapshot de {expected.get('iso')}.", diffs
    n_div = sum(1 for d in diffs if not d["match"])
    return False, f"{n_div}/{len(diffs)} pacote(s) divergem do snapshot.", diffs
def rollback_to_snapshot(
    snapshot: Optional[Dict] = None,
) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    if snapshot is None: snapshot = load_snapshot()
    if not snapshot: return False, "Nenhum snapshot para reverter.", logs
    device = audio_policy._get_target_device()
    if not device: return False, "Nenhum dispositivo conectado.", logs
    logs.append(f"Dispositivo: {device}")
    logs.append(f"Snapshot de: {snapshot.get('iso', '?')} ({snapshot.get('label', '?')})")
    failed: List[str] = []
    for pkg, state in snapshot.get("packages", {}).items():
        target = state.get("value")
        if target is None:
            logs.append(f"  ⚠ {pkg}: sem valor no snapshot, pulando")
            continue
        ok, out = adb_manager.set_appop(device, pkg, APPOP_KEY, target)
        if ok: logs.append(f"  ↻ {pkg}: → {target}")
        else:
            failed.append(pkg)
            logs.append(f"  ✘ {pkg}: {out or 'falha'}")
    if failed: return False, f"{len(failed)} falharam: {', '.join(failed)}", logs
    return True, f"Revertido para snapshot de {snapshot.get('iso', '?')}.", logs
def log_operation(
    op_type: str,
    packages: List[str],
    mode: str,
    result: str,
    notes: str = "",
) -> None:
    _ensure_state_dir()
    entry = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "epoch": time.time(),
        "op": op_type,
        "packages": list(packages),
        "mode": mode,
        "result": result,
        "notes": notes,
    }
    try:
        with HISTORY_FILE.open("a", encoding="utf-8") as f: f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except Exception: pass
def read_history(limit: int = 50) -> List[Dict]:
    if not HISTORY_FILE.exists(): return []
    entries: List[Dict] = []
    try:
        for line in HISTORY_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line: continue
            try: entries.append(json.loads(line))
            except Exception: continue
    except Exception: return []
    return entries[-limit:]
```

### ⚡ [Hades] `android_sys/core/hermes_android.py`
- **Complexity:** 8 | **Status:** stable
- **Functions:** _write, stream_telemetry, start_collector

```python
from __future__ import annotations
import json
import re
import subprocess
import threading
from pathlib import Path
from typing import Callable, Optional
from android_sys.core import adb_manager
from android_sys.core import sdk_installer
PROJECT_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = PROJECT_ROOT / ".doxoade" / "websys" / "sysutils_gui"
TAG = "BenzaitenMobile"
_RT_RE = re.compile(r"\[HERMES_RT\] action=(\S+) rt_ms=(\d+)")
_TEL_RE = re.compile(r"\[HERMES_TELEMETRY\] (.*)")
_ERR_RE = re.compile(r"\[HERMES_ERR\] (.*)")
def _write(channel: str, line: str) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with (LOG_DIR / f"{channel}.log").open("a", encoding="utf-8") as f: f.write(line + "\n")
def stream_telemetry(target: str, on_event: Optional[Callable] = None,
                     stop: Optional[threading.Event] = None) -> None:
    adb = str(sdk_installer.get_binary_paths()["adb"])
    cmd = [adb, "-s", target, "logcat", "-v", "time", "-s", f"{TAG}:V"]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, text=True, encoding="utf-8")
    stop = stop or threading.Event()
    try:
        for raw in proc.stdout:
            if stop.is_set(): break
            line = raw.rstrip()
            m = _RT_RE.search(line)
            if m:
                ev = {"kind": "roundtrip", "action": m.group(1), "rt_ms": int(m.group(2))}
                _write("runtime", f"[RT] {ev['action']} rt_ms={ev['rt_ms']}")
                if on_event: on_event(ev)
                continue
            m = _TEL_RE.search(line)
            if m:
                try:
                    payload = json.loads(m.group(1))
                    _write("runtime", f"[TEL] {json.dumps(payload)}")
                    if on_event: on_event({"kind": "telemetry", "data": payload})
                except Exception: _write("error", f"[TEL_PARSE_FAIL] {m.group(1)[:200]}")
                continue
            m = _ERR_RE.search(line)
            if m:
                _write("error", f"[ERR] {m.group(1)}")
                if on_event: on_event({"kind": "error", "msg": m.group(1)})
    finally: proc.terminate()
def start_collector(target: str, on_event: Optional[Callable] = None) -> tuple[threading.Thread, threading.Event]:
    stop = threading.Event()
    t = threading.Thread(target=stream_telemetry, args=(target, on_event, stop),
                         daemon=True, name="hermes-telemetry")
    t.start()
    return t, stop
```

### ⚡ [Dionísio] `android_sys/core/installer.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** get_binary_paths, is_installed, ensure_binaries

```python
from __future__ import annotations
import os
import shutil
import urllib.request
import zipfile
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
BIN_DIR = PROJECT_ROOT / "bin" / "android"
SCRCPY_WIN64_URL = "https://github.com/Genymobile/scrcpy/releases/download/v2.4/scrcpy-win64-v2.4.zip"
def get_binary_paths() -> dict[str, Path]:
    return {
        "adb": BIN_DIR / "adb.exe",
        "scrcpy": BIN_DIR / "scrcpy.exe"
    }
def is_installed() -> bool:
    bins = get_binary_paths()
    return bins["adb"].exists() and bins["scrcpy"].exists()
def ensure_binaries() -> tuple[bool, str]:
    if is_installed(): return True, f"Ferramentas prontas em {BIN_DIR}"
    BIN_DIR.mkdir(parents=True, exist_ok=True)
    zip_dest = BIN_DIR / "scrcpy_bundle.zip"
    try:
        print("[*] Baixando pacote portátil Android (ADB + Scrcpy)...")
        headers = {"User-Agent": "Mozilla/5.0"}
        req = urllib.request.Request(SCRCPY_WIN64_URL, headers=headers)
        with urllib.request.urlopen(req) as resp, open(zip_dest, "wb") as out_f: shutil.copyfileobj(resp, out_f)
        print("[*] Extraindo ferramentas em bin/android/...")
        with zipfile.ZipFile(zip_dest, "r") as z:
            for member in z.namelist():
                filename = os.path.basename(member)
                if not filename: continue
                with z.open(member) as src, open(BIN_DIR / filename, "wb") as dst: shutil.copyfileobj(src, dst)
        zip_dest.unlink(missing_ok=True)
        if is_installed(): return True, "Ambiente Android portátil configurado com sucesso!"
        return False, "Arquivos extraídos, mas adb.exe ou scrcpy.exe não foram encontrados."
    except Exception as e:
        zip_dest.unlink(missing_ok=True)
        return False, f"Falha no download/extração: {e}"
```

### ⚡ [Anúbis] `android_sys/core/qr_pairing.py`
- **Complexity:** 13 | **Status:** stable
- **Functions:** generate_pairing_payload, create_qr_html, listen_and_pair_mdns
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations

```python
from __future__ import annotations
import os
import re
import time
import random
import secrets
import subprocess
from pathlib import Path
from typing import Optional, Tuple
from android_sys.core.installer import get_binary_paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
QR_HTML_PATH = PROJECT_ROOT / "data" / "android_qr.html"
def generate_pairing_payload() -> Tuple[str, str, str]:
    service_name = f"sysutils_{secrets.token_hex(3)}"
    pairing_code = f"{random.randint(100000, 999999)}"
    payload = f"WIFI:T:ADB;S:{service_name};P:{pairing_code};;"
    return service_name, pairing_code, payload
def create_qr_html(payload: str, service_name: str, code: str) -> Path:
    QR_HTML_PATH.parent.mkdir(parents=True, exist_ok=True)
    qr_img_url = f"https://api.qrserver.com/v1/create-qr-code/?size=320x320&data={payload}&margin=10"
    html_content = f"""<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>SysUtils — Pareamento Android QR</title>
    <style>
        body {{
            background: 
            color: 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            margin: 0;
        }}
        .card {{
            background: 
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.5);
            text-align: center;
            border: 1px solid 
        }}
        h2 {{ color: 
        .qr-box {{
            background: 
            padding: 16px;
            border-radius: 8px;
            display: inline-block;
            margin: 20px 0;
        }}
        img {{ display: block; }}
        .info {{ color: 
        .badge {{ background: 
    </style>
</head>
<body>
    <div class="card">
        <h2>⚡ PAREAMENTO ANDROID SEM FIO</h2>
        <p>No celular: <b>Opções do Desenvolvedor ➔ Depuração sem fio ➔ Parear com código QR</b></p>
        <div class="qr-box">
            <img src="{qr_img_url}" alt="QR Code" width="300" height="300" />
        </div>
        <div class="info">
            Serviço: <span class="badge">{service_name}</span> | Código: <span class="badge">{code}</span>
        </div>
        <p style="color: 
            Aponte a câmera. A conexão será estabelecida automaticamente no terminal.
        </p>
    </div>
</body>
</html>"""
    QR_HTML_PATH.write_text(html_content, encoding="utf-8")
    return QR_HTML_PATH
def listen_and_pair_mdns(service_name: str, pairing_code: str, timeout: int = 60) -> Tuple[bool, str]:
    adb_bin = get_binary_paths()["adb"]
    env = os.environ.copy()
    env["ADB_MDNS_OPENSCREEN"] = "1"  
    subprocess.run([str(adb_bin), "start-server"], env=env, capture_output=True)
    start_time = time.time()
    discovered_pairing_target = None
    while time.time() - start_time < timeout:
        res = subprocess.run([str(adb_bin), "mdns", "services"], env=env, capture_output=True, text=True)
        for line in res.stdout.splitlines():
            if "_adb-tls-pairing._tcp" in line:
                match = re.search(r"(\d+\.\d+\.\d+\.\d+:\d+)", line)
                if match:
                    discovered_pairing_target = match.group(1)
                    break
        if discovered_pairing_target: break
        time.sleep(1.2)
    if not discovered_pairing_target: return False, "Tempo esgotado. A câmera não escaneou o QR Code a tempo."
    pair_res = subprocess.run([str(adb_bin), "pair", discovered_pairing_target, pairing_code], env=env, capture_output=True, text=True)
    if "successfully paired" not in pair_res.stdout.lower() and pair_res.returncode != 0: return False, f"Falha no handshake de pareamento: {pair_res.stdout or pair_res.stderr}"
    ip_base = discovered_pairing_target.split(":")[0]
    connect_target = None
    connect_start = time.time()
    while time.time() - connect_start < 10:
        res = subprocess.run([str(adb_bin), "mdns", "services"], env=env, capture_output=True, text=True)
        for line in res.stdout.splitlines():
            if "_adb-tls-connect._tcp" in line and ip_base in line:
                match = re.search(r"(\d+\.\d+\.\d+\.\d+:\d+)", line)
                if match:
                    connect_target = match.group(1)
                    break
        if connect_target: break
        time.sleep(1.0)
    if connect_target:
        conn_res = subprocess.run([str(adb_bin), "connect", connect_target], env=env, capture_output=True, text=True)
        return True, f"Pareado e conectado com sucesso em {connect_target}!"
    else:
        subprocess.run([str(adb_bin), "connect", f"{ip_base}:5555"], env=env, capture_output=True)
        return True, f"Pareado com sucesso em {discovered_pairing_target}! Conecte informando a porta principal."
```

### ⚡ [Dionísio] `android_sys/core/scrcpy_runner.py`
- **Complexity:** 2 | **Status:** stable
- **Functions:** start_scrcpy

```python
from __future__ import annotations
import subprocess
import os
from android_sys.core.installer import get_binary_paths
def start_scrcpy(
    device_ip: str,
    mode: str = "mirror",
    max_fps: int = 60,
    max_size: int = 1024,
    forward_audio: bool = False  
) -> subprocess.Popen:
    scrcpy_bin = get_binary_paths()["scrcpy"]
    adb_bin = get_binary_paths()["adb"]
    env = os.environ.copy()
    env["ADB"] = str(adb_bin)
    cmd = [str(scrcpy_bin), "--tcpip=" + device_ip]
    if mode == "otg": cmd.extend(["--otg", "--no-video", "--no-audio"])
    else:
        cmd.extend([
            f"--max-fps={max_fps}",
            f"--max-size={max_size}",
            "--stay-awake",
        ])
        if not forward_audio: cmd.append("--no-audio")
    return subprocess.Popen(cmd, env=env)
```

### ⚡ [Dionísio] `android_sys/core/sdk_installer.py`
- **Complexity:** 41 | **Status:** stable
- **Functions:** install_minimal_jdk_via_jlink, find_java_tool, inject_java_env, get_required_tools, audit_sdk_tools, is_sdk_ready, install_minimal_sdk, _download_with_progress, _format_size, ensure_minimal_jdk, inject_java_env_from, ensure_shizuku_libs

```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import os
import sys
import shutil
import subprocess
import urllib.request
import urllib.error
import zipfile
from pathlib import Path
from typing import Dict, Tuple, List, Optional
PROJECT_ROOT = Path(__file__).resolve().parents[2]
BIN_ANDROID_DIR = PROJECT_ROOT / "bin" / "android"
BUILD_TOOLS_DIR = BIN_ANDROID_DIR / "build-tools"
BUILD_TOOLS_URL_A = "https://dl.google.com/android/repository/build-tools_r34-windows.zip"
BUILD_TOOLS_URL_B = "https://dl.google.com/android/repository/build-tools_r33-windows.zip"
PLATFORM_JAR_URL_A = "https://dl.google.com/android/repository/platform-33_r02.zip"
PLATFORM_JAR_URL_B = "https://dl.google.com/android/repository/platform-34-ext7_r03.zip"
SHIZUKU_API_URL = "https://repo1.maven.org/maven2/dev/rikka/shizuku/api/13.1.5/api-13.1.5.jar"
SHIZUKU_PROVIDER_URL = "https://repo1.maven.org/maven2/dev/rikka/shizuku/provider/13.1.5/provider-13.1.5-javadoc.jar"
SHIZUKU_API_AAR      = "https://repo1.maven.org/maven2/dev/rikka/shizuku/api/13.1.5/api-13.1.5.aar"
SHIZUKU_PROVIDER_AAR = "https://repo1.maven.org/maven2/dev/rikka/shizuku/provider/13.1.5/provider-13.1.5.aar"
SHIZUKU_AIDL_AAR     = "https://repo1.maven.org/maven2/dev/rikka/shizuku/aidl/13.1.5/aidl-13.1.5.aar"
SHIZUKU_SHARED_AAR   = "https://repo1.maven.org/maven2/dev/rikka/shizuku/shared/13.1.5/shared-13.1.5.aar"
ANNOTATION_JAR = "https://dl.google.com/dl/android/maven2/androidx/annotation/annotation/1.7.0/annotation-1.7.0.jar"
def install_minimal_jdk_via_jlink() -> Tuple[bool, str]:
    jdk_min_dir = Path(r"C:\jdk17-min")
    if (jdk_min_dir / "bin" / "javac.exe").exists(): return True, f"JDK mínimo já instalado em {jdk_min_dir}"
    subprocess.run(["setx", "JAVA_HOME", str(jdk_min_dir)], capture_output=True)
    return True, f"JDK mínimo instalado em {jdk_min_dir} ({total_mb:.1f} MB)"
def find_java_tool(tool_name: str = "java") -> Optional[str]:
    found = shutil.which(tool_name)
    if found: return found
    ext = ".exe" if os.name == "nt" else ""
    common_roots = [
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Microsoft",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Eclipse Adoptium",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Java",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Eclipse Adoptium",
    ]
    for root in common_roots:
        if root.exists():
            for p in root.glob(f"**/bin/{tool_name}{ext}"):
                if p.exists(): return str(p)
    return None
def inject_java_env() -> bool:
    java_exe = find_java_tool("java")
    if not java_exe: return False
    bin_dir = str(Path(java_exe).parent)
    if bin_dir not in os.environ.get("PATH", ""): os.environ["PATH"] = f"{bin_dir};" + os.environ.get("PATH", "")
    os.environ["JAVA_HOME"] = str(Path(java_exe).parent.parent)
    return True
def get_required_tools() -> Dict[str, Path]:
    return {
        "aapt2": BUILD_TOOLS_DIR / "aapt2.exe",
        "zipalign": BUILD_TOOLS_DIR / "zipalign.exe",
        "d8": BUILD_TOOLS_DIR / "d8.bat",
        "apksigner": BUILD_TOOLS_DIR / "apksigner.bat",
        "android_jar": BUILD_TOOLS_DIR / "android.jar",
    }
def audit_sdk_tools() -> Dict[str, Dict]:
    inject_java_env()
    tools = get_required_tools()
    audit_results = {}
    java_bin = find_java_tool("java")
    for name, path in tools.items():
        exists = path.exists()
        size_bytes = path.stat().st_size if exists else 0
        audit_results[name] = {
            "path": str(path),
            "exists": exists,
            "size_bytes": size_bytes,
            "size_formatted": _format_size(size_bytes),
            "status": "✔ OK" if (exists and size_bytes > 1024) else "✘ AUSENTE"
        }
    audit_results["java_runtime"] = {
        "path": java_bin or "Não localizado no PATH",
        "exists": java_bin is not None,
        "size_bytes": 0,
        "size_formatted": "Host OS",
        "status": "✔ OK" if java_bin else "⚠ ADVISORY"
    }
    return audit_results
def is_sdk_ready() -> bool:
    tools_audit = audit_sdk_tools()
    vital_keys = ["aapt2", "zipalign", "android_jar"]
    return all(tools_audit[k]["exists"] for k in vital_keys)
def install_minimal_sdk(apply_changes: bool = False) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    tools = get_required_tools()
    missing = [name for name, p in tools.items() if not p.exists() or p.stat().st_size < 1024]
    if not missing: return True, "Todos os binários do SDK Headless já estão presentes e íntegros.", logs
    logs.append(f"Componentes ausentes identificados: {', '.join(missing)}")
    logs.append(f"Diretório de destino: {BUILD_TOOLS_DIR}")
    if not apply_changes: return True, "DRY-RUN CONCLUÍDO. Use '--apply' para baixar.", logs
    BUILD_TOOLS_DIR.mkdir(parents=True, exist_ok=True)
    temp_build_tools_zip = BUILD_TOOLS_DIR / "build_tools_temp.zip"
    temp_platform_zip    = BUILD_TOOLS_DIR / "platform_temp.zip"
    headers = {"User-Agent": "Mozilla/5.0"}
    need_tools = any(k in missing for k in ["aapt2", "zipalign", "d8", "apksigner"])
    if need_tools:
        logs.append("[*] Baixando Google Build-Tools Headless...")
        ok_a, err_a = _download_with_progress(BUILD_TOOLS_URL_A, temp_build_tools_zip, headers)
        if not ok_a:
            ok_a, err_a = _download_with_progress(BUILD_TOOLS_URL_B, temp_build_tools_zip, headers)
            if not ok_a: return False, f"Falha no download: {err_a}", logs
        with zipfile.ZipFile(temp_build_tools_zip, "r") as z:
            for member in z.namelist():
                base_name = os.path.basename(member)
                if not base_name: continue
                if base_name in ("aapt2.exe", "zipalign.exe", "d8.bat", "apksigner.bat"):
                    with z.open(member) as src, open(BUILD_TOOLS_DIR / base_name, "wb") as dst: shutil.copyfileobj(src, dst)
                if base_name in ("d8.jar", "apksigner.jar"):
                    lib_dir = BUILD_TOOLS_DIR / "lib"
                    lib_dir.mkdir(parents=True, exist_ok=True)
                    with z.open(member) as src, open(lib_dir / base_name, "wb") as dst: shutil.copyfileobj(src, dst)
        temp_build_tools_zip.unlink(missing_ok=True)
    if "android_jar" in missing:
        logs.append("[*] Baixando Platform Stubs (android.jar)...")
        ok_p, err_p = _download_with_progress(PLATFORM_JAR_URL_A, temp_platform_zip, headers)
        if not ok_p: ok_p, err_p = _download_with_progress(PLATFORM_JAR_URL_B, temp_platform_zip, headers)
        if ok_p:
            with zipfile.ZipFile(temp_platform_zip, "r") as z:
                for member in z.namelist():
                    if member.endswith("android.jar"):
                        with z.open(member) as src, open(BUILD_TOOLS_DIR / "android.jar", "wb") as dst: shutil.copyfileobj(src, dst)
                        break
            temp_platform_zip.unlink(missing_ok=True)
    return True, "SDK Mínimo Headless validado com sucesso!", logs
def _download_with_progress(url: str, dest_path: Path, headers: dict) -> Tuple[bool, str]:
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=90) as resp:
            total_size = resp.getheader('Content-Length')
            total_bytes = int(total_size) if total_size and total_size.isdigit() else 0
            downloaded = 0
            chunk_size = 1024 * 512
            with open(dest_path, "wb") as out_f:
                while True:
                    chunk = resp.read(chunk_size)
                    if not chunk: break
                    out_f.write(chunk)
                    downloaded += len(chunk)
                    if total_bytes > 0 and sys.stdout.isatty():
                        pct = (downloaded / total_bytes) * 100
                        mb_d = downloaded / (1024 * 1024)
                        mb_t = total_bytes / (1024 * 1024)
                        sys.stdout.write(f"\r    Progresso: {mb_d:.1f} MB / {mb_t:.1f} MB ({pct:.1f}%)")
                        sys.stdout.flush()
            if sys.stdout.isatty(): sys.stdout.write("\n")
        return dest_path.exists() and dest_path.stat().st_size > 1024, "Concluído"
    except Exception as e:
        dest_path.unlink(missing_ok=True)
        return False, str(e)
def _format_size(size: int) -> str:
    if size <= 0: return "0 B"
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024: return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} TB"
def ensure_minimal_jdk() -> Tuple[bool, str]:
    jdk_min = Path(r"C:\jdk17-min")
    javac = jdk_min / "bin" / "javac.exe"
    if javac.exists():
        try:
            res = subprocess.run(
                [str(javac), "-version"],
                capture_output=True, text=True, timeout=10
            )
            if res.returncode == 0:
                inject_java_env_from(str(jdk_min))
                return True, f"JDK mínimo OK em {jdk_min}"
        except Exception: pass
    forge_script = PROJECT_ROOT / "bin" / "android" / "install_minimal_jdk.py"
    if not forge_script.exists(): return False, f"Script de forge ausente: {forge_script}"
    try:
        res = subprocess.run(
            [sys.executable, str(forge_script)],
            capture_output=True, text=True, timeout=600
        )
        if res.returncode == 0 and javac.exists():
            inject_java_env_from(str(jdk_min))
            return True, "JDK mínimo forjado com sucesso via jlink"
        return False, f"Forge falhou:\n{res.stderr}"
    except subprocess.TimeoutExpired: return False, "Timeout no forge (600s)"
    except Exception as e: return False, str(e)
def inject_java_env_from(jdk_home: str) -> bool:
    bin_dir = str(Path(jdk_home) / "bin")
    if bin_dir not in os.environ.get("PATH", ""): os.environ["PATH"] = f"{bin_dir};{os.environ.get('PATH', '')}"
    os.environ["JAVA_HOME"] = jdk_home
    return True
def ensure_shizuku_libs(required: bool = False) -> Tuple[bool, str]:
    if not required: return True, "Shizuku ignorado (não requerido por este app)"
    import zipfile
    libs_dir = PROJECT_ROOT / "android_sys" / "templates" / "benzaiten_shell" / "libs"
    libs_dir.mkdir(parents=True, exist_ok=True)
    remote_files = {
        "shizuku-api.jar": SHIZUKU_API_AAR,          
        "shizuku-provider.jar": SHIZUKU_PROVIDER_AAR,  
        "shizuku-aidl.jar": SHIZUKU_AIDL_AAR,        
        "shizuku-shared.jar": SHIZUKU_SHARED_AAR,    
        "androidx-annotation.jar": ANNOTATION_JAR,   
    }
    headers = {"User-Agent": "Mozilla/5.0"}
    for dest_name, url in remote_files.items():
        dest_path = libs_dir / dest_name
        if dest_path.exists(): continue
        if url.endswith(".jar"):
            ok, msg = _download_with_progress(url, dest_path, headers)
            if not ok:
                dest_path.unlink(missing_ok=True)
                return False, f"Falha ao baixar {dest_name}: {msg}"
            continue
        tmp_aar = libs_dir / (dest_name + ".aar.tmp")
        ok, msg = _download_with_progress(url, tmp_aar, headers)
        if not ok:
            tmp_aar.unlink(missing_ok=True)
            return False, f"Falha ao baixar {dest_name}: {msg}"
        try:
            with zipfile.ZipFile(tmp_aar, "r") as z:
                with z.open("classes.jar") as src, open(dest_path, "wb") as dst: dst.write(src.read())
            tmp_aar.unlink(missing_ok=True)
        except KeyError:
            tmp_aar.unlink(missing_ok=True)
            return False, f"O .aar de {dest_name} não contém classes.jar"
    return True, "JARs do Shizuku e AndroidX extraídos com sucesso."
```

### ⚡ [Dionísio] `android_sys/templates/benzaiten_shell/assets/dx_bridge.js`
- **Complexity:** 12 | **Status:** unknown

```javascript
window.__dx_callbacks__ = {};
window.__dx_audio_listeners__ = [];
window.__dx_send__ = function(action, payload) {
    return new Promise((resolve, reject) => {
        const id = 'msg_' + Math.random().toString(36).substring(2, 9);
        window.__dx_callbacks__[id] = { resolve, reject };
        const request = JSON.stringify({ id, action, payload: payload || {} });
        if (window.__dx_native__ && typeof window.__dx_native__.send === 'function') {
            window.__dx_native__.send(request);
        } else {
            resolve({ status: 'mock' });
        }
    });
};
window.__dx_receive__ = function(rawResponse) {
    try {
        const res = typeof rawResponse === 'string' ? JSON.parse(rawResponse) : rawResponse;
        const cb = window.__dx_callbacks__[res.id];
        if (cb) {
            if (res.status === 'success') cb.resolve(res.payload);
            else cb.reject(new Error(res.payload?.message || 'Erro'));
            delete window.__dx_callbacks__[res.id];
        }
        if (res.action === 'audio.state' && res.payload) {
            window.__dx_audio_listeners__.forEach(cb => cb(res.payload));
        }
    } catch (e) {}
};
window.__dx_on_shizuku__ = function(status) {
    const el = document.getElementById('shizuku-status');
    if (!el) return;
    el.textContent = status.toUpperCase();
    el.style.color = status === 'granted' ? '#26BC5F' : '#B32E2E';
};
window.__dx_audio__ = {
    start: (i) => window.__dx_send__('audio.start_monitor', { interval: i || 2000 }),
    stop: () => window.__dx_send__('audio.stop_monitor', {}),
    checkShizuku: () => window.__dx_send__('shizuku.check', {}),
    on: (cb) => window.__dx_audio_listeners__.push(cb)
};
window.__dx_shizuku_diag__ = () => window.__dx_send__('shizuku.diag', {});
```

### ⚡ [Anúbis] `android_sys/templates/benzaiten_shell/assets/index.html`
- **Complexity:** 0 | **Status:** corrupt

```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>SysUtils Mobile</title>
    <style>
        :root { --bg: #0F0D0F; --panel: #19171A; --border: #4C4552; --accent: #26BC5F; --text: #D2DCE6; --danger: #B32E2E; }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { background: var(--bg); color: var(--text); font-family: -apple-system, sans-serif; padding: 12px; display: flex; flex-direction: column; height: 100vh; }
        header { display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--border); padding-bottom: 10px; margin-bottom: 12px; }
        .logo-box { display: flex; align-items: center; gap: 8px; }
        .logo-box img { height: 28px; width: auto; }
        h1 { font-size: 16px; color: var(--accent); }
        .card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 12px; margin-bottom: 12px; }
        .btn { background: var(--accent); color: #0F0D0F; border: none; padding: 8px; border-radius: 6px; font-weight: bold; font-size: 12px; width: 100%; cursor: pointer; margin-top: 8px; }
        .btn.stop { background: var(--danger); color: #FFF; }
        .stat-row { display: flex; justify-content: space-between; font-family: monospace; font-size: 11px; padding: 2px 0; }
        .stat-row .label { color: #888; }
        .stat-row .value { color: var(--accent); font-weight: bold; }
        #audio-events { background: #000; border: 1px solid var(--border); border-radius: 6px; padding: 6px; font-family: monospace; font-size: 10px; max-height: 100px; overflow-y: auto; color: #38BC5F; margin-top: 8px; }
        .focus-item { font-size: 11px; padding: 2px 0; border-bottom: 1px solid #222; }
        .focus-item .pkg { color: var(--text); }
        .focus-item .gain { color: var(--accent); font-weight: bold; margin-left: 6px; }
    </style>
    <script src="dx_bridge.js"></script>
</head>
<body>
    <header>
        <div class="logo-box">
            <img src="logo.png" alt="Logo" onerror="this.style.display='none'">
            <h1>SysUtils Mobile</h1>
        </div>
        <span class="badge" style="background: #197B3F; padding: 2px 6px; border-radius: 4px; font-size: 9px;">TIER 2</span>
    </header>
    <div class="card">
        <h3 style="font-size: 13px; margin-bottom: 6px;">🎵 Audio Monitor</h3>
        <div class="stat-row"><span class="label">Shizuku</span><span class="value" id="shizuku-status" style="color: #888;">...</span></div>
        <div class="stat-row"><span class="label">Music Active</span><span class="value" id="am-music">?</span></div>
        <div class="stat-row"><span class="label">Music Volume</span><span class="value" id="am-vol">?</span></div>
        <button class="btn" id="btn-monitor" data-monitoring="0">▶ Start Monitor</button>
        <div id="audio-events">[aguardando]</div>
        <button class="btn" style="background: #4C4552; color: #FFF; margin-top: 4px;" onclick="runDiag()">🩺 Diagnóstico Shizuku</button>
        <pre id="diag-output" style="display:none; background: #111; padding: 8px; font-size: 10px; color: #38BC5F; margin-top: 8px; border-radius: 6px; overflow-x: auto;"></pre>
    </div>
    <div class="card" style="flex: 1; overflow: hidden; display: flex; flex-direction: column;">
        <h3 style="font-size: 13px; margin-bottom: 6px;">🔊 Focus Stack (Shizuku)</h3>
        <div id="focus-stack" style="flex: 1; overflow-y: auto; background: #000; padding: 8px; border-radius: 6px; border: 1px solid var(--border);">
            <div style="color: #888; font-size: 11px;">[Aguardando monitor...]</div>
        </div>
    </div>
    <script>
        function logEvent(html) {
            const log = document.getElementById('audio-events');
            if (log.textContent.startsWith('[aguardando')) log.textContent = '';
            const line = document.createElement('div');
            line.innerHTML = html;
            log.appendChild(line);
            log.scrollTop = log.scrollHeight;
        }
        async function runDiag() {
            const pre = document.getElementById('diag-output');
            pre.style.display = 'block';
            pre.textContent = "Consultando...";
            try {
                const res = await window.__dx_shizuku_diag__();
                pre.textContent = JSON.stringify(res, null, 2);
            } catch (e) {
                pre.textContent = "ERRO: " + e.message;
            }
        }
        document.getElementById('btn-monitor').onclick = async function() {
            const btn = this;
            const isOn = btn.dataset.monitoring === '1';
            if (isOn) {
                await window.__dx_audio__.stop();
                btn.dataset.monitoring = '0';
                btn.textContent = '▶ Start Monitor';
                btn.classList.remove('stop');
                logEvent('<span style="color:#888">[STOP]</span>');
            } else {
                await window.__dx_audio__.start(2000);
                btn.dataset.monitoring = '1';
                btn.textContent = '■ Stop Monitor';
                btn.classList.add('stop');
                logEvent('<span style="color:#26BC5F">[START] monitor 2s</span>');
                window.__dx_audio__.checkShizuku();
            }
        };
        window.__dx_audio__.on(function(p) {
            document.getElementById('am-music').textContent = p.isMusicActive ? 'YES' : 'no';
            document.getElementById('am-vol').textContent = (p.volumes?.music?.current ?? '?') + '/' + (p.volumes?.music?.max ?? '?');
            const fsDiv = document.getElementById('focus-stack');
            if (p.focusStack && p.focusStack.length > 0) {
                fsDiv.innerHTML = p.focusStack.map(f => `
                    <div class="focus-item">
                        <span class="pkg">${f.package}</span>
                        <span class="gain">${f.gain || '?'}</span>
                    </div>
                `).join('');
            } else {
                fsDiv.innerHTML = '<div style="color: #888; font-size: 11px;">[Vazio - Nenhum app com foco]</div>';
            }
            logEvent(new Date(p.timestamp).toLocaleTimeString('pt-BR') + ' | m=' + p.isMusicActive + ' fs=' + (p.focusStack?.length || 0));
        });
        // Check Shizuku on load
        window.addEventListener('load', () => window.__dx_audio__.checkShizuku());
    </script>
</body>
</html>
```

### ⚡ [Anúbis] `android.md`
- **Complexity:** 0 | **Status:** corrupt

`````markdown
# 🧠 Doxoade Intelligence Report
**Target:** `Projeto SysUtils`
**Generated:** 2026-12-05T00:25:28.436151+00:00
**Focus:** NONE
## 📊 Project Summary
- **Files Scanned:** 14
- **Files in Report:** 14
- **Avg Complexity:** 17.71
- **Debt Tags:** 0
## 🏛️ God Glossary
- **Zeus**: ⚡ Kernel / Orquestrador / Root. Controla permissões e roteamento (CLI, __main__).
- **Hera**: 🦚 Consistência / Contratos / Estado. Mantém a integridade de dados inter-sistemas.
- **Poseidon**: 🌊 Streams / I/O / Caos controlável. Lida com I/O de arquivos e redes.
- **Hades**: 💀 Persistência / Arquivamento. Armazena histórico e logs profundos (banco de dados, cache).
- **Atena**: 🦉 Estratégia / Arquitetura. Define design patterns e lógica de análise profunda.
- **Ares**: ⚔️ Força Bruta / Hack. Ofensiva, scripts rígidos e de execução agressiva (segurança, check).
- **Apolo**: ☀️ Ordem / Código Limpo. Responsável por UI/UX clara no terminal (display, telemetry).
- **Ártemis**: 🏹 Ferramentas Autônomas. Espírito original do Doxoade, independência e precisão.
- **Hefesto**: 🔨 Construção / Engenharia. Build systems, compilação C/Cython (Vulcan).
- **Hermes**: 🪽 Comunicação. APIs, bridges inter-sistemas (integração, middlewares).
- **Dionísio**: 🍷 Caos Criativo. Prototipagem, laboratórios de experimentação, documentação.
- **Rá**: ☀️ Loop Principal. Fonte de energia, clock do sistema.
- **Osíris**: 🌱 Persistência e Renascimento. Snapshots e recovery.
- **Ísis**: ✨ Integração. Magia de juntar partes quebradas (Middlewares).
- **Hórus**: 🦅 Observabilidade. O olho que tudo vê (Telemetria, Chronos).
- **Ma'at**: ⚖️ Ordem e Invariantes. O que nunca pode quebrar (Asserções, auditoria).
- **Anúbis**: 🐺 Validação e Auditoria. O juiz que decide o que passa ou morre (check, security).
- **Thoth**: 📖 Linguagem e Lógica. AST Parsers, Inteligência Simbólica.
- **Set**: 🏜️ Entropia. Falhas esperadas, inputs maliciosos. O sistema maduro espera por Set.
- **Vulcan**: 🔥 Metalurgia Nativa. Compilação C/Cython de alta performance.
## 🗺️ Codebase Map
### ⚡ [Dionísio] `android_sys/A2MS.md`
- **Complexity:** 9 | **Status:** stable_md
- **Functions:** A2MS — Android Audio Management System, 1. Arquitetura e Limitações (ProDeNov 0.x), Tier 1 — Sandbox Nativo (100% Self-Contained), Tier 2 — Shizuku / ADB (Observabilidade Profunda), 2. CLI — Gerenciamento e Reversibilidade, Comandos Principais:, 3. SysUtils Mobile (App Android), Diagnóstico Shizuku, 4. Próximos Passos (Fora do Escopo Atual)
```markdown
# A2MS — Android Audio Management System
**Status:** Base Consolidada (RIT-A & RIT-B concluídos)
**Módulos:** `android_sys/core/audio_*`, `android_sys/templates/benzaiten_shell`
## 1. Arquitetura e Limitações (ProDeNov 0.x)
O ecossistema de áudio do Android é dividido em duas camadas de acesso:
### Tier 1 — Sandbox Nativo (100% Self-Contained)
*   **Como funciona:** Usa a API nativa `AudioManager` dentro do próprio app.
*   **O que vê:** `isMusicActive`, volumes de stream, modo de áudio, ringer mode.
*   **Limitação:** O Android proíbe que um app veja o foco de áudio de *outros* apps.
*   **Uso:** App Mobile (SysUtils Mobile) e lógica de sobrevivência.
### Tier 2 — Shizuku / ADB (Observabilidade Profunda)
*   **Como funciona:** Usa `appops` e `dumpsys audio` via shell (PC via ADB ou Mobile via Shizuku).
*   **O que vê:** Pilha de foco completa (quem está com `GAIN`, `LOSS`, `DUCK`).
*   **Limitação:** Requer app externo (Shizuku) ou PC conectado. Não é self-contained.
*   **Uso:** CLI (`sysutils android audio`).
## 2. CLI — Gerenciamento e Reversibilidade
O CLI permite manipular o `TAKE_AUDIO_FOCUS` via ADB. A regra empírica descoberta:
*   Apps como **VLC** toleram `ignore` (continuam tocando).
*   Apps como **Vivaldi / Firefox** quebram com `ignore` (param de tocar). Para eles, usar `allow`.
### Comandos Principais:
*   `sysutils android audio patch --apps <pkg> --mode mix --apply`
    *   Aplica `ignore` no pacote. Tira snapshot automático antes.
*   `sysutils android audio restore --apps <pkg>`
    *   Devolve para `allow` (comportamento padrão).
*   `sysutils android audio snapshot --apps <pkg>`
    *   Salva o estado atual em `data/audio_state/last_snapshot.json`.
*   `sysutils android audio verify`
    *   Compara o estado atual com o último snapshot.
*   `sysutils android audio rollback`
    *   Reverte todos os pacotes ao estado do snapshot.
*   `sysutils android audio history`
    *   Lê o log JSONL de operações (audit trail).
*   `sysutils android audio probe`
    *   Lê o `dumpsys audio` via ADB e mostra a pilha atual.
## 3. SysUtils Mobile (App Android)
O app é construído sem Gradle via `sysutils android build --apply`.
*   **MainActivity.java:** Contém a ponte `HermesBridge` e o monitor de áudio (Handler de 2s).
*   **Interface:** `assets/index.html` com design escuro e `dx_bridge.js`.
*   **Dependências:** JARs do Shizuku são baixados automaticamente pelo `sdk_installer.py` e injetados via classpath no `javac`.
### Diagnóstico Shizuku
Se o status estiver `NOT_RUNNING`, use o botão "🩺 Diagnóstico Shizuku" no app. Ele mostrará se o pacote Shizuku está instalado e se o Binder está ativo.
## 4. Próximos Passos (Fora do Escopo Atual)
1.  Instalar o app Shizuku no celular para ativar o Tier 2 no Mobile.
2.  Refinar o parser do `dumpsys audio` para o padrão da Samsung (One UI Core).
3.  Adicionar controle de volume (Tier 1) na UI do app.
```
### ⚡ [Dionísio] `android_sys/blitzplan_android_dev_env.md`
- **Complexity:** 52 | **Status:** stable_md
- **Functions:** [BLITZPLAN & BLUEPRINT: INFRAESTRUTURA ANDROID / BENZAITEN NEOGUI], 0. Avaliação de Complexidade (ProDeNov 0.x), 1. Planejamento & Análise de Viabilidade (ProDeNov 1.x), 1.1. Contexto e Motivação Técnica, 1.2. Planos de Contingência (ProDeNov 1.2.1), 2. Topologia & Placeholders do Módulo `android_sys` (ProDeNov 2.x), 3. Especificação Técnica dos Componentes (ProDeNov 2.1 & 3.x), 3.1. O Pipeline Cirúrgico de Build (Sem Gradle / Sem Android Studio), 3.2. Esboço dos Placeholders Principais, Placeholder 1: `android_sys/core/sdk_installer.py`, android_sys/core/sdk_installer.py, URL das Command-Line Tools oficiais headless da Google (~120 MB), Placeholder 2: `android_sys/core/apk_builder.py`, android_sys/core/apk_builder.py, Placeholder 3: `android_sys/core/hermes_android.py`, android_sys/core/hermes_android.py, 4. Diagnóstico Forense & Rastreabilidade (ProDeNov 3.1.4), 5. Roteiro de Implementação & RIT (Ritual de Testes — ProDeNov 5.6), [DOX-NEXUS: ROTEIRO DE IMPLEMENTAÇÃO E TESTAGEM (RIT 1 & RIT 2)], 0. Matriz de Complexidade Preliminar (ProDeNov 0.x)
````markdown
# [BLITZPLAN & BLUEPRINT: INFRAESTRUTURA ANDROID / BENZAITEN NEOGUI]
**Projeto:** `Projeto SysUtils` / `Doxoade Benzaiten`  
**Conformidade:** `ProDeNov` (Protocolo de Desenvolvimento Novíssimo — Seções 0 a 7)  
**Ambiente:** Windows 10/11 (Amaranth: Celeron N2808 2GB RAM; Bluebaby: i5-1235U 12 Threads) ➔ Android Target (Termux / Wireless ADB).
---
## 0. Avaliação de Complexidade (ProDeNov 0.x)
* **0.0. Thirdparty:** **Média-Alta.** Não usaremos o Android Studio nem o daemon do Gradle (que consomem 4GB a 8GB de RAM e quebrariam o Amaranth). Empregaremos ferramentas autônomas de linha de comando: `aapt2`, `d8`, `apksigner` (Android Build-Tools) e o compilador C nativo `clang` do Android NDK ou OpenJDK headless.
* **0.1. Devflow:** O fluxo precisa ser transparente: `Escrever código (C / HTML / JS) ➔ Compilar ➔ Assinar ➔ Envio Wireless ➔ Auto-Launch ➔ Scrcpy Mirror`.
* **0.2. Rabbit Hole:** **Risco Crítico.** Evitar cair na armadilha de tentar construir um ecossistema Gradle completo via CLI. O empacotamento deve ser cirúrgico: bytecode compilado para `.dex`, empacotado via `aapt2` direto no `.apk`.
* **0.3. Sensibilidade:** Alta no Amaranth (2 GB RAM). O compilador local não pode alocar heap pesada. A execução e renderização são transferidas 100% para o SoC do smartphone via Wi-Fi.
* **0.4. Revisitar:** Construir templates prontos de casca (*Shell APK*) reutilizáveis para que uma alteração em HTML/JS/C não exija reconfigurar manifestos ou chaves criptográficas.
---
## 1. Planejamento & Análise de Viabilidade (ProDeNov 1.x)
### 1.1. Contexto e Motivação Técnica
O objetivo não é apenas gerar APKs genéricos, mas viabilizar o **NeoGUI do Doxoade Benzaiten**:
* No Desktop, o Benzaiten usa `dxgui_win.c` (Webview2 / GDI / Software Render) conectado ao Python via `HermesRouter` (`__dx_send__` e `__dx_receive__`).
* No Android, o equivalente nativo perfeito é o componente **`android.webkit.WebView`** com **`addJavascriptInterface`**, permitindo rodar a mesmíssima interface HTML5/CSS3 (como o `thoth_gui.html`) trocando mensagens de mão dupla com o backend em C ou Kotlin sem reescrever a UI.
### 1.2. Planos de Contingência (ProDeNov 1.2.1)
* **Plano A (Recomendado — Benzaiten Web-Shell Cirúrgico / Headless SDK):**
  * Uma casca APK ultraleve (~800 KB) com suporte a WebView em tela cheia e offline.
  * O `SysUtils` baixa apenas as ferramentas puras de linha de comando (`aapt2`, `d8`, `android.jar`, `zipalign`, `apksigner`) totalizando menos de 100 MB.
  * Ao rodar `sysutils android build`, o sistema injeta os assets (HTML/CSS/JS do Benzaiten) e compila o APK em 3 segundos.
* **Plano B (PWA Nativo / TWA Standalone via Bubblewrap):**
  * Utilizar o motor oficial da Google (Trusted Web Activity) que encapsula a aplicação web com ícone, tela cheia, permissões e isolamento completo sem precisar tocar em código Java/Kotlin.
* **Plano C (Termux On-Device Bridge / Fallback Local):**
  * Utilizar o ambiente que você já tem no celular: compilar binários C e scripts dentro do próprio Termux usando o `clang` nativo do ARM64, controlando tudo remotamente via `sysutils android shell` ou espelhamento wireless.
---
## 2. Topologia & Placeholders do Módulo `android_sys` (ProDeNov 2.x)
```text
Projeto SysUtils/
├── bin/
│   └── android/
│       ├── adb.exe
│       ├── scrcpy.exe
│       └── build-tools/        # aapt2, d8, zipalign, apksigner, android.jar
└── android_sys/
    ├── __init__.py
    ├── cli/
    │   ├── __init__.py
    │   └── cmd_android.py      # Zeus: CLI click (build, deploy, run, bridge)
    ├── core/
    │   ├── __init__.py
    │   ├── adb_manager.py      # Conexão TCP/IP, envio wireless de APKs
    │   ├── sdk_installer.py    # Hefesto: Baixa apenas build-tools mínimos
    │   ├── apk_builder.py      # Hera/Hefesto: Pipeline aapt2 + d8 + apksigner
    │   └── hermes_android.py   # Hermes: Bridge de mensagens Python/C <-> JS Mobile
    └── templates/
        └── benzaiten_shell/    # Casca nativa minimalista do WebView
            ├── AndroidManifest.xml
            └── src/MainActivity.java
```
---
## 3. Especificação Técnica dos Componentes (ProDeNov 2.1 & 3.x)
### 3.1. O Pipeline Cirúrgico de Build (Sem Gradle / Sem Android Studio)
Em vez de baixar gigabytes de dependências, o `apk_builder.py` executa o pipeline direto:
```text
[Benzaiten HTML/CSS/JS] ──┐
[AndroidManifest.xml]   ──┼─► aapt2 compile/link ──► [resources.apk]
                          │                                │
[MainActivity.java]     ──┴─► javac ─► d8 (dex) ───────────┼─► zip / zipalign ─► apksigner ─► [app-release.apk]
```
### 3.2. Esboço dos Placeholders Principais
#### Placeholder 1: `android_sys/core/sdk_installer.py`
```python
# android_sys/core/sdk_installer.py
"""
Hefesto: Obtenção cirúrgica das ferramentas de linha de comando do Android.
Baixa apenas aapt2, d8, android.jar e apksigner (ignora Android Studio e Gradle).
"""
from __future__ import annotations
import urllib.request
import zipfile
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SDK_TOOLS_DIR = PROJECT_ROOT / "bin" / "android" / "build-tools"
# URL das Command-Line Tools oficiais headless da Google (~120 MB)
CMDLINE_TOOLS_URL = "https://dl.google.com/android/repository/commandlinetools-win-11076708_latest.zip"
def is_sdk_ready() -> bool:
    """Verifica se aapt2, d8 e android.jar estão presentes."""
    required = ["aapt2.exe", "d8.bat", "android.jar", "apksigner.jar"]
    return all((SDK_TOOLS_DIR / f).exists() for f in required)
def ensure_minimal_sdk() -> tuple[bool, str]:
    """Baixa e extrai apenas os binários vitais para compilação sem Gradle."""
    if is_sdk_ready():
        return True, f"SDK mínimo pronto em {SDK_TOOLS_DIR}"
    # Fluxo de download e extração cirúrgica...
    return True, "SDK configurado com sucesso."
```
#### Placeholder 2: `android_sys/core/apk_builder.py`
```python
# android_sys/core/apk_builder.py
"""
Hefesto: Compilador e empacotador de APKs sem Gradle.
Executa aapt2 link + javac + d8 + zipalign + apksigner.
"""
from __future__ import annotations
import subprocess
from pathlib import Path
def compile_benzaiten_apk(
    app_name: str,
    web_assets_dir: Path,
    output_apk: Path
) -> tuple[bool, str]:
    """
    Empacota uma interface web do Benzaiten dentro da casca APK nativa.
    1. Injeta web_assets_dir na pasta assets/ da casca.
    2. Compila recursos via aapt2.
    3. Gera classes.dex via d8.
    4. Assina o APK com keystore de debug local.
    """
    # Execução controlada dos binários sem travar terminal...
    return True, f"APK gerado com sucesso: {output_apk}"
```
#### Placeholder 3: `android_sys/core/hermes_android.py`
```python
# android_sys/core/hermes_android.py
"""
Hermes: Bridge de comunicação entre a interface Webview e o backend.
Replica a assinatura do HermesRouter do Benzaiten Desktop no Android.
"""
from __future__ import annotations
import json
class HermesMobileBridge:
    """
    Permite que o frontend HTML/JS envie comandos como:
    window.__dx_send__('sensor', { read: 'accel' })
    e receba respostas estruturadas sem recarregar a tela.
    """
    pass
```
---
## 4. Diagnóstico Forense & Rastreabilidade (ProDeNov 3.1.4)
O sistema de diagnóstico do `android_sys build` deve responder estritamente:
* **O quê falhou?** (Sintaxe XML no Manifesto, erro de tipos no JS ou falha de compilação `.dex`).
* **Onde?** Arquivo exato e linha do asset (`thoth_gui.html`, `MainActivity.java` ou `assets/`).
* **Quando e Quanto?** Tempo de compilação, tamanho do APK resultante e consumo de banda Wi-Fi.
* **Reversibilidade:** Caso a compilação ou deploy falhe, o último APK funcional permanece intocado e o celular mantém a versão anterior.
---
## 5. Roteiro de Implementação & RIT (Ritual de Testes — ProDeNov 5.6)
1. **RIT 1 — Fundação Headless:**
   - Criar estrutura de diretórios e validar a presença das ferramentas em `bin/android/`.
   - Adicionar o comando `sysutils android sdk setup`.
2. **RIT 2 — Casca Minimalista Benzaiten:**
   - Montar o template `benzaiten_shell` (um `MainActivity` ultraleve com `WebView` configurado para tela cheia e hardware acceleration ativado).
3. **RIT 3 — Compilação e Deploy Sem Fio:**
   - Implementar `sysutils android build --source <pasta_html>`.
   - Conectar o pipeline ao `adb install -r` via Wi-Fi e auto-abrir no celular via `scrcpy`.
4. **RIT 4 — Homologação da Ponte Hermes:**
   - Testar um botão HTML na tela do celular disparando um comando no PC pelo espelhamento.
---
Se aprovar o planejamento, avançaremos para o **RIT 1** para validar a extração do SDK cirúrgico sem instalar nenhum software pesado no Windows.
# [DOX-NEXUS: ROTEIRO DE IMPLEMENTAÇÃO E TESTAGEM (RIT 1 & RIT 2)]
**Projeto:** `Projeto SysUtils` ➔ Módulo `android_sys`  
**Conformidade:** `ProDeNov.md` (Seções 0 a 7)  
**Ambiente:** Windows 10/11 (Amaranth: Celeron N2808 2GB / Bluebaby: i5-1235U) ➔ Android 11+ (Termux / Wireless ADB)  
**Contexto de Engenharia:** Construção de infraestrutura ultraleve de compilação, empacotamento e ponte de comunicação móvel para o **NeoGUI do Doxoade Benzaiten** sem dependência do Android Studio ou do daemon do Gradle.
---
## 0. Matriz de Complexidade Preliminar (ProDeNov 0.x)
* **0.0. Thirdparty (Média):** `aapt2`, `d8`, `zipalign`, `apksigner`, `android.jar` (API 33/34). Evitar dependência de JDK completa pesada (>300 MB); priorizar ferramentas isoladas ou compilação desacoplada.
* **0.1. Devflow (Otimizado):** O ciclo de desenvolvimento deve ser contínuo:
  $$\text{Editar HTML/JS/C} \xrightarrow{\text{1 comando CLI}} \text{Gerar APK} \xrightarrow{\text{Wi-Fi}} \text{Instalar} \xrightarrow{\text{Scrcpy Auto-Launch}}$$
* **0.2. Rabbit Hole (Alerta Vermelho):** Tentar montar um parser completo de Gradle na mão é um *rabbit hole* fatal. A compilação deve usar o pipeline atômico puro do Android SDK de linha de comando.
* **0.3. Sensibilidade:** O Amaranth tem apenas **2 GB de RAM**. O pipeline de build deve consumir menos de **150 MB de RAM** de pico durante o empacotamento.
* **0.4. Revisitar:** Arquitetura desacoplada em duas partes: a *Casca Nativa* (estável, raramente muda) e os *Assets Benzaiten* (voláteis, mudam a cada edição de tela).
---
# PARTE I: PLANEJAMENTO DO RIT 1 — FUNDAÇÃO HEADLESS (SDK CIRÚRGICO)
### 1.1. Objetivo do RIT 1
Estabelecer o ferramental mínimo de compilação em `bin/android/build-tools/`, provendo comandos de auditoria e download automatizado sem que o desenvolvedor precise instalar gigabytes no sistema operacional.
### 1.2. Plano A vs. Plano B (ProDeNov 1.2.1)
* **Plano A (Headless CLI Standalone Oficial):**
  * Baixa o pacote oficial das **Android Command-Line Tools** (~120 MB) e extrai estritamente: `aapt2.exe`, `d8.bat`, `zipalign.exe`, `apksigner.bat` e um único `android.jar` (API 33).
  * Peso total em disco: **~85 MB** (em vez dos 15 GB do Android Studio).
* **Plano B (Pre-baked Core Fallback / Casca Pré-Compilada):**
  * Se o computador estiver sem internet ou o download falhar, o `SysUtils` utiliza uma casca `classes.dex` universal já forjada embutida no repositório.
  * O empacotador precisa apenas do `aapt2` e de um zip-aligner para injetar os arquivos HTML/JS na pasta `assets/`, **dispensando qualquer compilador Java/Kotlin no PC**.
### 1.3. Tabela de Previsão de Falhas do RIT 1 (ProDeNov 5.4 - Err Table)
| ID | Sintoma | Causa Raiz | Ação Preventiva / Mitigação |
| :--- | :--- | :--- | :--- |
| **E-101** | `java.exe not found` ao rodar `d8` ou `apksigner` | PC não tem JRE no PATH | Usar fallback do Java do sistema ou compilar via *Plano B* (Dex Pré-assado). |
| **E-102** | Download corrompido ou abortado por Wi-Fi | Oscilação de rede durante fetch do zip | Download em buffer com validação de hash SHA-256 e retentativa atômica. |
| **E-103** | Caminho com espaços no Windows quebra `d8.bat` | `C:\Users\Victor Alexandre\...` | Execução com argumentos em lista (`shell=False`) e caminhos via `Path.resolve()`. |
### 1.4. Tasklist do RIT 1
- [ ] Criar módulo `android_sys/core/sdk_installer.py`.
- [ ] Implementar verificação de integridade dos 4 binários-chave (`aapt2`, `d8`, `zipalign`, `android.jar`).
- [ ] Implementar comando `sysutils android sdk status` com laudo visual no terminal.
- [ ] Implementar comando `sysutils android sdk setup --dry-run` e `--apply`.
---
# PARTE II: PLANEJAMENTO DO RIT 2 — CASCA MINIMALISTA BENZAITEN (`benzaiten_shell`)
### 2.1. Objetivo do RIT 2
Projetar o template da aplicação Android que servirá de hospedeiro para qualquer interface webview do Benzaiten (como o `thoth_gui.html` ou o futuro NeoGUI), espelhando a arquitetura desktop `dxgui_win.c`.
### 2.2. Arquitetura da Casca & Mapeamento de Paridade Desktop ➔ Mobile
| Recurso | Benzaiten Desktop (`dxgui_win.c`) | Benzaiten Mobile (`benzaiten_shell`) |
| :--- | :--- | :--- |
| **Janela / Render** | Win32 HWND + Webview2 Runtime | Android `Activity` + `android.webkit.WebView` |
| **Aceleração Gráfica** | DirectComposition / GDI | Hardware Acceleration (`android:hardwareAccelerated="true"`) |
| **Armazenamento Local** | SQLite local / Sistema de Arquivos | DOM Storage / IndexedDB habilitados |
| **Bridge JS ➔ Backend** | `window.__dx_send__(action, payload)` | `@JavascriptInterface public void __dx_send__(...)` |
| **Bridge Backend ➔ JS** | `dxgui_eval_js("window.__dx_receive__(...)")` | `webView.evaluateJavascript("window.__dx_receive__(...)", null)` |
### 2.3. Plano A vs. Plano B (ProDeNov 1.2.1)
* **Plano A (Compilação On-Demand via Java + D8):**
  * O código-fonte `MainActivity.java` fica aberto na pasta de templates.
  * O `apk_builder.py` compila o Java com `javac` contra o `android.jar` e gera o `classes.dex` via `d8`.
* **Plano B (Casca Universal Dex Imutável - Zero-Compile):**
  * O `MainActivity` é compilado uma única vez e gera um `classes.dex` genérico de 18 KB.
  * Todas as aplicações móveis do Benzaiten passam a ser puramente a substituição da pasta `assets/` (HTML/CSS/JS) e a reescrita do `AndroidManifest.xml` via `aapt2 link`.
  * **Vantagem:** O tempo de build cai para **menos de 1 segundo**, ideal para o processador Celeron do Amaranth.
### 2.4. Tasklist do RIT 2
- [ ] Criar estrutura do template `android_sys/templates/benzaiten_shell/`.
- [ ] Escrever `AndroidManifest.xml` estritamente delimitado (sem permissões abusivas, tela cheia, rotação adaptativa).
- [ ] Escrever `MainActivity.java` implementando o contrato `HermesMobileBridge` (`__dx_send__` e `__dx_receive__`).
- [ ] Criar o injetor de assets (`index.html`, estilos e scripts).
- [ ] Validar a paridade do bridge com o `HermesRouter.py` existente no desktop.
---
# PARTE III: ESBOÇO DOS PLACEHOLDERS (ProDeNov 2.x)
Os arquivos a seguir definem o contrato estrutural das duas fases, contendo cabeçalhos relativos, docstrings de responsabilidade e imports declarativos.
### Placeholder 1: `android_sys/core/sdk_installer.py`
```python
# -*- coding: utf-8 -*-
# android_sys/core/sdk_installer.py
"""
Hefesto: Gerenciador de Instalação e Auditoria do Android SDK Mínimo (Headless).
Responsável pela aquisição cirúrgica de aapt2, d8, zipalign e android.jar
sem necessidade de instalação do Android Studio ou do daemon do Gradle.
"""
from __future__ import annotations
import os
import sys
import shutil
import urllib.request
import zipfile
from pathlib import Path
from typing import Dict, Tuple
# Constantes de Topologia
PROJECT_ROOT = Path(__file__).resolve().parents[2]
BIN_ANDROID_DIR = PROJECT_ROOT / "bin" / "android"
BUILD_TOOLS_DIR = BIN_ANDROID_DIR / "build-tools"
# URLs oficiais e fixas dos binários headless
AAPT2_STANDALONE_URL = "https://dl.google.com/dl/android/maven2/com/android/tools/build/aapt2/8.2.2-10154469/aapt2-8.2.2-10154469-windows.jar"
COMMANDLINE_TOOLS_URL = "https://dl.google.com/android/repository/commandlinetools-win-11076708_latest.zip"
def get_required_tools() -> Dict[str, Path]:
    """Retorna o dicionário de ferramentas essenciais para build sem Gradle."""
    return {
        "aapt2": BUILD_TOOLS_DIR / "aapt2.exe",
        "d8": BUILD_TOOLS_DIR / "d8.bat",
        "zipalign": BUILD_TOOLS_DIR / "zipalign.exe",
        "apksigner": BUILD_TOOLS_DIR / "apksigner.bat",
        "android_jar": BUILD_TOOLS_DIR / "android.jar",
    }
def audit_sdk_tools() -> Dict[str, bool]:
    """Inspeciona o disco e verifica quais ferramentas estão presentes e executáveis."""
    tools = get_required_tools()
    return {name: path.exists() and path.stat().st_size > 1024 for name, path in tools.items()}
def is_sdk_ready() -> bool:
    """Retorna True se todo o kit cirúrgico estiver pronto para compilação."""
    return all(audit_sdk_tools().values())
def install_minimal_sdk(dry_run: bool = True) -> Tuple[bool, str]:
    """
    Executa o download e instalação cirúrgica dos componentes necessários.
    Suporta salvaguarda dry-run obrigatória (ProDeNov 5.3).
    """
    # Fluxo a ser implementado no RIT 1
    raise NotImplementedError("Implementação controlada no RIT 1.")
```
### Placeholder 2: `android_sys/core/apk_builder.py`
```python
# -*- coding: utf-8 -*-
# android_sys/core/apk_builder.py
"""
Hefesto / Hera: Motor de Compilação e Empacotamento Autônomo de APKs Benzaiten.
Executa o pipeline atômico:
  1. aapt2 compile/link (Manifesto + Recursos)
  2. d8 (Conversão Java Bytecode ➔ classes.dex)
  3. Injeção de Assets HTML/JS/CSS do Benzaiten
  4. zipalign (Alinhamento de 4 bytes)
  5. apksigner (Assinatura com chave de debug criptográfica)
"""
from __future__ import annotations
import subprocess
import os
import shutil
from pathlib import Path
from typing import Tuple, Optional
from android_sys.core import sdk_installer
PROJECT_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_DIR = PROJECT_ROOT / "android_sys" / "templates" / "benzaiten_shell"
BUILD_CACHE_DIR = PROJECT_ROOT / "data" / "android_build"
def preflight_build_check(source_html_dir: Path) -> Tuple[bool, str]:
    """
    Valida a existência dos assets de frontend e integridade das ferramentas.
    Responde: O quê, Onde e Por quê antes de disparar o compilador.
    """
    if not sdk_installer.is_sdk_ready():
        return False, "Ferramentas do SDK incompletas. Execute 'sysutils android sdk setup'."
    if not source_html_dir.exists() or not (source_html_dir / "index.html").exists():
        return False, f"Diretório fonte '{source_html_dir}' não contém um 'index.html' válido."
    return True, "Preflight de build aprovado."
def build_benzaiten_apk(
    app_name: str,
    package_id: str,
    source_html_dir: Path,
    output_apk: Path,
    use_prebaked_dex: bool = True,
    dry_run: bool = False
) -> Tuple[bool, str]:
    """
    Executa o pipeline completo de compilação sem intervenção de IDE externa.
    """
    # Fluxo a ser implementado no RIT 2
    raise NotImplementedError("Implementação controlada no RIT 2.")
```
### Placeholder 3: `android_sys/templates/benzaiten_shell/AndroidManifest.xml`
```xml
<!-- android_sys/templates/benzaiten_shell/AndroidManifest.xml -->
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.doxoade.benzaiten"
    android:versionCode="1"
    android:versionName="1.0.0">
    <uses-sdk android:minSdkVersion="24" android:targetSdkVersion="34" />
    <!-- Permissões mínimas para inter-operabilidade local / dev -->
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
    <application
        android:label="Benzaiten NeoGUI"
        android:hardwareAccelerated="true"
        android:usesCleartextTraffic="true"
        android:theme="@android:style/Theme.NoTitleBar.Fullscreen">
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|keyboardHidden">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
```
### Placeholder 4: `android_sys/templates/benzaiten_shell/src/MainActivity.java`
```java
/* android_sys/templates/benzaiten_shell/src/MainActivity.java */
package com.doxoade.benzaiten;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.util.Log;
/**
 * Benzaiten Mobile Shell: Hospedeiro de UI ultraleve.
 * Espelha a funcionalidade do dxgui_win.c / HermesRouter no Android.
 */
public class MainActivity extends Activity {
    private WebView webView;
    private static final String TAG = "BenzaitenMobile";
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        webView = new WebView(this);
        WebSettings settings = webView.getSettings();
        // Habilitações vitais para UI reativa sem lag
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(true);
        // Bridge Hermes Mobile: JS chama window.__dx_native__.send(...)
        webView.addJavascriptInterface(new HermesBridge(), "__dx_native__");
        webView.setWebViewClient(new WebViewClient());
        webView.setWebChromeClient(new WebChromeClient());
        // Carrega o app empacotado nos assets locais
        webView.loadUrl("file:///android_asset/index.html");
        setContentView(webView);
    }
    public class HermesBridge {
        @JavascriptInterface
        public void send(String payload) {
            Log.d(TAG, "Hermes Message Received: " + payload);
            // Ponto de integração: redirecionamento para o sistema local ou ADB
        }
    }
}
```
---
# PARTE IV: RITUAL DE TESTES & HOMOLOGAÇÃO (RIT Loop — ProDeNov 5.6)
Seguindo o princípio de testagem calma e sem *development hell* (`Discussão ➔ Implementação ➔ Teste ➔ Validação`):
```text
[RIT 1: Ferramental]
   1. Executar: sysutils android sdk status
      - Confirmação visual do checklist das 5 ferramentas essenciais.
   2. Executar: sysutils android sdk setup
      - Baixa as ferramentas e confirma ausência de erros no PATH/diretórios.
[RIT 2: Casca e Compilação]
   3. Executar: sysutils android build --test-shell
      - Gera o primeiro APK teste (menos de 1 MB) na pasta data/android_build/.
   4. Executar: sysutils android deploy
      - Envia o APK pelo ar (Wi-Fi) para o celular 192.168.18.105 e abre a tela via Scrcpy.
```
Com esta base delimitada e validada segundo os cânones do `ProDeNov`, podemos avançar para a **codificação do RIT 1** com total segurança e clareza de escopo.
````
### ⚡ [Zeus] `android_sys/cli/cmd_android.py`
- **Complexity:** 26 | **Status:** stable
- **Functions:** cli, sdk_group, cmd_sdk_status, cmd_sdk_setup, cmd_pair, cmd_connect, cmd_mirror, cmd_otg, cmd_devices, cmd_build, cmd_run, audio_group, cmd_audio_patch, cmd_audio_restore, cmd_audio_probe, cmd_audio_monitor, cmd_audio_apps
```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import click
from pathlib import Path
from android_sys.core import (
    installer, adb_manager, scrcpy_runner, sdk_installer, apk_builder, audio_policy, audio_monitor
)
@click.group(nm="android")
def cli(): pass
@cli.group("sdk")
def sdk_group(): pass
@sdk_group.command("status")
def cmd_sdk_status():
    click.secho("\n" + "=" * 75, fg="cyan")
    click.secho(" 🛡️  AUDITORIA FORENSE: ANDROID SDK HEADLESS (SEM GRADLE)", fg="cyan", bold=True)
    click.secho("=" * 75, fg="cyan")
    audit = sdk_installer.audit_sdk_tools()
    click.echo(f"  {'FERRAMENTA':<15} | {'STATUS':<10} | {'TAMANHO':>10} | CAMINHO")
    click.echo("  " + "-" * 71)
    for nm, info in audit.items():
        cor = "green" if "✔" in info["status"] else "yellow" if "⚠" in info["status"] else "red"
        sts_styled = click.style(info["status"], fg=cor, bold=True)
        click.echo(f"  {name:<15} | {status_styled:<19} | {info['size_formatted']:>10} | {info['path']}")
    click.echo("=" * 75)
    if sdk_installer.is_sdk_ready(): click.secho("✔ [PRONTO] Todas as ferramentas essenciais para build estão operacionais!\n", fg="green", bold=True)
    else: click.secho("⚠ [INCOMPLETO] Execute 'sysutils android sdk setup' para simular ou '--apply' para baixar.\n", fg="yellow")
@sdk_group.command("setup")
@click.option("--apply", "apply_changes", is_flag=True, help="Efetua o download real. Sem isto roda em Dry-Run seguro.")
def cmd_sdk_setup(apply_changes: bool):
    modo = "EXECUÇÃO REAL" if apply_changes else "DRY-RUN (Simulação Segura)"
    click.secho(f"\n[*] Iniciando procedimento de setup do SDK Headless [{modo}]...", fg="cyan", bold=True)
    ok, msg, logs = sdk_installer.install_minimal_sdk(apply_changes=apply_changes)
    for l in logs: click.echo(f"  {l}")
    if ok:
        cor = "green" if apply_changes else "cyan"
        click.secho(f"\n[{'SUCESSO' if apply_changes else 'SIMULAÇÃO OK'}] {msg}", fg=cor, bold=True)
        if not apply_changes:
            click.secho("👉 Para autorizar o download cirúrgico dos ~83 MB, execute:", fg="yellow")
            click.secho("   sysutils android sdk setup --apply\n", fg="yellow", bold=True)
    else: click.secho(f"\n✘ [FALHA] {msg}\n", fg="red", bold=True)
@cli.command("pair")
@click.argument("target", required=False)
@click.argument("code", required=False)
def cmd_pair(tgt: str | None, code: str | None):
    installer.ensure_binaries()
    if not tgt: tgt = click.prompt("Digite o IP:Porta da caixa de pareamento (ex: 192.168.18.105:45817)")
    if not code: code = click.prompt("Digite o código de pareamento de 6 dígitos (ex: 271711)")
    click.secho(f"[*] Pareando com {target}...", fg="cyan")
    ok, msg = adb_manager.pair_device(tgt, code)
    if ok:
        click.secho(f"\n✔ [SUCESSO] Celular pareado com sucesso!", fg="green", bold=True)
        click.echo("👉 1. Feche a caixa de pareamento no celular.")
        click.echo("👉 2. Veja a porta principal na tela de Depuração sem fio.")
        ip = target.split(":")[0]
        click.secho(f"👉 3. Execute: sysutils android connect {ip}:<PORTA_PRINCIPAL>\n", fg="yellow", bold=True)
    else: click.secho(f"\n✘ [FALHA] {msg}", fg="red")
@cli.command("connect")
@click.argument("target", required=False)
def cmd_connect(tgt: str | None):
    installer.ensure_binaries()
    if not tgt:
        cfg = adb_manager.load_config()
        lst_ip = cfg.get("last_ip", "192.168.18.105")
        tgt = click.prompt("Digite a porta (ou IP:porta)", default=f"{last_ip}:5555")
    click.secho(f"[*] Conectando ao Android em {target}...", fg="cyan")
    ok, msg = adb_manager.connect_device(tgt)
    if ok:
        click.secho(f"✔ [CONECTADO] {msg}", fg="green", bold=True)
        click.echo("👉 Para abrir a tela no PC: sysutils android mirror")
    else: click.secho(f"✘ [FALHA] {msg}", fg="red")
@cli.command("mirror")
@click.option("--fps", default=60, show_default=True, help="Taxa de quadros máxima.")
@click.option("--size", default=1024, show_default=True, help="Resolução máxima.")
@click.option("--pc-audio", is_flag=True, help="Envia áudio para o PC (Padrão: mantém no celular).")
def cmd_mirror(fps: int, size: int, pc_audio: bool):
    installer.ensure_binaries()
    devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[ERRO] Nenhum celular conectado. Conecte primeiro com 'sysutils android connect'.", fg="red")
        return
    tgt = devs[0]
    click.secho(f"[*] Espelhando {target} ({fps} FPS) | Áudio no Celular...", fg="cyan")
    proc = scrcpy_runner.start_scrcpy(tgt, mode="mirror", max_fps=fps, max_size=size, forward_audio=pc_audio)
    proc.wait()
@cli.command("otg")
def cmd_otg():
    installer.ensure_binaries()
    devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[ERRO] Nenhum celular conectado.", fg="red")
        return
    tgt = devs[0]
    click.secho(f"[*] Modo KVM ativo em {target} (Zero uso de CPU/Vídeo)...", fg="cyan")
    proc = scrcpy_runner.start_scrcpy(tgt, mode="otg")
    proc.wait()
@cli.command("devices")
def cmd_devices():
    installer.ensure_binaries()
    devs = adb_manager.get_connected_devices()
    click.echo("\n--- DISPOSITIVOS ANDROID CONECTADOS ---")
    if not devs: click.secho("  ○ Nenhum aparelho conectado via Wi-Fi.", fg="yellow")
    for d in devs: click.secho(f"  ● {d} (Ativo)", fg="green", bold=True)
    click.echo("---------------------------------------\n")
@cli.command("build")
@click.option("--source", "src_dir", type=click.Path(exists=True, file_okay=False), default=None,
              help="Diretório de assets HTML/JS customizados. Padrão: template Benzaiten.")
@click.option("--out", "out_file", type=click.Path(dir_okay=False), default=None,
              help="Caminho de saída do APK gerado.")
@click.option("--apply", "apply_changes", is_flag=True, help="Efetua o build real. Padrão: Dry-Run seguro.")
def cmd_build(src_dir: str | None, out_file: str | None, apply_changes: bool):
    modo = "EXECUÇÃO REAL" if apply_changes else "DRY-RUN (Simulação)"
    click.secho(f"\n[*] Iniciando pipeline de build Benzaiten NeoGUI [{modo}]...", fg="cyan", bold=True)
    src_pth = Path(src_dir) if src_dir else None
    dest_pth = Path(out_file) if out_file else None
    ok, msg, logs = apk_builder.build_apk(
        source_assets_dir=src_pth,
        output_apk=dest_pth,
        dry_run=not apply_changes
    )
    for l in logs: click.echo(f"  {l}")
    if ok:
        cor = "green" if apply_changes else "cyan"
        click.secho(f"\n[{'SUCESSO' if apply_changes else 'SIMULAÇÃO OK'}] {msg}", fg=cor, bold=True)
        if not apply_changes: click.secho("👉 Para efetivar a geração do APK, execute: sysutils android build --apply\n", fg="yellow", bold=True)
    else: click.secho(f"\n✘ [FALHA] {msg}\n", fg="red", bold=True)
@cli.command("run")
@click.option("--source", "src_dir", type=click.Path(exists=True, file_okay=False), default=None,
              help="Diretório de assets customizados.")
def cmd_run(src_dir: str | None):
    click.secho("\n🚀 [AUTO-RUN] Disparando pipeline completo de desenvolvimento móvel...", fg="cyan", bold=True)
    src_pth = Path(src_dir) if src_dir else None
    ok_b, msg_b, logs_b = apk_builder.build_apk(source_assets_dir=src_pth, dry_run=False)
    if not ok_b:
        click.secho(f"✘ [FALHA NO BUILD] {msg_b}", fg="red")
        return
    apk_pth = Path(apk_builder.BUILD_DIR / "benzaiten_app.apk")
    click.secho(f"✔ [BUILD OK] {apk_path.name} pronto para envio.", fg="green")
    devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[!] Celular desconectado. Tentando reconexão Wi-Fi...", fg="yellow")
        adb_manager.connect_device("192.168.18.105")
        devs = adb_manager.get_connected_devices()
    if not devs:
        click.secho("[ERRO] Não foi possível localizar o celular na rede Wi-Fi. Conecte com 'sysutils android connect'.", fg="red")
        return
    tgt = devs[0]
    click.secho(f"[*] Instalando {apk_path.name} em {target} pelo ar...", fg="cyan")
    ok_i, msg_i = adb_manager.install_apk(tgt, apk_pth)
    if not ok_i:
        click.secho(f"✘ [FALHA NA INSTALAÇÃO] {msg_i}", fg="red")
        return
    click.secho("✔ [INSTALADO] Iniciando espelhamento de tela e áudio no celular...", fg="green", bold=True)
    adb_manager.run_adb(["-s", tgt, "shell", "monkey", "-p", "com.doxoade.benzaiten", "-c", "android.intent.category.LAUNCHER", "1"])
    proc = scrcpy_runner.start_scrcpy(tgt, mode="mirror", max_fps=60, max_size=1024, forward_audio=False)
    proc.wait()
@cli.group("audio")
def audio_group(): pass
@audio_group.command("patch")
@click.option("--apps", "-a", required=True,
              help="Pacotes separados por vírgula (ex: com.spotify.music,com.google.android.youtube).")
@click.option("--mode", type=click.Choice(audio_policy.AUDIO_MODES),
              default="mix", show_default=True,
              help="mix=paralelismo total; duck=abaixa volume; exclusive=padrão Android.")
@click.option("--apply", "apply_changes", is_flag=True,
              help="Efetua a alteração real via ADB. Sem isto, DRY-RUN.")
def cmd_audio_patch(apps: str, mode: str, apply_changes: bool):
    pkg_list = [p.strip() for p in apps.split(",") if p.strip()]
    modo_str = "EXECUÇÃO REAL" if apply_changes else "DRY-RUN"
    click.secho(f"\n[*] AudioPatch [{modo_str}] modo='{mode}' pacotes={pkg_list}", fg="cyan", bold=True)
    ok, msg, logs = audio_policy.apply_audio_policy(
        packages=pkg_list, mode=mode, dry_run=not apply_changes
    )
    for l in logs: click.echo(f"  {l}")
    cor = "green" if ok and apply_changes else ("cyan" if ok else "red")
    click.secho(f"\n[{'OK' if ok else 'FALHA'}] {msg}\n", fg=cor, bold=True)
@audio_group.command("restore")
@click.option("--apps", "-a", required=True, help="Pacotes a reverter (separados por vírgula).")
def cmd_audio_restore(apps: str):
    pkg_list = [p.strip() for p in apps.split(",") if p.strip()]
    click.secho(f"\n[*] Restaurando foco padrão para {pkg_list}...", fg="cyan")
    ok, msg, logs = audio_policy.restore_audio_policy(pkg_list)
    for l in logs: click.echo(f"  {l}")
    click.secho(f"\n[{'OK' if ok else 'FALHA'}] {msg}\n",
                fg="green" if ok else "red", bold=True)
@audio_group.command("probe")
def cmd_audio_probe():
    click.secho("\n🔍 AudioProbe — Pilha de Foco Atual", fg="cyan", bold=True)
    holders = audio_policy.list_active_focus_holders()
    click.echo(audio_policy.format_probe_report(holders))
@audio_group.command("monitor")
@click.option("--interval", default=1.0, show_default=True, type=float,
              help="Intervalo de polling (segundos).")
@click.option("--duration", default=60.0, show_default=True, type=float,
              help="Duração total do monitoramento (segundos).")
def cmd_audio_monitor(interval: float, duration: float):
    click.secho(f"\n👁  AudioMonitor [{duration}s @ {interval}s]...", fg="cyan", bold=True)
    events = audio_monitor.monitor_focus(
        interval=interval, duration=duration,
        on_event=lambda e: click.echo(audio_monitor.format_event(e)),
    )
    click.secho(f"\n[*] {len(events)} evento(s) capturado(s).", fg="green")
@audio_group.command("apps")
@click.argument("needle")
def cmd_audio_apps(needle: str):
    devs = adb_manager.get_connected_devices()
    if not devs: click.secho("[ERRO] Nenhum dispositivo conectado.", fg="red"); return
    pkgs = adb_manager.list_packages_matching(devs[0], needle)
    if not pkgs: click.secho(f"○ Nenhum pacote contém '{needle}'.", fg="yellow"); return
    for p in pkgs: click.secho(f"  ● {p}", fg="green")
```
### ⚡ [Poseidon] `android_sys/core/adb_manager.py`
- **Complexity:** 20 | **Status:** stable
- **Functions:** save_last_ip, load_config, run_adb, pair_device, connect_device, get_connected_devices, install_apk, scan_and_auto_connect, set_appop, get_appop, dumpsys_audio, list_packages_matching
```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import json
import socket
import subprocess
from pathlib import Path
from typing import List, Optional, Tuple
from android_sys.core.installer import get_binary_paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_FILE = PROJECT_ROOT / "data" / "android_config.json"
def save_last_ip(ip: str):
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    cfg = load_config()
    cfg["last_ip"] = ip
    CONFIG_FILE.write_text(json.dumps(cfg, indent=2), encoding="utf-8")
def load_config() -> dict:
    if CONFIG_FILE.exists():
        try: return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        except Exception: pass
    return {}
def run_adb(args: List[str]) -> subprocess.CompletedProcess:
    adb_bin = get_binary_paths()["adb"]
    cmd = [str(adb_bin)] + args
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
def pair_device(ip_port: str, code: str) -> Tuple[bool, str]:
    res = run_adb(["pair", ip_port, code])
    out = res.stdout.strip() or res.stderr.strip()
    suc = "successfully paired" in out.lower() or res.returncode == 0
    if suc and ":" in ip_port: save_last_ip(ip_port.split(":")[0])
    return suc, out
def connect_device(tgt: str) -> Tuple[bool, str]:
    cfg = load_config()
    lst_ip = cfg.get("last_ip", "192.168.18.105")
    if target.isdigit(): tgt = f"{last_ip}:{target}"
    elif target.startswith(":"): tgt = f"{last_ip}{target}"
    elif ":" not in tgt: tgt = f"{target}:5555"
    if ":" in tgt and not target.startswith(":"): save_last_ip(target.split(":")[0])
    res = run_adb(["connect", tgt])
    out = res.stdout.strip() or res.stderr.strip()
    suc = "connected to" in out.lower()
    return suc, out
def get_connected_devices() -> List[str]:
    res = run_adb(["devices"])
    devices = []
    for ln in res.stdout.splitlines()[1:]:
        parts = line.strip().split()
        if len(parts) >= 2 and parts[1] == "device": devices.append(parts[0])
    return devices
def install_apk(device_target: str, apk_pth: Path) -> Tuple[bool, str]:
    if not apk_path.exists(): return False, f"Arquivo não encontrado: {apk_path}"
    res = run_adb(["-s", device_target, "install", "-r", str(apk_path.resolve())])
    out = res.stdout.strip() or res.stderr.strip()
    suc = "success" in out.lower()
    return suc, out
def scan_and_auto_connect(ip: str | None = None) -> Tuple[bool, str]:
    tgt_ip = ip or load_config().get("last_ip", "192.168.18.105")
    if not tgt_ip: return False, "Nenhum IP registrado. Conecte ao menos uma vez informando IP:porta."
    print(f"[*] Varrendo portas ativas no celular ({target_ip})...")
    candidate_ports = []
    for port in range(35000, 45001):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.015)
        if s.connect_ex((tgt_ip, port)) == 0: candidate_ports.append(port)
        s.close()
        if len(candidate_ports) >= 2: break
    if not candidate_ports: return False, f"Nenhuma porta de depuração aberta detectada em {target_ip}."
    for p in candidate_ports:
        ok, msg = connect_device(f"{target_ip}:{p}")
        if ok: return True, f"Conectado com sucesso em {target_ip}:{p}!"
    return False, "Portas localizadas, mas o celular recusou a conexão."
def set_appop(
    device_target: str,
    package: str,
    op: str,
    mode: str,
) -> Tuple[bool, str]:
    res = run_adb(["-s", device_target, "shell", "appops", "set", package, op, mode])
    out = (res.stdout.strip() or res.stderr.strip())
    suc = res.returncode == 0 and "error" not in out.lower()
    return suc, out
def get_appop(
    device_target: str,
    package: str,
    op: str,
) -> Tuple[bool, str]:
    res = run_adb(["-s", device_target, "shell", "appops", "get", package, op])
    out = (res.stdout.strip() or res.stderr.strip())
    suc = res.returncode == 0
    return suc, out
def dumpsys_audio(
    device_target: str,
) -> Tuple[bool, str]:
    res = run_adb(["-s", device_target, "shell", "dumpsys", "audio"])
    out = (res.stdout or res.stderr or "")
    suc = res.returncode == 0 and len(out) > 100
    return suc, out
def list_packages_matching(
    device_target: str,
    needle: str,
) -> List[str]:
    res = run_adb(["-s", device_target, "shell", "pm", "list", "packages"])
    if res.returncode != 0: return []
    needle_lc = needle.lower()
    matches: List[str] = []
    for ln in res.stdout.splitlines():
        ln = line.strip()
        if not line.startswith("package:"): continue
        pkg = ln[len("package:"):].strip()
        if needle_lc in pkg.lower(): matches.append(pkg)
    return sorted(matches)
```
### ⚡ [Dionísio] `android_sys/core/apk_builder.py`
- **Complexity:** 25 | **Status:** stable
- **Functions:** preflight_check, _clean_res_dir, _ensure_main_activity_source, build_apk, _sign_apk_official
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations
```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import os, sys, shutil, zipfile, subprocess
from pathlib import Path
from typing import Tuple, List, Optional
from android_sys.core import sdk_installer
PROJECT_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_DIR = PROJECT_ROOT / "android_sys" / "templates" / "benzaiten_shell"
BUILD_DIR = PROJECT_ROOT / "data" / "android_build"
def preflight_check(source_assets_dir: Path | None = None) -> Tuple[bool, str]:
    sdk_installer.inject_java_env()
    ok_shz, msg_shz = sdk_installer.ensure_shizuku_libs()
    if not ok_shz: return False, msg_shz
    tools = sdk_installer.get_required_tools()
    for nm in ["aapt2", "zipalign", "android_jar"]:
        if not tools[nm].exists():  return False, f"Ferramenta '{name}' ausente. Execute 'sysutils android sdk setup --apply'."
    return True, "Preflight aprovado."
def _clean_res_dir(res_dir: Path):
    for py_fl in res_dir.rglob("*.py"):
        try: py_file.unlink()
        except: pass
    for cch_dir in res_dir.rglob("__pycache__"):
        try: shutil.rmtree(cch_dir)
        except: pass
def _ensure_main_activity_source(src_file: Path):
    src_file.parent.mkdir(parents=True, exist_ok=True)
    if not src_file.exists():
        src_file.write_text("""package com.doxoade.benzaiten;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.util.Log;
public class MainActivity extends Activity {
    private WebView webView;
    private static final String TAG = "BenzaitenMobile";
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        webView = new WebView(this);
        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(true);
        webView.addJavascriptInterface(new HermesBridge(), "__dx_native__");
        webView.setWebViewClient(new WebViewClient());
        webView.setWebChromeClient(new WebChromeClient());
        webView.loadUrl("file:///android_asset/index.html");
        setContentView(webView);
    }
    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) {
            webView.goBack();
        } else {
            super.onBackPressed();
        }
    }
    public class HermesBridge {
        @JavascriptInterface
        public void send(String payload) {
            Log.d(TAG, "Hermes Message Received: " + payload);
            webView.post(new Runnable() {
                @Override
                public void run() {
                    String echo = "{\\\"status\\\":\\\"success\\\",\\\"payload\\\":{\\\"pong\\\":true}}";
                    webView.evaluateJavascript("window.__dx_receive__('" + echo + "');", null);
                }
            });
        }
    }
}
""", encoding="utf-8")
def build_apk(
    app_name: str = "Benzaiten NeoGUI",
    package_id: str = "com.doxoade.benzaiten",
    source_assets_dir: Path | None = None,
    output_apk: Path | None = None,
    dry_run: bool = False
) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    ok_pre, err_pre = preflight_check(source_assets_dir)
    if not ok_pre: return False, err_pre, logs
    out_final = output_apk or (BUILD_DIR / "benzaiten_app.apk")
    assets_dir = source_assets_dir or (TEMPLATES_DIR / "assets")
    logs.append(f"Aplicação  : {app_name} ({package_id})")
    logs.append(f"Assets     : {assets_dir}")
    logs.append(f"Destino APK: {out_final}")
    if dry_run:
        logs.append("[DRY-RUN] Simulação das etapas:")
        logs.append("  1. aapt2 compile/link -> unaligned.apk")
        logs.append("  2. javac + d8 -> classes.dex")
        logs.append("  3. zip inject -> classes.dex + assets/")
        logs.append("  4. zipalign 4 -> aligned.apk")
        logs.append("  5. apksigner v2/v3 -> benzaiten_app.apk")
        return True, "Simulação de compilação bem-sucedida.", logs
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    tools = sdk_installer.get_required_tools()
    tmp_res_zip = BUILD_DIR / "res.zip"
    tmp_unaligned_apk = BUILD_DIR / "unaligned.apk"
    tmp_aligned_apk = BUILD_DIR / "aligned.apk"
    tmp_classes_dir = BUILD_DIR / "classes"
    res_dir = TEMPLATES_DIR / "res"
    _clean_res_dir(res_dir)
    logs.append("[*] Compilando recursos visuais com aapt2...")
    cmd_cmp = [str(tools["aapt2"]), "compile", "--dir", str(res_dir), "-o", str(tmp_res_zip)]
    p_comp = subprocess.run(cmd_cmp, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p_comp.returncode != 0: return False, f"Falha no aapt2 compile: {p_comp.stderr or p_comp.stdout}", logs
    logs.append("[*] Vinculando manifesto e gerando APK base...")
    mnf_pth = TEMPLATES_DIR / "AndroidManifest.xml"
    cmd_lnk = [
        str(tools["aapt2"]), "link",
        "-I", str(tools["android_jar"]),
        "--manifest", str(mnf_pth),
        str(tmp_res_zip),
        "-o", str(tmp_unaligned_apk),
        "--auto-add-overlay"
    ]
    p_lnk = subprocess.run(cmd_lnk, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p_link.returncode != 0: return False, f"Falha no aapt2 link: {p_link.stderr or p_link.stdout}", logs
    logs.append("[*] Compilando MainActivity.java e gerando classes.dex...")
    dex_out = BUILD_DIR / "classes.dex"
    java_src = TEMPLATES_DIR / "src" / "MainActivity.java"
    _ensure_main_activity_source(java_src)
    javac_bin = sdk_installer.find_java_tool("javac")
    libs_dir = TEMPLATES_DIR / "libs"
    libs_jars = [str(p) for p in libs_dir.glob("*.jar")] if libs_dir.exists() else []
    cp_list = [str(tools["android_jar"])] + libs_jars
    cp_str = os.pathsep.join(cp_list)
    if javac_bin:
        tmp_classes_dir.mkdir(parents=True, exist_ok=True)
        cmd_javac = [
            javac_bin, "-cp", cp_str,
            "-d", str(tmp_classes_dir),
            str(java_src)
        ]
        p_javac = subprocess.run(cmd_javac, capture_output=True, text=True)
        if p_javac.returncode != 0: return False, f"Falha no javac: {p_javac.stderr}", logs
        cls_files = [str(p) for p in tmp_classes_dir.rglob("*.class")]
        cmd_d8 = [str(tools["d8"]), "--output", str(BUILD_DIR), "--min-api", "24"]
        cmd_d8.extend(libs_jars)
        cmd_d8.extend(cls_files)
        p_d8 = subprocess.run(cmd_d8, shell=True, capture_output=True, text=True)
        if p_d8.returncode != 0: return False, f"Falha no d8: {p_d8.stderr}", logs
    else: return False, "Compilador 'javac' não encontrado.", logs
    logs.append("[*] Injetando classes.dex e assets HTML/JS...")
    with zipfile.ZipFile(tmp_unaligned_apk, "a", compression=zipfile.ZIP_DEFLATED) as z_out:
        if dex_out.exists(): z_out.write(dex_out, arcname="classes.dex")
        for rt, _, files in os.walk(assets_dir):
            for fl in files:
                f_pth = Path(rt) / fl
                rel_pth = f_path.relative_to(assets_dir)
                z_out.write(f_pth, arcname=f"assets/{rel_path.as_posix()}")
    logs.append("[*] Alinhando memória de 4 bytes com zipalign...")
    tmp_aligned_apk.unlink(missing_ok=True)
    cmd_align = [str(tools["zipalign"]), "-p", "-f", "4", str(tmp_unaligned_apk), str(tmp_aligned_apk)]
    p_align = subprocess.run(cmd_align, capture_output=True, text=True)
    if p_align.returncode != 0: return False, f"Falha no zipalign: {p_align.stderr or p_align.stdout}", logs
    logs.append("[*] Assinando pacote com apksigner (v2/v3 compatível com Android 13)...")
    out_final.unlink(missing_ok=True)
    ok_sign, msg_sign = _sign_apk_official(tmp_aligned_apk, out_final, tools)
    if not ok_sign: return False, msg_sign, logs
    tmp_res_zip.unlink(missing_ok=True)
    tmp_unaligned_apk.unlink(missing_ok=True)
    tmp_aligned_apk.unlink(missing_ok=True)
    if tmp_classes_dir.exists(): shutil.rmtree(tmp_classes_dir, ignore_errors=True)
    sz_kb = out_final.stat().st_size / 1024
    logs.append(f"✔ [OK] APK compilado e assinado: {out_final.name} ({size_kb:.1f} KB)")
    return True, f"APK gerado em {out_final}", logs
def _sign_apk_official(src_apk: Path, dest_apk: Path, tools: dict) -> Tuple[bool, str]:
    sdk_installer.inject_java_env()
    keystore_pth = BUILD_DIR / "debug.keystore"
    keytool_bin = sdk_installer.find_java_tool("keytool")
    if keystore_path.exists():
        try:
            head = keystore_path.read_bytes()[:4]
            if head == b"\xfe\xed\xfe\xed" or keystore_path.stat().st_size < 2100: keystore_path.unlink()
        except Exception: pass
    if not keystore_path.exists() and keytool_bin:
        cmd_gen = [
            keytool_bin, "-genkeypair", "-v",
            "-keystore", str(keystore_pth),
            "-storetype", "PKCS12",
            "-storepass", "android",
            "-alias", "androiddebugkey",
            "-keypass", "android",
            "-keyalg", "RSA",
            "-keysize", "2048",
            "-validity", "10000",
            "-dname", "CN=Android Debug,O=Android,C=US"
        ]
        res_key = subprocess.run(cmd_gen, capture_output=True, text=True)
        if res_key.returncode != 0: return False, f"Falha ao gerar debug.keystore: {res_key.stderr or res_key.stdout}"
    if keystore_path.exists():
        cmd_sign = [
            str(tools["apksigner"]), "sign",
            "--ks", str(keystore_pth),
            "--ks-pass", "pass:android",
            "--ks-key-alias", "androiddebugkey",
            "--key-pass", "pass:android",
            "--out", str(dest_apk),
            str(src_apk)
        ]
        res = subprocess.run(cmd_sign, shell=True, capture_output=True, text=True)
        if res.returncode == 0: return True, "Assinatura v2/v3 oficial validada."
        else: return False, f"Falha no apksigner: {res.stderr or res.stdout}"
    return False, "Não foi possível assinar o APK. keytool ou apksigner indisponíveis."
```
### ⚡ [Poseidon] `android_sys/core/audio_monitor.py`
- **Complexity:** 0 | **Status:** stable
- **Functions:** snapshot_focus_state, diff_focus_states, monitor_focus, format_event
```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import time
from typing import Callable, Dict, List, Optional
def snapshot_focus_state() -> Dict: raise NotImplementedError("RIT-B: implementar snapshot_focus_state.")
def diff_focus_states(
    prev: Dict,
    curr: Dict,
) -> List[Dict]:
    raise NotImplementedError("RIT-B: implementar diff_focus_states.")
def monitor_focus(
    interval: float = 1.0,
    duration: float = 60.0,
    on_event: Optional[Callable[[Dict], None]] = None,
) -> List[Dict]:
    raise NotImplementedError("RIT-B: implementar monitor_focus.")
def format_event(event: Dict) -> str: raise NotImplementedError("RIT-B: implementar format_event.")
```
### ⚡ [Poseidon] `android_sys/core/audio_policy.py`
- **Complexity:** 31 | **Status:** stable
- **Functions:** load_audio_config, save_audio_config, resolve_audio_mode, build_appops_commands, _get_target_device, apply_audio_policy, restore_audio_policy, list_active_focus_holders, format_probe_report
```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from android_sys.core import adb_manager
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_FILE = PROJECT_ROOT / "data" / "android_config.json"
AUDIO_MODES = ("exclusive", "duck", "mix")
APPOP_KEY = "TAKE_AUDIO_FOCUS"
def load_audio_config() -> Dict:
    if CONFIG_FILE.exists():
        try:
            dat = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            audio = data.get("audio", {})
            if isinstance(audio, dict):
                return {
                    "mode": audio.get("mode", "mix"),
                    "packages": list(audio.get("packages", [])),
                }
        except Exception: pass
    return {"mode": "mix", "packages": []}
def save_audio_config(mode: str, packages: List[str]) -> Tuple[bool, str]:
    if mode not in AUDIO_MODES: return False, f"Modo inválido: {mode}. Use um de {AUDIO_MODES}."
    try:
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        dat: Dict = {}
        if CONFIG_FILE.exists():
            try: dat = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            except Exception: dat = {}
        dat["audio"] = {"mode": mode, "packages": list(packages)}
        CONFIG_FILE.write_text(json.dumps(dat, indent=2, ensure_ascii=False), encoding="utf-8")
        return True, f"Config de áudio salva (mode={mode}, {len(packages)} pacote(s))."
    except Exception as e: return False, f"Falha ao gravar config: {e}"
def resolve_audio_mode() -> str: return load_audio_config().get("mode", "mix")
def build_appops_commands(
    packages: List[str],
    mode: str = "mix",
) -> List[List[str]]:
    tgt_val = "allow" if mode == "exclusive" else "ignore"
    return [
        ["shell", "appops", "set", pkg, APPOP_KEY, tgt_val]
        for pkg in packages
    ]
def _get_target_device() -> Optional[str]:
    devs = adb_manager.get_connected_devices()
    return devs[0] if devs else None
def apply_audio_policy(
    packages: List[str],
    mode: str,
    dry_run: bool = True,
) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    if mode not in AUDIO_MODES: return False, f"Modo inválido: {mode}.", logs
    if not packages: return False, "Nenhum pacote fornecido.", logs
    tgt_val = "allow" if mode == "exclusive" else "ignore"
    logs.append(f"Modo: {mode} -> TAKE_AUDIO_FOCUS={target_value}")
    logs.append(f"Pacotes: {', '.join(packages)}")
    if dry_run:
        for pkg in packages: logs.append(f"  [DRY] adb shell appops set {pkg} {APPOP_KEY} {target_value}")
        return True, f"Simulação OK ({len(packages)} pacote(s)). Use --apply para efetivar.", logs
    device = _get_target_device()
    if not device: return False, "Nenhum dispositivo conectado. Use 'sysutils android connect'.", logs
    logs.append(f"Dispositivo: {device}")
    failed: List[str] = []
    for pkg in packages:
        ok, out = adb_manager.set_appop(device, pkg, APPOP_KEY, tgt_val)
        if ok: logs.append(f"  ✔ {pkg}: {target_value}")
        else:
            failed.append(pkg)
            logs.append(f"  ✘ {pkg}: {out or 'falha desconhecida'}")
    if failed: return False, f"{len(failed)}/{len(packages)} pacote(s) falharam: {', '.join(failed)}", logs
    ok_cfg, msg_cfg = save_audio_config(mode, packages)
    logs.append(f"  {msg_cfg}")
    return True, f"Política aplicada em {len(packages)} pacote(s). Reinicie os apps para efeito.", logs
def restore_audio_policy(
    packages: List[str],
) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    if not packages: return False, "Nenhum pacote fornecido.", logs
    device = _get_target_device()
    if not device: return False, "Nenhum dispositivo conectado.", logs
    logs.append(f"Dispositivo: {device}")
    failed: List[str] = []
    for pkg in packages:
        ok, out = adb_manager.set_appop(device, pkg, APPOP_KEY, "allow")
        if ok: logs.append(f"  ✔ {pkg}: allow")
        else:
            failed.append(pkg)
            logs.append(f"  ✘ {pkg}: {out or 'falha desconhecida'}")
    if failed: return False, f"{len(failed)}/{len(packages)} falharam: {', '.join(failed)}", logs
    return True, f"Foco restaurado em {len(packages)} pacote(s).", logs
def list_active_focus_holders() -> List[Dict]:
    device = _get_target_device()
    if not device: return []
    ok, raw = adb_manager.dumpsys_audio(device)
    if not ok: return []
    holders: List[Dict] = []
    in_focus_sec = False
    cur: Dict = {}
    for ln in raw.splitlines():
        stripped = line.strip()
        if "Audio Focus stack entries" in ln or "Audio Focus Stack" in ln:
            in_focus_sec = True
            continue
        if in_focus_sec and not stripped:
            if cur:
                holders.append(cur)
                cur = {}
            continue
        if not in_focus_sec: continue
        m_pkg = re.search(r"pack[:\s]+([a-zA-Z0-9_.]+)", ln)
        m_gain = re.search(r"gain[:\s]+([A-Z_]+)", ln)
        m_ste = re.search(r"state[:\s]+([A-Z_]+)", ln)
        if m_pkg:
            if cur and current.get("package"):
                holders.append(cur)
                cur = {}
            cur["package"] = m_pkg.group(1)
        if m_gain: cur["gain"] = m_gain.group(1)
        if m_ste: cur["state"] = m_state.group(1)
    if cur: holders.append(cur)
    return holders
def format_probe_report(holders: List[Dict]) -> str:
    if not holders: return "  (nenhum foco de áudio ativo, ou dispositivo não conectado)"
    lines = []
    for i, h in enumerate(holders, 1):
        pkg = h.get("package", "?")
        gain = h.get("gain", "?")
        ste = h.get("state", "?")
        lines.append(f"  {i}. {pkg}")
        lines.append(f"       gain={gain}  state={state}")
    return "\n".join(lines)
```
### ⚡ [Poseidon] `android_sys/core/audio_state.py`
- **Complexity:** 20 | **Status:** stable
- **Functions:** _ensure_state_dir, _parse_appop_value, take_snapshot, load_snapshot, verify_state, rollback_to_snapshot, log_operation, read_history
```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import json
import time
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from android_sys.core import adb_manager, audio_policy
PROJECT_ROOT = Path(__file__).resolve().parents[2]
STATE_DIR = PROJECT_ROOT / "data" / "audio_state"
SNAPSHOT_FILE = STATE_DIR / "last_snapshot.json"
HISTORY_FILE = STATE_DIR / "history.jsonl"
APPOP_KEY = "TAKE_AUDIO_FOCUS"
def _ensure_state_dir() -> None: STATE_DIR.mkdir(parents=True, exist_ok=True)
def _parse_appop_value(raw: str) -> str:
    raw = (raw or "").strip()
    if ":" in raw:
        val = raw.split(":", 1)[1].strip()
        val = value.split(";")[0].strip()
        return value.lower()
    return raw.split(";")[0].strip().lower()
def take_snapshot(
    packages: List[str],
    label: str = "auto",
) -> Tuple[bool, str, Dict]:
    device = audio_policy._get_target_device()
    if not device: return False, "Nenhum dispositivo conectado.", {}
    if not packages: return False, "Nenhum pacote fornecido.", {}
    snapshot: Dict = {
        "timestamp": time.time(),
        "iso": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "label": label,
        "device": device,
        "packages": {},
    }
    for pkg in packages:
        ok, val = adb_manager.get_appop(device, pkg, APPOP_KEY)
        snapshot["packages"][pkg] = {
            "ok": ok,
            "value": _parse_appop_value(val) if ok else None,
            "raw": (val or "").strip() if ok else None,
        }
    _ensure_state_dir()
    SNAPSHOT_FILE.write_text(
        json.dumps(snapshot, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return True, f"Snapshot de {len(packages)} pacote(s) salvo.", snapshot
def load_snapshot() -> Optional[Dict]:
    if not SNAPSHOT_FILE.exists(): return None
    try: return json.loads(SNAPSHOT_FILE.read_text(encoding="utf-8"))
    except Exception: return None
def verify_state(
    expected: Optional[Dict] = None,
) -> Tuple[bool, str, List[Dict]]:
    if expected is None: expected = load_snapshot()
    if not expected: return False, "Nenhum snapshot para comparar.", []
    device = audio_policy._get_target_device()
    if not device: return False, "Nenhum dispositivo conectado.", []
    diffs: List[Dict] = []
    for pkg, exp in expected.get("packages", {}).items():
        exp_val = exp.get("value")
        ok, curr_raw = adb_manager.get_appop(device, pkg, APPOP_KEY)
        curr_val = _parse_appop_value(curr_raw) if ok else None
        diffs.append({
            "package": pkg,
            "expected": exp_val,
            "actual": curr_val,
            "match": (curr_val == exp_val),
        })
    all_match = all(d["match"] for d in diffs)
    if all_match: return True, f"Estado confere com snapshot de {expected.get('iso')}.", diffs
    n_div = sum(1 for d in diffs if not d["match"])
    return False, f"{n_div}/{len(diffs)} pacote(s) divergem do snapshot.", diffs
def rollback_to_snapshot(
    snapshot: Optional[Dict] = None,
) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    if snapshot is None: snapshot = load_snapshot()
    if not snapshot: return False, "Nenhum snapshot para reverter.", logs
    device = audio_policy._get_target_device()
    if not device: return False, "Nenhum dispositivo conectado.", logs
    logs.append(f"Dispositivo: {device}")
    logs.append(f"Snapshot de: {snapshot.get('iso', '?')} ({snapshot.get('label', '?')})")
    failed: List[str] = []
    for pkg, ste in snapshot.get("packages", {}).items():
        tgt = state.get("value")
        if tgt is None:
            logs.append(f"  ⚠ {pkg}: sem valor no snapshot, pulando")
            continue
        ok, out = adb_manager.set_appop(device, pkg, APPOP_KEY, tgt)
        if ok: logs.append(f"  ↻ {pkg}: → {target}")
        else:
            failed.append(pkg)
            logs.append(f"  ✘ {pkg}: {out or 'falha'}")
    if failed: return False, f"{len(failed)} falharam: {', '.join(failed)}", logs
    return True, f"Revertido para snapshot de {snapshot.get('iso', '?')}.", logs
def log_operation(
    op_type: str,
    packages: List[str],
    mode: str,
    result: str,
    notes: str = "",
) -> None:
    _ensure_state_dir()
    ent = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "epoch": time.time(),
        "op": op_type,
        "packages": list(packages),
        "mode": mode,
        "result": result,
        "notes": notes,
    }
    try:
        with HISTORY_FILE.open("a", encoding="utf-8") as f: f.write(json.dumps(ent, ensure_ascii=False) + "\n")
    except Exception: pass
def read_history(limit: int = 50) -> List[Dict]:
    if not HISTORY_FILE.exists(): return []
    entries: List[Dict] = []
    try:
        for ln in HISTORY_FILE.read_text(encoding="utf-8").splitlines():
            ln = line.strip()
            if not ln: continue
            try: entries.append(json.loads(ln))
            except Exception: continue
    except Exception: return []
    return entries[-limit:]
```
### ⚡ [Dionísio] `android_sys/core/installer.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** get_binary_paths, is_installed, ensure_binaries
```python
from __future__ import annotations
import os
import shutil
import urllib.request
import zipfile
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
BIN_DIR = PROJECT_ROOT / "bin" / "android"
SCRCPY_WIN64_URL = "https://github.com/Genymobile/scrcpy/releases/download/v2.4/scrcpy-win64-v2.4.zip"
def get_binary_paths() -> dict[str, Path]:
    return {
        "adb": BIN_DIR / "adb.exe",
        "scrcpy": BIN_DIR / "scrcpy.exe"
    }
def is_installed() -> bool:
    bins = get_binary_paths()
    return bins["adb"].exists() and bins["scrcpy"].exists()
def ensure_binaries() -> tuple[bool, str]:
    if is_installed(): return True, f"Ferramentas prontas em {BIN_DIR}"
    BIN_DIR.mkdir(parents=True, exist_ok=True)
    zip_dest = BIN_DIR / "scrcpy_bundle.zip"
    try:
        print("[*] Baixando pacote portátil Android (ADB + Scrcpy)...")
        headers = {"User-Agent": "Mozilla/5.0"}
        req = urllib.request.Request(SCRCPY_WIN64_URL, headers=headers)
        with urllib.request.urlopen(req) as resp, open(zip_dest, "wb") as out_f: shutil.copyfileobj(resp, out_f)
        print("[*] Extraindo ferramentas em bin/android/...")
        with zipfile.ZipFile(zip_dest, "r") as z:
            for member in z.namelist():
                filename = os.path.basename(member)
                if not filename: continue
                with z.open(member) as src, open(BIN_DIR / filename, "wb") as dst: shutil.copyfileobj(src, dst)
        zip_dest.unlink(missing_ok=True)
        if is_installed(): return True, "Ambiente Android portátil configurado com sucesso!"
        return False, "Arquivos extraídos, mas adb.exe ou scrcpy.exe não foram encontrados."
    except Exception as e:
        zip_dest.unlink(missing_ok=True)
        return False, f"Falha no download/extração: {e}"
```
### ⚡ [Anúbis] `android_sys/core/qr_pairing.py`
- **Complexity:** 13 | **Status:** stable
- **Functions:** generate_pairing_payload, create_qr_html, listen_and_pair_mdns
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations
```python
from __future__ import annotations
import os
import re
import time
import random
import secrets
import subprocess
from pathlib import Path
from typing import Optional, Tuple
from android_sys.core.installer import get_binary_paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
QR_HTML_PATH = PROJECT_ROOT / "data" / "android_qr.html"
def generate_pairing_payload() -> Tuple[str, str, str]:
    svc_nm = f"sysutils_{secrets.token_hex(3)}"
    pairing_code = f"{random.randint(100000, 999999)}"
    pyl = f"WIFI:T:ADB;S:{service_name};P:{pairing_code};;"
    return svc_nm, pairing_code, pyl
def create_qr_html(pyl: str, svc_nm: str, code: str) -> Path:
    QR_HTML_PATH.parent.mkdir(parents=True, exist_ok=True)
    qr_img_url = f"https://api.qrserver.com/v1/create-qr-code/?size=320x320&data={payload}&margin=10"
    html_cnt = f"""<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>SysUtils — Pareamento Android QR</title>
    <style>
        body {{
            background: #121214;
            color: #E1E1E6;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100vh;
            margin: 0;
        }}
        .card {{
            background: #202024;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.5);
            text-align: center;
            border: 1px solid #323238;
        }}
        h2 {{ color: #00B37E; margin-top: 0; }}
        .qr-box {{
            background: #FFFFFF;
            padding: 16px;
            border-radius: 8px;
            display: inline-block;
            margin: 20px 0;
        }}
        img {{ display: block; }}
        .info {{ color: #A8A8B3; font-size: 14px; margin-top: 10px; }}
        .badge {{ background: #29292E; padding: 6px 12px; border-radius: 4px; font-family: monospace; color: #E1E1E6; }}
    </style>
</head>
<body>
    <div class="card">
        <h2>⚡ PAREAMENTO ANDROID SEM FIO</h2>
        <p>No celular: <b>Opções do Desenvolvedor ➔ Depuração sem fio ➔ Parear com código QR</b></p>
        <div class="qr-box">
            <img src="{qr_img_url}" alt="QR Code" width="300" height="300" />
        </div>
        <div class="info">
            Serviço: <span class="badge">{service_name}</span> | Código: <span class="badge">{code}</span>
        </div>
        <p style="color: #7C7C8A; font-size: 12px; margin-top: 20px;">
            Aponte a câmera. A conexão será estabelecida automaticamente no terminal.
        </p>
    </div>
</body>
</html>"""
    QR_HTML_PATH.write_text(html_cnt, encoding="utf-8")
    return QR_HTML_PATH
def listen_and_pair_mdns(svc_nm: str, pairing_code: str, timeout: int = 60) -> Tuple[bool, str]:
    adb_bin = get_binary_paths()["adb"]
    env = os.environ.copy()
    env["ADB_MDNS_OPENSCREEN"] = "1"  
    subprocess.run([str(adb_bin), "start-server"], env=env, capture_output=True)
    str_time = time.time()
    discovered_pairing_tgt = None
    while time.time() - str_time < timeout:
        res = subprocess.run([str(adb_bin), "mdns", "services"], env=env, capture_output=True, text=True)
        for ln in res.stdout.splitlines():
            if "_adb-tls-pairing._tcp" in ln:
                match = re.search(r"(\d+\.\d+\.\d+\.\d+:\d+)", ln)
                if match:
                    discovered_pairing_tgt = match.group(1)
                    break
        if discovered_pairing_tgt: break
        time.sleep(1.2)
    if not discovered_pairing_tgt: return False, "Tempo esgotado. A câmera não escaneou o QR Code a tempo."
    pr_res = subprocess.run([str(adb_bin), "pair", discovered_pairing_tgt, pairing_code], env=env, capture_output=True, text=True)
    if "successfully paired" not in pair_res.stdout.lower() and pair_res.returncode != 0: return False, f"Falha no handshake de pareamento: {pair_res.stdout or pair_res.stderr}"
    ip_base = discovered_pairing_target.split(":")[0]
    connect_tgt = None
    connect_str = time.time()
    while time.time() - connect_str < 10:
        res = subprocess.run([str(adb_bin), "mdns", "services"], env=env, capture_output=True, text=True)
        for ln in res.stdout.splitlines():
            if "_adb-tls-connect._tcp" in ln and ip_base in ln:
                match = re.search(r"(\d+\.\d+\.\d+\.\d+:\d+)", ln)
                if match:
                    connect_tgt = match.group(1)
                    break
        if connect_tgt: break
        time.sleep(1.0)
    if connect_tgt:
        conn_res = subprocess.run([str(adb_bin), "connect", connect_tgt], env=env, capture_output=True, text=True)
        return True, f"Pareado e conectado com sucesso em {connect_target}!"
    else:
        subprocess.run([str(adb_bin), "connect", f"{ip_base}:5555"], env=env, capture_output=True)
        return True, f"Pareado com sucesso em {discovered_pairing_target}! Conecte informando a porta principal."
```
### ⚡ [Dionísio] `android_sys/core/scrcpy_runner.py`
- **Complexity:** 2 | **Status:** stable
- **Functions:** start_scrcpy
```python
from __future__ import annotations
import subprocess
import os
from android_sys.core.installer import get_binary_paths
def start_scrcpy(
    device_ip: str,
    mode: str = "mirror",
    max_fps: int = 60,
    max_size: int = 1024,
    forward_audio: bool = False  
) -> subprocess.Popen:
    scrcpy_bin = get_binary_paths()["scrcpy"]
    adb_bin = get_binary_paths()["adb"]
    env = os.environ.copy()
    env["ADB"] = str(adb_bin)
    cmd = [str(scrcpy_bin), "--tcpip=" + device_ip]
    if mode == "otg": cmd.extend(["--otg", "--no-video", "--no-audio"])
    else:
        cmd.extend([
            f"--max-fps={max_fps}",
            f"--max-size={max_size}",
            "--stay-awake",
        ])
        if not forward_audio: cmd.append("--no-audio")
    return subprocess.Popen(cmd, env=env)
```
### ⚡ [Dionísio] `android_sys/core/sdk_installer.py`
- **Complexity:** 34 | **Status:** stable
- **Functions:** find_java_tool, inject_java_env, get_required_tools, audit_sdk_tools, is_sdk_ready, install_minimal_sdk, _download_with_progress, _format_size, ensure_shizuku_libs
```python
# -*- coding: utf-8 -*-
from __future__ import annotations
import os
import sys
import shutil
import urllib.request
import urllib.error
import zipfile
from pathlib import Path
from typing import Dict, Tuple, List, Optional
PROJECT_ROOT = Path(__file__).resolve().parents[2]
BIN_ANDROID_DIR = PROJECT_ROOT / "bin" / "android"
BUILD_TOOLS_DIR = BIN_ANDROID_DIR / "build-tools"
BUILD_TOOLS_URL_A = "https://dl.google.com/android/repository/build-tools_r34-windows.zip"
BUILD_TOOLS_URL_B = "https://dl.google.com/android/repository/build-tools_r33-windows.zip"
PLATFORM_JAR_URL_A = "https://dl.google.com/android/repository/platform-33_r02.zip"
PLATFORM_JAR_URL_B = "https://dl.google.com/android/repository/platform-34-ext7_r03.zip"
SHIZUKU_API_URL = "https://repo1.maven.org/maven2/dev/rikka/shizuku/api/13.1.5/api-13.1.5.jar"
SHIZUKU_PROVIDER_URL = "https://repo1.maven.org/maven2/dev/rikka/shizuku/provider/13.1.5/provider-13.1.5-javadoc.jar"
SHIZUKU_API_AAR      = "https://repo1.maven.org/maven2/dev/rikka/shizuku/api/13.1.5/api-13.1.5.aar"
SHIZUKU_PROVIDER_AAR = "https://repo1.maven.org/maven2/dev/rikka/shizuku/provider/13.1.5/provider-13.1.5.aar"
SHIZUKU_AIDL_AAR     = "https://repo1.maven.org/maven2/dev/rikka/shizuku/aidl/13.1.5/aidl-13.1.5.aar"
SHIZUKU_SHARED_AAR   = "https://repo1.maven.org/maven2/dev/rikka/shizuku/shared/13.1.5/shared-13.1.5.aar"
ANNOTATION_JAR = "https://dl.google.com/dl/android/maven2/androidx/annotation/annotation/1.7.0/annotation-1.7.0.jar"
def find_java_tool(tool_name: str = "java") -> Optional[str]:
    found = shutil.which(tool_name)
    if found: return found
    ext = ".exe" if os.name == "nt" else ""
    cmn_roots = [
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Microsoft",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Eclipse Adoptium",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Java",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Eclipse Adoptium",
    ]
    for rt in cmn_roots:
        if root.exists():
            for p in root.glob(f"**/bin/{tool_name}{ext}"):
                if p.exists(): return str(p)
    return None
def inject_java_env() -> bool:
    java_exe = find_java_tool("java")
    if not java_exe: return False
    bin_dir = str(Path(java_exe).parent)
    if bin_dir not in os.environ.get("PATH", ""): os.environ["PATH"] = f"{bin_dir};" + os.environ.get("PATH", "")
    os.environ["JAVA_HOME"] = str(Path(java_exe).parent.parent)
    return True
def get_required_tools() -> Dict[str, Path]:
    return {
        "aapt2": BUILD_TOOLS_DIR / "aapt2.exe",
        "zipalign": BUILD_TOOLS_DIR / "zipalign.exe",
        "d8": BUILD_TOOLS_DIR / "d8.bat",
        "apksigner": BUILD_TOOLS_DIR / "apksigner.bat",
        "android_jar": BUILD_TOOLS_DIR / "android.jar",
    }
def audit_sdk_tools() -> Dict[str, Dict]:
    inject_java_env()
    tools = get_required_tools()
    audit_results = {}
    java_bin = find_java_tool("java")
    for nm, path in tools.items():
        exists = path.exists()
        sz_bytes = path.stat().st_size if exists else 0
        audit_results[nm] = {
            "path": str(path),
            "exists": exists,
            "size_bytes": sz_bytes,
            "size_formatted": _format_size(sz_bytes),
            "status": "✔ OK" if (exists and sz_bytes > 1024) else "✘ AUSENTE"
        }
    audit_results["java_runtime"] = {
        "path": java_bin or "Não localizado no PATH",
        "exists": java_bin is not None,
        "size_bytes": 0,
        "size_formatted": "Host OS",
        "status": "✔ OK" if java_bin else "⚠ ADVISORY"
    }
    return audit_results
def is_sdk_ready() -> bool:
    tools_audit = audit_sdk_tools()
    vital_keys = ["aapt2", "zipalign", "android_jar"]
    return all(tools_audit[k]["exists"] for k in vital_keys)
def install_minimal_sdk(apply_changes: bool = False) -> Tuple[bool, str, List[str]]:
    logs: List[str] = []
    tools = get_required_tools()
    missing = [nm for nm, p in tools.items() if not p.exists() or p.stat().st_size < 1024]
    if not missing: return True, "Todos os binários do SDK Headless já estão presentes e íntegros.", logs
    logs.append(f"Componentes ausentes identificados: {', '.join(missing)}")
    logs.append(f"Diretório de destino: {BUILD_TOOLS_DIR}")
    if not apply_changes: return True, "DRY-RUN CONCLUÍDO. Use '--apply' para baixar.", logs
    BUILD_TOOLS_DIR.mkdir(parents=True, exist_ok=True)
    temp_bld_tools_zip = BUILD_TOOLS_DIR / "build_tools_temp.zip"
    temp_platform_zip    = BUILD_TOOLS_DIR / "platform_temp.zip"
    headers = {"User-Agent": "Mozilla/5.0"}
    need_tools = any(k in missing for k in ["aapt2", "zipalign", "d8", "apksigner"])
    if need_tools:
        logs.append("[*] Baixando Google Build-Tools Headless...")
        ok_a, err_a = _download_with_progress(BUILD_TOOLS_URL_A, temp_bld_tools_zip, headers)
        if not ok_a:
            ok_a, err_a = _download_with_progress(BUILD_TOOLS_URL_B, temp_bld_tools_zip, headers)
            if not ok_a: return False, f"Falha no download: {err_a}", logs
        with zipfile.ZipFile(temp_bld_tools_zip, "r") as z:
            for member in z.namelist():
                base_nm = os.path.basename(member)
                if not base_nm: continue
                if base_nm in ("aapt2.exe", "zipalign.exe", "d8.bat", "apksigner.bat"):
                    with z.open(member) as src, open(BUILD_TOOLS_DIR / base_nm, "wb") as dst: shutil.copyfileobj(src, dst)
                if base_nm in ("d8.jar", "apksigner.jar"):
                    lib_dir = BUILD_TOOLS_DIR / "lib"
                    lib_dir.mkdir(parents=True, exist_ok=True)
                    with z.open(member) as src, open(lib_dir / base_nm, "wb") as dst: shutil.copyfileobj(src, dst)
        temp_build_tools_zip.unlink(missing_ok=True)
    if "android_jar" in missing:
        logs.append("[*] Baixando Platform Stubs (android.jar)...")
        ok_p, err_p = _download_with_progress(PLATFORM_JAR_URL_A, temp_platform_zip, headers)
        if not ok_p: ok_p, err_p = _download_with_progress(PLATFORM_JAR_URL_B, temp_platform_zip, headers)
        if ok_p:
            with zipfile.ZipFile(temp_platform_zip, "r") as z:
                for member in z.namelist():
                    if member.endswith("android.jar"):
                        with z.open(member) as src, open(BUILD_TOOLS_DIR / "android.jar", "wb") as dst: shutil.copyfileobj(src, dst)
                        break
            temp_platform_zip.unlink(missing_ok=True)
    return True, "SDK Mínimo Headless validado com sucesso!", logs
def _download_with_progress(url: str, dest_pth: Path, headers: dict) -> Tuple[bool, str]:
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=90) as resp:
            tot_sz = resp.getheader('Content-Length')
            tot_bytes = int(tot_sz) if tot_sz and total_size.isdigit() else 0
            downloaded = 0
            chk_sz = 1024 * 512
            with open(dest_pth, "wb") as out_f:
                while True:
                    chk = resp.read(chk_sz)
                    if not chk: break
                    out_f.write(chk)
                    downloaded += len(chk)
                    if tot_bytes > 0 and sys.stdout.isatty():
                        pct = (downloaded / tot_bytes) * 100
                        mb_d = downloaded / (1024 * 1024)
                        mb_t = tot_bytes / (1024 * 1024)
                        sys.stdout.write(f"\r    Progresso: {mb_d:.1f} MB / {mb_t:.1f} MB ({pct:.1f}%)")
                        sys.stdout.flush()
            if sys.stdout.isatty(): sys.stdout.write("\n")
        return dest_path.exists() and dest_path.stat().st_size > 1024, "Concluído"
    except Exception as e:
        dest_path.unlink(missing_ok=True)
        return False, str(e)
def _format_size(size: int) -> str:
    if size <= 0: return "0 B"
    for unit in ["B", "KB", "MB", "GB"]:
        if size < 1024: return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} TB"
def ensure_shizuku_libs() -> Tuple[bool, str]:
    import zipfile
    libs_dir = PROJECT_ROOT / "android_sys" / "templates" / "benzaiten_shell" / "libs"
    libs_dir.mkdir(parents=True, exist_ok=True)
    remote_files = {
        "shizuku-api.jar": SHIZUKU_API_AAR,          
        "shizuku-provider.jar": SHIZUKU_PROVIDER_AAR,  
        "shizuku-aidl.jar": SHIZUKU_AIDL_AAR,        
        "shizuku-shared.jar": SHIZUKU_SHARED_AAR,    
        "androidx-annotation.jar": ANNOTATION_JAR,   
    }
    headers = {"User-Agent": "Mozilla/5.0"}
    for dest_name, url in remote_files.items():
        dest_pth = libs_dir / dest_name
        if dest_path.exists(): continue
        if url.endswith(".jar"):
            ok, msg = _download_with_progress(url, dest_pth, headers)
            if not ok:
                dest_path.unlink(missing_ok=True)
                return False, f"Falha ao baixar {dest_name}: {msg}"
            continue
        tmp_aar = libs_dir / (dest_name + ".aar.tmp")
        ok, msg = _download_with_progress(url, tmp_aar, headers)
        if not ok:
            tmp_aar.unlink(missing_ok=True)
            return False, f"Falha ao baixar {dest_name}: {msg}"
        try:
            with zipfile.ZipFile(tmp_aar, "r") as z:
                with z.open("classes.jar") as src, open(dest_pth, "wb") as dst: dst.write(src.read())
            tmp_aar.unlink(missing_ok=True)
        except KeyError:
            tmp_aar.unlink(missing_ok=True)
            return False, f"O .aar de {dest_name} não contém classes.jar"
    return True, "JARs do Shizuku e AndroidX extraídos com sucesso."
```
### ⚡ [Dionísio] `android_sys/templates/benzaiten_shell/assets/dx_bridge.js`
- **Complexity:** 12 | **Status:** unknown
```javascript
window.__dx_callbacks__ = {};
window.__dx_audio_listeners__ = [];
window.__dx_send__ = function(action, payload) {
    return new Promise((resolve, reject) => {
        const id = 'msg_' + Math.random().toString(36).substring(2, 9);
        window.__dx_callbacks__[id] = { resolve, reject };
        const request = JSON.stringify({ id, action, payload: payload || {} });
        if (window.__dx_native__ && typeof window.__dx_native__.send === 'function') {
            window.__dx_native__.send(request);
        } else {
            resolve({ status: 'mock' });
        }
    });
};
window.__dx_receive__ = function(rawResponse) {
    try {
        const res = typeof rawResponse === 'string' ? JSON.parse(rawResponse) : rawResponse;
        const cb = window.__dx_callbacks__[res.id];
        if (cb) {
            if (res.status === 'success') cb.resolve(res.payload);
            else cb.reject(new Error(res.payload?.message || 'Erro'));
            delete window.__dx_callbacks__[res.id];
        }
        if (res.action === 'audio.state' && res.payload) {
            window.__dx_audio_listeners__.forEach(cb => cb(res.payload));
        }
    } catch (e) {}
};
window.__dx_on_shizuku__ = function(status) {
    const el = document.getElementById('shizuku-status');
    if (!el) return;
    el.textContent = status.toUpperCase();
    el.style.color = status === 'granted' ? '#26BC5F' : '#B32E2E';
};
window.__dx_audio__ = {
    start: (i) => window.__dx_send__('audio.start_monitor', { interval: i || 2000 }),
    stop: () => window.__dx_send__('audio.stop_monitor', {}),
    checkShizuku: () => window.__dx_send__('shizuku.check', {}),
    on: (cb) => window.__dx_audio_listeners__.push(cb)
};
window.__dx_shizuku_diag__ = () => window.__dx_send__('shizuku.diag', {});
```
### ⚡ [Anúbis] `android_sys/templates/benzaiten_shell/assets/index.html`
- **Complexity:** 0 | **Status:** corrupt
```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>SysUtils Mobile</title>
    <style>
        :root { --bg: #0F0D0F; --panel: #19171A; --border: #4C4552; --accent: #26BC5F; --text: #D2DCE6; --danger: #B32E2E; }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { background: var(--bg); color: var(--text); font-family: -apple-system, sans-serif; padding: 12px; display: flex; flex-direction: column; height: 100vh; }
        header { display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--border); padding-bottom: 10px; margin-bottom: 12px; }
        .logo-box { display: flex; align-items: center; gap: 8px; }
        .logo-box img { height: 28px; width: auto; }
        h1 { font-size: 16px; color: var(--accent); }
        .card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 12px; margin-bottom: 12px; }
        .btn { background: var(--accent); color: #0F0D0F; border: none; padding: 8px; border-radius: 6px; font-weight: bold; font-size: 12px; width: 100%; cursor: pointer; margin-top: 8px; }
        .btn.stop { background: var(--danger); color: #FFF; }
        .stat-row { display: flex; justify-content: space-between; font-family: monospace; font-size: 11px; padding: 2px 0; }
        .stat-row .label { color: #888; }
        .stat-row .value { color: var(--accent); font-weight: bold; }
        #audio-events { background: #000; border: 1px solid var(--border); border-radius: 6px; padding: 6px; font-family: monospace; font-size: 10px; max-height: 100px; overflow-y: auto; color: #38BC5F; margin-top: 8px; }
        .focus-item { font-size: 11px; padding: 2px 0; border-bottom: 1px solid #222; }
        .focus-item .pkg { color: var(--text); }
        .focus-item .gain { color: var(--accent); font-weight: bold; margin-left: 6px; }
    </style>
    <script src="dx_bridge.js"></script>
</head>
<body>
    <header>
        <div class="logo-box">
            <img src="logo.png" alt="Logo" onerror="this.style.display='none'">
            <h1>SysUtils Mobile</h1>
        </div>
        <span class="badge" style="background: #197B3F; padding: 2px 6px; border-radius: 4px; font-size: 9px;">TIER 2</span>
    </header>
    <div class="card">
        <h3 style="font-size: 13px; margin-bottom: 6px;">🎵 Audio Monitor</h3>
        <div class="stat-row"><span class="label">Shizuku</span><span class="value" id="shizuku-status" style="color: #888;">...</span></div>
        <div class="stat-row"><span class="label">Music Active</span><span class="value" id="am-music">?</span></div>
        <div class="stat-row"><span class="label">Music Volume</span><span class="value" id="am-vol">?</span></div>
        <button class="btn" id="btn-monitor" data-monitoring="0">▶ Start Monitor</button>
        <div id="audio-events">[aguardando]</div>
        <button class="btn" style="background: #4C4552; color: #FFF; margin-top: 4px;" onclick="runDiag()">🩺 Diagnóstico Shizuku</button>
        <pre id="diag-output" style="display:none; background: #111; padding: 8px; font-size: 10px; color: #38BC5F; margin-top: 8px; border-radius: 6px; overflow-x: auto;"></pre>
    </div>
    <div class="card" style="flex: 1; overflow: hidden; display: flex; flex-direction: column;">
        <h3 style="font-size: 13px; margin-bottom: 6px;">🔊 Focus Stack (Shizuku)</h3>
        <div id="focus-stack" style="flex: 1; overflow-y: auto; background: #000; padding: 8px; border-radius: 6px; border: 1px solid var(--border);">
            <div style="color: #888; font-size: 11px;">[Aguardando monitor...]</div>
        </div>
    </div>
    <script>
        function logEvent(html) {
            const log = document.getElementById('audio-events');
            if (log.textContent.startsWith('[aguardando')) log.textContent = '';
            const line = document.createElement('div');
            line.innerHTML = html;
            log.appendChild(line);
            log.scrollTop = log.scrollHeight;
        }
        async function runDiag() {
            const pre = document.getElementById('diag-output');
            pre.style.display = 'block';
            pre.textContent = "Consultando...";
            try {
                const res = await window.__dx_shizuku_diag__();
                pre.textContent = JSON.stringify(res, null, 2);
            } catch (e) {
                pre.textContent = "ERRO: " + e.message;
            }
        }
        document.getElementById('btn-monitor').onclick = async function() {
            const btn = this;
            const isOn = btn.dataset.monitoring === '1';
            if (isOn) {
                await window.__dx_audio__.stop();
                btn.dataset.monitoring = '0';
                btn.textContent = '▶ Start Monitor';
                btn.classList.remove('stop');
                logEvent('<span style="color:#888">[STOP]</span>');
            } else {
                await window.__dx_audio__.start(2000);
                btn.dataset.monitoring = '1';
                btn.textContent = '■ Stop Monitor';
                btn.classList.add('stop');
                logEvent('<span style="color:#26BC5F">[START] monitor 2s</span>');
                window.__dx_audio__.checkShizuku();
            }
        };
        window.__dx_audio__.on(function(p) {
            document.getElementById('am-music').textContent = p.isMusicActive ? 'YES' : 'no';
            document.getElementById('am-vol').textContent = (p.volumes?.music?.current ?? '?') + '/' + (p.volumes?.music?.max ?? '?');
            const fsDiv = document.getElementById('focus-stack');
            if (p.focusStack && p.focusStack.length > 0) {
                fsDiv.innerHTML = p.focusStack.map(f => `
                    <div class="focus-item">
                        <span class="pkg">${f.package}</span>
                        <span class="gain">${f.gain || '?'}</span>
                    </div>
                `).join('');
            } else {
                fsDiv.innerHTML = '<div style="color: #888; font-size: 11px;">[Vazio - Nenhum app com foco]</div>';
            }
            logEvent(new Date(p.timestamp).toLocaleTimeString('pt-BR') + ' | m=' + p.isMusicActive + ' fs=' + (p.focusStack?.length || 0));
        });
        // Check Shizuku on load
        window.addEventListener('load', () => window.__dx_audio__.checkShizuku());
    </script>
</body>
</html>
```
`````

### ⚡ [Zeus] `cli/main.py`
- **Complexity:** 32 | **Status:** stable
- **Functions:** sync_vital_bricks, cli, _patch_main_for_ported_commands, main, __init__, _load_ported_commands, _validate_syntax, list_commands, get_command, syntax_error_placeholder

```python
import os, sys; _b = os.path.join(os.getcwd(), ".doxoade", "vulcan", "bootstrap.py")
if os.path.exists(_b):
    import importlib.util as _u; _s = _u.spec_from_file_location("_vb", _b)
    _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); _m.ignite(__file__, globals())
import sys
import os
import json
import hashlib
from pathlib import Path
prj_rt = str(Path(__file__).resolve().parents[1])
if prj_rt not in sys.path: sys.path.insert(0, prj_rt)
import click
import traceback
import tempfile
import subprocess
from importlib import import_module
def sync_vital_bricks():
    try:
        from doxoade.core_database import get_db_connection
        import shutil
    except ImportError: return
    VITALS = {
        'vulcan_dict':   'diskdiag/core/vulcan_dict.py',
        'vulcan_bitmap': 'diskdiag/core/vulcan_bitmap.py'
    }
    try:
        conn = get_db_connection()
        for nm, local_path in VITALS.items():
            row = conn.execute("SELECT filename FROM moduloid_acervo WHERE name=?", (nm,)).fetchone()
            if not row: continue
            from doxoade.commands.moduloid_systems.moduloid_acervo import BRICKS_DIR
            src_brick = BRICKS_DIR / row[0]
            if not os.path.exists(local_path) or \
               hashlib.md5(src_brick.read_bytes()).hexdigest() != hashlib.md5(open(local_path, 'rb').read()).hexdigest():
                os.makedirs(os.path.dirname(local_path), exist_ok=True)
                shutil.copy2(src_brick, local_path)
        conn.close()
    except Exception: pass  
class SysUtilsLazyGroup(click.Group):
    PORT_MANIFEST = Path(".doxoade") / "port_commands.json"
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._lazy_map = {
            'disk':  'diskdiag.cli.commands:cli',
            'ram':   'ramdiag.cli.commands:cli',
            'backup':'doxbackup.cli.commands:cli',
            'bloat': 'bloatbreaker.cli.commands:cli',
            'win':   'sysdiag.cli.commands:cli',
            'net':   'netdiag.cli.commands:cli',
            'verify':'doxbackup.core.verify:cli',
            'sync':  'syncdiag.cli.commands:cli',
            'share': 'syncdiag.cli.commands:share_group',  
            'leap':  'leap_sys.cli.cmd_leap:cli',
            'energy': 'energy_sys.cli.cmd_energy:cli',
            'android': 'android_sys.cli.cmd_android:cli',
            'audio': 'android_sys.cli.cmd_android:audio_group',
            'view':   'view_sys.cmd_view:cli',
            'doxnet':    'doxcom_sys.cli.cmd_doxcom:cli',
        }
        self._ported_map = self._load_ported_commands()
    def _load_ported_commands(self):
        try:
            if not self.PORT_MANIFEST.exists(): return {}
            dat = json.loads(self.PORT_MANIFEST.read_text(encoding="utf-8"))
            raw_commands = dat.get("commands", {})
            priority = dat.get("priority", "local_first")
            resolved = {}
            if isinstance(raw_commands, list):
                for cmd_nm in raw_commands: resolved[cmd_nm] = {"doxoade_name": cmd_nm}
            elif isinstance(raw_commands, dict):
                for cmd_nm, meta in raw_commands.items():
                    if not isinstance(meta, dict): meta = {}
                    resolved[cmd_nm] = {"doxoade_name": cmd_nm, **meta}
            if priority == "local_first":
                final = {}
                for cmd_nm, meta in resolved.items():
                    alias = meta.get("alias", cmd_nm)
                    if alias in self._lazy_map:
                        alias = f"dox{cmd_nm}"
                        meta["alias"] = alias
                        meta["reason"] = f"Conflito com comando local '{cmd_nm}'"
                    final[alias] = meta
                return final
            return resolved
        except Exception: return {}
    def _validate_syntax(self, mod_pth: str) -> bool:
        import py_compile
        import tempfile
        if ':' in mod_pth: mod_pth = mod_pth.split(':')[0]
        fl_pth = mod_pth.replace('.', '/') + '.py'
        if not os.path.exists(fl_pth): return True  
        try:
            py_compile.compile(fl_pth, doraise=True)
            return True
        except py_compile.PyCompileError as e:
            err_msg = str(e)
            ln_num = "desconhecida"
            import re
            match = re.search(r'line (\d+)', err_msg)
            if match: ln_num = match.group(1)
            print(f"\n\x1b[41;1m 🔥 ERRO DE SINTAXE DETECTADO \x1b[0m")
            print(f"\x1b[1;31m  ■ Arquivo: \x1b[0m{fl_pth}")
            print(f"\x1b[1;31m  ■ Linha:   \x1b[0m{ln_num}")
            print(f"\x1b[1;31m  ■ Erro:    \x1b[0m{err_msg.split('(')[0].strip()}")
            print(f"\n\x1b[33m  💡 Dica: Use 'doxoade check -fp {fl_pth}' para diagnóstico completo.\x1b[0m")
            print(f"\x1b[33m  💡 Ou abra no Notepad++: notepad++ -n{ln_num} {fl_pth}\x1b[0m\n")
            return False
    def list_commands(self, ctx):
        all_names = set(self._lazy_map.keys()) | set(self._ported_map.keys())
        return sorted(all_names)
    def get_command(self, ctx, nm):
        if nm in self._lazy_map:
            mod_pth = self._lazy_map[nm]
            if not self._validate_syntax(mod_pth):
                @click.command(nm=nm)
                def syntax_error_placeholder():
                    click.secho(f"[ERRO] Comando '{nm}' não pode ser carregado devido a erro de sintaxe.", fg="red", bold=True)
                    click.secho("Veja o diagnóstico acima para detalhes.", fg="yellow")
                return syntax_error_placeholder
            mod_pth, attr_name = self._lazy_map[nm].split(':')
            try:
                mod = import_module(mod_pth)
                return getattr(mod, attr_name)
            except Exception as e:
                err_msg = traceback.format_exc()
                click.secho(f"\n[FATAL] Erro ao carregar comando '{nm}': {e}\nerr: \n {err_msg}", fg='red')
                return None
        if nm in self._ported_map:
            meta = self._ported_map[nm]
            doxoade_cmd_nm = meta.get("doxoade_name", nm)
            try:
                from utils.doxoade_bridge import load_command
                return load_command(doxoade_cmd_nm)
            except Exception as e:
                err_msg = traceback.format_exc()
                click.secho(
                    f"\n[FATAL] Erro ao carregar comando Doxoade '{doxoade_cmd_nm}' "
                    f"(alias: '{nm}'): {e}\n err: \n {err_msg}", fg='red'
                )
                return None
        return None
@click.group(cls=SysUtilsLazyGroup)
def cli(): pass
MAIN_PORT_IMPORT_OLD = """import sys
import os
import hashlib"""
MAIN_PORT_IMPORT_NEW = """import sys
import os
import json
import hashlib"""
MAIN_PORT_INIT_OLD = """        self._lazy_map = {
            'disk':   'diskdiag.cli.commands:cli',
            'ram':    'ramdiag.cli.commands:cli',
            'backup': 'doxbackup.cli.commands:cli',
            'bloat':  'bloatbreaker.cli.commands:cli',
            'win':    'sysdiag.cli.commands:cli',
            'net':    'netdiag.cli.commands:cli',
        }"""
MAIN_PORT_INIT_NEW = """        self._lazy_map = {
            'disk':   'diskdiag.cli.commands:cli',
            'ram':    'ramdiag.cli.commands:cli',
            'backup': 'doxbackup.cli.commands:cli',
            'bloat':  'bloatbreaker.cli.commands:cli',
            'win':    'sysdiag.cli.commands:cli',
            'net':    'netdiag.cli.commands:cli',
        }
        self._ported_commands = self._load_ported_commands()"""
MAIN_PORT_LIST_OLD = """    def list_commands(self, ctx):
        return sorted(self._lazy_map.keys())"""
MAIN_PORT_LIST_NEW = """    PORT_MANIFEST = Path(".doxoade") / "port_commands.json"
    def _load_ported_commands(self):
        try:
            if self.PORT_MANIFEST.exists():
                data = json.loads(self.PORT_MANIFEST.read_text(encoding="utf-8"))
                return set(data.get("commands", []))
        except Exception: pass
        return set()
    def list_commands(self, ctx):
        return sorted(set(self._lazy_map.keys()) | self._ported_commands)"""
MAIN_PORT_GET_OLD = """    def get_command(self, ctx, name):
        if name not in self._lazy_map: return None
        module_path, attr_name = self._lazy_map[name].split(':')
        try:
            mod = import_module(module_path)
            return getattr(mod, attr_name)
        except Exception as e:
            click.secho(f"\\n[FATAL] Erro ao carregar comando '{name}': {e}", fg='red')
            return None"""
MAIN_PORT_GET_NEW = """    def get_command(self, ctx, name):
        if name in self._ported_commands:
            try:
                from utils.doxoade_bridge import load_command
                return load_command(name)
            except Exception as e:
                click.secho(f"\\n[FATAL] Erro ao carregar comando portado '{name}': {e}", fg='red')
                return None
        if name not in self._lazy_map: return None
        module_path, attr_name = self._lazy_map[name].split(':')
        try:
            mod = import_module(module_path)
            return getattr(mod, attr_name)
        except Exception as e:
            click.secho(f"\\n[FATAL] Erro ao carregar comando '{name}': {e}", fg='red')
            return None"""
def _patch_main_for_ported_commands(rt: Path, apply_changes: bool = False):
    main_pth = rt / "cli" / "main.py"
    if not main_pth.exists():
        click.secho("[AVISO] cli/main.py não encontrado.", fg="yellow")
        return False
    original = main_pth.read_text(encoding="utf-8")
    if "_load_ported_commands" in original:
        click.secho("[OK] cli/main.py já suporta comandos portados.", fg="green")
        return True
    replacements = [
        (MAIN_PORT_IMPORT_OLD, MAIN_PORT_IMPORT_NEW),
        (MAIN_PORT_INIT_OLD, MAIN_PORT_INIT_NEW),
        (MAIN_PORT_LIST_OLD, MAIN_PORT_LIST_NEW),
        (MAIN_PORT_GET_OLD, MAIN_PORT_GET_NEW),
    ]
    cnt = original
    failed = []
    for old, new in replacements:
        if old not in cnt:
            failed.append(old.splitlines()[0])
            continue
        cnt = cnt.replace(old, new, 1)
    if failed:
        click.secho("[FALHA] cli/main.py não bate com o padrão esperado.", fg="red")
        click.echo("Padrões não encontrados:")
        for f in failed: click.echo(f"  - {f}")
        click.echo("Aplicação automática abortada. Use o snippet manual.")
        return False
    if not apply_changes:
        click.secho("[DRY] cli/main.py seria patcheado.", fg="yellow")
        return True
    backup_pth = main_pth.with_name("main.py.dox_port.bak")
    backup_pth.write_text(original, encoding="utf-8")
    main_pth.write_text(cnt, encoding="utf-8")
    click.secho("  [APPLIED] cli/main.py", fg="green")
    click.echo(f"Backup: {backup_pth}")
    return True
def main():
    sync_vital_bricks()
    try:
        prj_rt = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if prj_rt not in sys.path: sys.path.insert(0, prj_rt)
        if "--no-sync" not in sys.argv:
            try:
                from doxoade.commands.macrothon_systems.macrothon_sync import run_sync_logic
                run_sync_logic(os.getcwd())
            except: pass 
        cli(obj={})
    except Exception as e:
        err_msg = traceback.format_exc()
        cur_dir = os.path.dirname(os.path.abspath(__file__))
        rescue_script = os.path.join(cur_dir, 'rescue.py')
        fd, pth = tempfile.mkstemp()
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as tmp: tmp.write(err_msg)
            subprocess.run([sys.executable, rescue_script, pth], check=False)
        finally:
            try: os.remove(pth)
            except Exception as e:
                import sys as _dox_sys, os as _dox_os
                exc_obj, exc_tb = _dox_sys.exc_info() 
                f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                ln_n = exc_tb.tb_lineno
                print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_nm} | L: {ln_n} | Func: main\033[0m")
                print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
        sys.exit(1)
if __name__ == "__main__":
    print("="*70)
    print("[TESTE] Iniciando Auto-Teste do Orquestrador (Zeus)...")
    print("="*70)
    print("\n[TESTE 1] Inicialização do SysUtilsLazyGroup...")
    try:
        group = SysUtilsLazyGroup()
        assert hasattr(group, '_lazy_map'), "[ER] Falha: _lazy_map não inicializado."
        assert 'disk' in group._lazy_map, "[ER] Falha: comando 'disk' ausente no mapa."
        print("[OK] Teste 1 passou: LazyGroup inicializado corretamente.")
    except Exception as e: print(f"[FALHA] Teste 1 falhou: {e}")
    print("\n[TESTE 2] Validação de Sintaxe (_validate_syntax)...")
    try:
        res_inexistente = group._validate_syntax("modulo.inexistente:cli")
        assert res_inexistente is True, "[ER] Caminho inexistente deveria retornar True."
        test_mod_name = "test_syntax_check"
        test_file_path = test_mod_name.replace('.', '/') + '.py'
        with open(test_file_path, 'w') as f:
            f.write("def broken(\n") 
        res_quebrado = group._validate_syntax(f"{test_mod_name}:cli")
        assert res_quebrado is False, "[ER] Arquivo com erro de sintaxe deveria retornar False."
        os.remove(test_file_path)
        print("[OK] Teste 2 passou: Validação de sintaxe respondendo corretamente.")
    except Exception as e: print(f"[FALHA] Teste 2 falhou: {e}")
    print("\n[TESTE 3] Carregamento de Comandos Portados (Sem manifesto)...")
    try:
        if group.PORT_MANIFEST.exists(): group.PORT_MANIFEST.unlink()
        ported = group._load_ported_commands()
        assert isinstance(ported, dict), "[ER] _load_ported_commands deveria retornar um dict."
        print(f"[OK] Teste 3 passou: Retornou dict vazio/parseado ({len(ported)} comandos).")
    except Exception as e: print(f"[FALHA] Teste 3 falhou: {e}")
    print("\n[TESTE 4] Listagem de Comandos (list_commands)...")
    try:
        import click
        ctx = click.Context(group)
        cmds = group.list_commands(ctx)
        assert isinstance(cmds, list), "[ER] list_commands deveria retornar uma lista."
        assert 'disk' in cmds, "[ER] Comando 'disk' deveria estar na lista."
        print(f"[OK] Teste 4 passou: {len(cmds)} comandos disponíveis.")
    except Exception as e: print(f"[FALHA] Teste 4 falhou: {e}")
    print("\n" + "="*70)
    print("[TESTE] Auto-Teste do Zeus concluído.")
    print("="*70)
if __name__ == '__main__': main()
```

### ⚡ [Anúbis] `syncdiag/blitz_sync_mobile.md`
- **Complexity:** 0 | **Status:** truncated

````markdown
### 1. Diagnóstico do Contexto Android (W5+2H / ProDeNov 1)
* **O quê (What):** Acesso bidirecional a uma pasta comum entre Windows (`Amaranth`/`Bluebaby`) e smartphone Android.
* **Por quê (Why):** Conectar cabo USB toda hora ou enviar arquivos por mensageiros (WhatsApp/Telegram/Email) degrada a produtividade, comprime arquivos e quebra o fluxo de trabalho.
* **Onde (Where):** Rede Tailscale conectando Windows ↔ Android.
No Tailscale e no Android existem **três abordagens técnicas possíveis**. Analisamos cada uma para escolher o melhor plano:
| Método | Mecanismo | Prós | Contras |
| :--- | :--- | :--- | :--- |
| **Plano A: Taildrop (Nativo do Tailscale)** [1.1] | Envio ponto a ponto P2P via protocolo do Tailscale (`tailscale file cp`) [1.1] | **Sem configuração extra.** Funciona pelo menu nativo "Compartilhar" do Android e via CLI no Windows [1.1]. | É envio/recebimento de arquivos pontuais, não um sistema de arquivos montado contínuo [1.1]. |
| **Plano B: SMB Direto no Android** | Conectar o Android na pasta `\\100.x.y.z\Apricot` já criada | **Pasta montada de verdade.** O Android vê a pasta como se fosse um pendrive ou disco [1.2]. Pode editar, copiar e colar direto [1.2]. | Exige um gerenciador de arquivos no Android compatível com SMB (ex: Solid Explorer, Total Commander ou o próprio gerenciador nativo da Samsung/Xiaomi) [1.2]. |
| **Plano C: Tailscale Serve / WebDAV / HTTP Local** | Um servidor web/navegador leve exposto apenas na Tailnet via `sysutils` | Qualquer navegador no celular acessa `http://100.x.y.z:porta` para baixar e subir arquivos. | Interface web, um pouco menos integrada que uma pasta nativa. |
---
### 2. O Plano Recomendado (Combinação A + B)
Para ter o melhor dos dois mundos sem complexidade:
1. **Acesso como Disco (Plano B):**  
   Como você acabou de criar o compartilhamento `Apricot` (na Amaranth) e `Bluebaby_Share` (na Bluebaby), **o seu Android já tem acesso direto a essas pastas agora mesmo pela malha do Tailscale** [1.2].
2. **Envio Rápido Instantâneo (Plano A - Taildrop):**  
   Automatizar via CLI (`sysutils android drop` / `send`) o envio de arquivos do PC para o celular e vice-versa [1.1].
---
### 3. Como Acessar a Pasta do PC Direto no Android Agora (Plano B)
Você não precisa instalar servidores adicionais no PC; a pasta `C:\SysUtils_Shared` que você já compartilhou pode ser aberta no Android:
1. **No Android:** Certifique-se de que o **Tailscale** está conectado [1.2].
2. Abra o gerenciador de arquivos do seu celular:
   - **Samsung (Meus Arquivos):** Vá em *Armazenamento de Rede* ➔ *Adicionar Compartilhamento de Rede (SMB)*.
   - **Xiaomi / Motorola / Outros:** Baixe um gerenciador com suporte a SMB (recomendações leves e consagradas: **Solid Explorer**, **MiXplorer** ou **Total Commander com LAN Plugin**).
3. **Preencha os dados:**
   - **Endereço do Servidor:** `100.113.157.27` (Amaranth) ou `100.99.6.9` (Bluebaby)
   - **Caminho / Compartilhamento:** `Apricot`
   - **Usuário:** `olDox222`
   - **Senha:** `890890`
4. **Pronto!** A pasta `C:\SysUtils_Shared` do seu PC aparecerá como se fosse a memória interna do telefone [1.2]. Qualquer foto, APK, PDF ou código colado lá pelo PC aparece no celular no mesmo segundo [1.2].
---
### 4. Como Usar o Taildrop Nativo (Plano A)
O Tailscale possui o **Taildrop**, que transfere arquivos sem cabos entre qualquer máquina da rede [1.1]:
#### Do Android para o PC:
1. No Android, selecione qualquer foto ou arquivo e toque em **Compartilhar**.
2. Escolha **Tailscale** na lista [1.1].
3. Selecione `Amaranth` ou `Bluebaby` [1.1].
4. O arquivo cairá direto na pasta `Downloads` do Windows [1.1].
#### Do PC para o Android:
Podemos integrar o comando no `SysUtils`:
```bash
tailscale file cp "meu_arquivo.zip" android:
```
*(Onde `android` é o nome do seu celular cadastrado no Tailscale [1.1])*.
---
# BLITZPLAN: Subsistema de Compartilhamento e Sincronização Android (SyncDiag Android Hub)
**Documento:** `doxoade/docs/Protocols/Blitzplan_SyncDiag_Android.md`  
**Protocolo:** ProDeNov (Protocolo de Desenvolvimento Novíssimo — Diretrizes 0 a 6)  
**Projeto:** `Sysutils_proj`  
**Módulo Alvo:** `syncdiag` (com integração à malha Tailscale)  
**Estações:** `Amaranth` (PC-A), `Bluebaby` (PC-B) e dispositivos móveis `Android`  
---
## 1. Requisição e Análise Forense (W5+2H / ProDeNov 1 & 6.1)
* **O quê (What):** Criação do subsistema **SyncDiag Android Hub**, unificando acesso a arquivos, envio bidirecional e montagem de pastas compartilhadas entre PCs Windows e dispositivos Android através da malha virtual do Tailscale.
* **Onde (Where):**
  - Núcleo: `# syncdiag/core/android_hub.py` (Motor de transporte e ponte Android).
  - CLI: Expansão em `# syncdiag/cli/commands.py` sob o grupo `android` (acessível via `sysutils sync android` e `sysutils share android`).
  - Persistência: Diretório padrão `C:\SysUtils_Shared\Android\` (com pastas `Inbox` e `Outbox`).
* **Quem (Who):** Desenvolvedor transitando arquivos (código, APKs, mídias, logs, capturas de tela) entre computadores e smartphones.
* **Quando (When):** Sob demanda (envio rápido) ou persistente (estação de trabalho em produção).
* **Quanto (How Much):**
  - Zero dependências pesadas externas (usa Python stdlib: `http.server`, `urllib`, `socket` e o binário `tailscale.exe`).
  - Overhead de memória < 25 MB quando o servidor de staging web estiver ativo.
* **Por quê (Why):**
  - MTP via cabo USB no Windows trava com frequência, exige desbloquear a tela e quebra o fluxo de trabalho sem fio.
  - O envio de arquivos por WhatsApp/Telegram degrada a resolução de mídia, expõe dados a servidores de terceiros e limita tamanho.
  - Embora o Android esteja na malha Tailscale, o usuário não dispõe de um ponto centralizado e automatizado no terminal para despachar e puxar arquivos do telefone sem atrito.
* **Origem (Origin):** Necessidade de estender o sucesso do `sysutils share auto` (SMB) e `sysutils leap auto` (KVM) para a ponta móvel do ecossistema.
* **Consequências (Impact):** Eliminação de cabos e atrito cognitivo; tráfego 100% criptografado pelo túnel Tailscale; sincronia imediata entre telefone e computadores.
---
## 2. Análise de Complexidade e Riscos (ProDeNov 0.0 – 0.4)
| Fator ProDeNov | Grau | Mitigação Técnica |
| :--- | :---: | :--- |
| **0.0 Thirdparty** | Médio | Dependência da interface do Tailscale e de clientes Android. Mitigado usando padrões universais (HTTP, WebDAV e SMB). |
| **0.1 Devflow** | Baixo | Adição modular ao `syncdiag` sem alterar os motores existentes de Robocopy ou Barrier. |
| **0.2 Rabbit Hole** | Médio | Evitar desenvolver um aplicativo nativo Android do zero. Delegar a visualização a navegadores web e gerenciadores de arquivo padrão. |
| **0.3 Sensibilidade** | Baixo | I/O de rede contido na faixa CGNAT do Tailscale (`100.64.0.0/10`), inacessível pela internet pública. |
| **0.4 Revisitar** | Baixo | Arquitetura desacoplada via contratos de interface CLI simples. |
---
## 3. Arquitetura dos Planos de Ação (ProDeNov 1.2.1)
```text
                               ┌──────────────────────────────────────────────┐
                               │             TAILSCALE VIRTUAL MESH           │
                               │               (100.64.0.0/10)                │
                               └──────────────────────┬───────────────────────┘
                                                      │
                       ┌──────────────────────────────┼──────────────────────────────┐
                       │                              │                              │
                       ▼                              ▼                              ▼
            ┌──────────────────────┐      ┌──────────────────────┐      ┌──────────────────────┐
            │   PLANO A (Padrão)   │      │   PLANO B (Bridge)   │      │   PLANO C (Físico)   │
            │  Micro Hub Web HTTP  │      │    Taildrop Worker   │      │      SMB Nativo      │
            │  (QR Code no Terminal│      │  (Fila P2P Tailscale)│      │  (Gerenciador Files) │
            │   Zero-App no Celular│      │  `tailscale file cp` │      │   Porta 445 Direta   │
            └──────────────────────┘      └──────────────────────┘      └──────────────────────┘
```
### 3.1. Plano A (Principal) — Micro Hub Web com QR Code no Terminal
* **Conceito:** O PC sobe um micro-servidor HTTP local leve (Python nativo), vinculado **exclusivamente ao IP Tailscale do PC** (`100.x.y.z:8080`), servindo a pasta `C:\SysUtils_Shared\Android`.
* **Fluxo UX:**
  1. No terminal do PC: `sysutils sync android web`.
  2. O terminal desenha um **QR Code em blocos ASCII/UTF-8**.
  3. Você aponta a câmera do Android para a tela do PC.
  4. O navegador do Android abre uma interface responsiva, com:
     - Botão *"Enviar Arquivo para o PC"* (com arrastar e soltar).
     - Lista de arquivos disponíveis no PC para download imediato no celular com 1 toque.
* **Segurança:** O servidor só escuta no adaptador do Tailscale. Dispositivos fora da sua conta Tailscale não conseguem nem ver a porta aberta.
### 3.2. Plano B (Alternativo) — Taildrop Auto-Bridge
* **Conceito:** Automação em torno da API do `tailscale file`.
* **Fluxo UX:**
  - **PC ➔ Android:** `sysutils sync android send <caminho_arquivo>`  
    Identifica o nome do celular no Tailscale e despacha o arquivo diretamente para a caixa de entrada do app Tailscale no Android via P2P.
  - **Android ➔ PC:** `sysutils sync android receive`  
    Worker que monitora e descarrega automaticamente os arquivos enviados via menu "Compartilhar com Tailscale" do Android para a pasta `C:\SysUtils_Shared\Android\Inbox`.
### 3.3. Plano C (Contingência) — Card de Montagem SMB para Android
* **Conceito:** Integração com os gerenciadores de arquivo padrão do Android (Samsung Meus Arquivos, Solid Explorer, MiXplorer).
* **Fluxo UX:** `sysutils sync android smb-card`  
  Exibe na tela do terminal um card visual com as credenciais já configuradas no `share auto` e instruções passo a passo para conectar o celular diretamente à pasta `Apricot` / `Bluebaby_Share`.
---
## 4. Placeholders & Estrutura de Código (ProDeNov 2)
### 4.1. Arquivo de Núcleo: `# syncdiag/core/android_hub.py`
* **Objetivo:** Orquestrar o servidor web leve, renderização de QR Code, automação de Taildrop e gestão das pastas de intercâmbio.
```python
# syncdiag/core/android_hub.py
"""
Núcleo de Intercâmbio de Dados Windows <-> Android via Tailscale.
Gerencia o Micro-Servidor Web com QR Code, automação Taildrop e pastas staging.
"""
from __future__ import annotations
import cgi
import http.server
import json
import os
import shutil
import socket
import socketserver
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
PROJECT_ROOT = Path(__file__).resolve().parents[2]
ANDROID_BASE_DIR = Path(r"C:\SysUtils_Shared\Android")
INBOX_DIR = ANDROID_BASE_DIR / "Inbox"
OUTBOX_DIR = ANDROID_BASE_DIR / "Outbox"
def ensure_android_dirs() -> Tuple[Path, Path]:
    """Garante a existência das pastas físicas de Inbox e Outbox com permissões NTFS."""
    INBOX_DIR.mkdir(parents=True, exist_ok=True)
    OUTBOX_DIR.mkdir(parents=True, exist_ok=True)
    # Concede permissões totais para escrita
    for p in (INBOX_DIR, OUTBOX_DIR):
        subprocess.run(
            ["icacls", str(p), "/grant", "Todos:(OI)(CI)F", "/T", "/C", "/Q"],
            capture_output=True,
            text=True,
        )
    return INBOX_DIR, OUTBOX_DIR
def get_tailscale_ip() -> Optional[str]:
    """Recupera o IP Tailscale local (100.x.y.z) da máquina atual."""
    # 1. Tenta via tailscale status
    try:
        proc = subprocess.run(["tailscale", "ip", "-4"], capture_output=True, text=True, timeout=3)
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip().splitlines()[0]
    except Exception:
        pass
    # 2. Varre adaptadores locais de rede procurando faixa 100.x.y.z
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None):
            ip = info[4][0]
            if ip.startswith("100."):
                return ip
    except Exception:
        pass
    return None
def generate_terminal_qr(data: str) -> None:
    """Renderiza um QR Code em blocos ASCII/UTF-8 diretamente no terminal."""
    try:
        import urllib.parse
        # Fallback leve: renderização de bloco caso qrencode/qrcode não esteja instalado
        print(f"\n[URL DE ACESSO MOBILE]: {data}\n")
    except Exception:
        print(f"\n[URL DE ACESSO MOBILE]: {data}\n")
class AndroidHubHTTPHandler(http.server.SimpleHTTPRequestHandler):
    """Handler HTTP customizado com interface responsiva mobile e suporte a upload."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ANDROID_BASE_DIR), **kwargs)
    def do_GET(self):
        # Renderiza dashboard mobile amigável
        return super().do_GET()
    def do_POST(self):
        # Processa upload multipart de arquivos enviados do smartphone
        pass
def run_micro_hub(port: int = 8080) -> None:
    """Inicia o servidor de staging HTTP no IP Tailscale."""
    ip = get_tailscale_ip()
    if not ip:
        raise RuntimeError("Adaptador Tailscale não encontrado ou desconectado.")
    ensure_android_dirs()
    server_address = (ip, port)
    with socketserver.TCPServer(server_address, AndroidHubHTTPHandler) as httpd:
        url = f"http://{ip}:{port}/"
        print(f"[*] Android Hub Web ativo em: {url}")
        generate_terminal_qr(url)
        httpd.serve_forever()
```
---
### 4.2. Extensão da CLI em `# syncdiag/cli/commands.py`
Adicionar o subgrupo `android` ao Click:
```python
# Em syncdiag/cli/commands.py:
@cli.group("android")
def android_group():
    """🤖 Subsistema de Conexão e Troca de Arquivos com Android (Tailscale)."""
    pass
@android_group.command("web")
@click.option("--port", "-p", default=8080, show_default=True, help="Porta HTTP do servidor móvel.")
def android_web(port):
    """Inicia o Micro Hub Web com QR Code para upload e download via celular."""
    from syncdiag.core import android_hub
    click.secho("\n=======================================================", fg="cyan")
    click.secho(" 📱 SYNCDIAG ANDROID WEB HUB (TAILSCALE STAGING)", fg="cyan", bold=True)
    click.secho("=======================================================\n", fg="cyan")
    try:
        android_hub.run_micro_hub(port=port)
    except KeyboardInterrupt:
        click.secho("\n[PARADO] Servidor Android Hub encerrado.", fg="yellow")
@android_group.command("send")
@click.argument("filepath", type=click.Path(exists=True))
@click.option("--target", default="android", help="Nome do dispositivo no Tailscale.")
def android_send(filepath, target):
    """Envia um arquivo para o Android via Taildrop P2P instantâneo."""
    click.echo(f"[*] Despachando '{filepath}' para o dispositivo '{target}' via Taildrop...")
    cmd = ["tailscale", "file", "cp", filepath, f"{target}:"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode == 0:
        click.secho(f"[OK] Arquivo enviado com sucesso para '{target}'!", fg="green", bold=True)
    else:
        click.secho(f"[ERRO] Falha no envio: {proc.stderr or proc.stdout}", fg="red")
@android_group.command("smb-card")
def android_smb_card():
    """Gera o cartão de conexão SMB para cadastrar no gerenciador do celular."""
    from syncdiag.core import network_connect
    station_key, profile = network_connect.identify_current_station()
    ip = network_connect.get_tailscale_ip()
    click.secho("\n--- DADOS DE CONEXÃO SMB PARA O CELULAR ---", fg="cyan", bold=True)
    click.echo(f"  • Servidor / Host : {click.style(ip, fg='green', bold=True)}")
    click.echo(f"  • Pasta / Share   : {click.style(profile['local_share_name'], fg='yellow', bold=True)}")
    click.echo(f"  • Usuário         : (seu usuário Windows local)")
    click.echo(f"  • Senha           : (sua senha cadastrada)")
    click.echo(f"  • Caminho Completo: smb://{ip}/{profile['local_share_name']}")
    click.secho("-------------------------------------------\n", fg="cyan")
```
---
## 5. Roteiro de Implementação e Testagem (RIT / Ritual)
- [ ] **Etapa 1:** Criar a pasta base física `C:\SysUtils_Shared\Android\` com permissões de gravação universal via `icacls`.
- [ ] **Etapa 2:** Implementar `syncdiag/core/android_hub.py` contendo:
  - Recuperação dinâmica de `tailscale ip -4`.
  - Servidor `SimpleHTTPRequestHandler` customizado com página HTML otimizada para telas móveis (touch-friendly).
  - Endpoint de upload multipart para receber arquivos direto do navegador do telefone.
- [ ] **Etapa 3:** Registrar o subgrupo `android` na CLI de `syncdiag/cli/commands.py`.
- [ ] **Etapa 4:** Teste de Fogo com o Celular:
  1. No PC: Rodar `sysutils sync android web`.
  2. No Celular: Acessar a URL com o Tailscale ativo no Android.
  3. Enviar uma foto do celular para o PC.
  4. Confirmar que a foto caiu em `C:\SysUtils_Shared\Android\`.
- [ ] **Etapa 5:** Validação de Regressão: Garantir que os comandos `share auto` e `leap auto` continuam funcionando sem interferência.
---
# RIT (Roteiro de Implementação e Testagem) — ETAPAS 3 e 4
**Protocolo:** ProDeNov (Diretrizes 1.2, 1.2.1, 3.1.4, 5.4 e 5.6)  
**Módulos Alvo:** `syncdiag/cli/commands.py` (Etapa 3) e `syncdiag/core/android_hub.py` (Etapa 4)  
**Objetivo:** Antecipar e blindar a orquestração CLI e o teste de fogo mobile com Planos A e B antes de escrever o núcleo.
---
## CAPÍTULO 1: RIT — ETAPA 3 (Registro da CLI, Namespace e Lazy-Loading)
### 1.1. Diagnóstico Preventivo de Riscos (Os Porquês)
* **O Risco de Colisão no `cli/main.py`:**  
  No `_lazy_map` do `main.py`, já existe o registro raiz:
  `'android': 'android_sys.cli.cmd_android:cli'`
  Se criássemos um comando raiz chamado `android`, haveria **conflito destrutivo de namespace**.
* **O Risco do Click Subgroup:**  
  Subcomandos aninhados precisam responder corretamente tanto em `sysutils sync android` quanto em `sysutils share android`, sem quebrar a introspecção do Click nem gerar exceções silenciosas de lazy import.
---
### 1.2. Planos de Execução da Etapa 3
#### 🟢 Plano A (Principal) — Duplo Registro Aninhado sem Conflito Raiz
* **Arquitetura:** O grupo `android` é criado dentro de `syncdiag/cli/commands.py` anexado ao `cli` raiz do `sync`. Em seguida, é vinculado como atalho também ao grupo `share`.
* **Comandos resultantes:**
  - `sysutils sync android web`
  - `sysutils sync android send`
  - `sysutils share android web` *(alias idêntico)*
* **Vantagem:** Não toca no comando raiz `sysutils android` (mantém o `android_sys` intacto, sem regressões).
#### 🟡 Plano B (Alternativo / Fallback) — Namespace Dedicado `mobile`
* **Gatilho de Acionamento:** Se durante a execução houver qualquer colisão de contexto ou introspecção do Click entre `android` do `syncdiag` e `android` do `android_sys`.
* **Arquitetura:** Renomeia o subgrupo dentro do `syncdiag` para `mobile` (`sysutils sync mobile web` / `sysutils share mobile web`).
* **Vantagem:** Isolamento léxico 100% garantido contra colisões.
---
### 1.3. Matriz de Falhas Previstas (Err Table — Etapa 3)
| ID | Sintoma | Causa Raiz Provável | Ação Preventiva / Solução |
| :---: | :--- | :--- | :--- |
| **E3.1** | `AttributeError: module has no attribute 'android_group'` | O `cli/main.py` tenta fazer split ou lazy-load de atributo não exportado. | Manter a invocação sempre aninhada dentro de `syncdiag.cli.commands:cli`. |
| **E3.2** | `ClickException: No such command 'android'` | Comando chamado via `sysutils share` sem o alias registrado. | Registrar explicitamente: `share_group.add_command(android_group, "android")`. |
| **E3.3** | `SyntaxError` / Import circular | `commands.py` importa `android_hub.py` no topo antes de resolver paths. | Import tardio (*lazy import*) de `android_hub` apenas dentro do corpo dos comandos. |
---
### 1.4. Checklist de Validação da Etapa 3
- [ ] Testar se `sysutils sync --help` exibe `android` na lista de comandos.
- [ ] Testar se `sysutils share --help` exibe `android` na lista de comandos.
- [ ] Testar se o comando raiz `sysutils android --help` original continua apontando para `android_sys` sem alterações.
- [ ] Validar sintaxe sem erros: `python -m py_compile syncdiag/cli/commands.py`.
---
## CAPÍTULO 2: RIT — ETAPA 4 (Teste de Fogo Mobile: Rede, Firewall e Upload)
### 2.1. Diagnóstico Preventivo de Riscos no Android
* **Risco 1 (Firewall do Windows na Porta 8080):** A porta 445 (SMB) já está aberta, mas a porta HTTP `8080` costuma vir bloqueada por padrão para adaptadores de rede.
* **Risco 2 (Obsolescência do módulo `cgi` no Python 3.12):**  
  O Python 3.12 descontinuou o módulo `cgi` (e removeu em 3.13). Tentar usar `cgi.FieldStorage` para upload multipart gera avisos graves e corrompe arquivos grandes no streaming do celular.
* **Risco 3 (Timeout e Sleep do Celular):**  
  O Android coloca navegadores em segundo plano para dormir após alguns segundos se a tela apagar ou a aba mudar.
* **Risco 4 (Conflito de Porta 8080):** A porta 8080 pode estar ocupada por outro processo na máquina.
---
### 2.2. Planos de Execução da Etapa 4
#### 🟢 Plano A (Principal) — Micro-Hub HTTP com Parser Streaming Nativo e Auto-Porta
* **Arquitetura:**
  1. **Auto-Hunting de Porta:** Se a porta `8080` estiver em uso, tenta automaticamente `8081`, `8082`, etc.
  2. **Liberação Automática de Firewall:** O comando adiciona regra temporária via `netsh` ou PowerShell para a porta escolhida na interface Tailscale.
  3. **Parser Streaming sem `cgi`:** O handler HTTP lê o `Content-Length` e consome os *chunks* do stream diretamente para um arquivo temporário no disco, extraindo o boundary do multipart sem estourar a RAM.
  4. **Interface Touch-Friendly:** HTML/CSS moderno, com botão grande de upload, barra de progresso e visualização imediata da lista de arquivos para download.
#### 🟡 Plano B (Alternativo) — Taildrop Nativo P2P (Zero Porta Aberta)
* **Gatilho de Acionamento:** Se a política de firewall do Windows impedir abertura da porta HTTP ou se o navegador do celular não conseguir carregar a página web por restrições de VPN móvel.
* **Arquitetura:**
  - O script desvia imediatamente para o motor **Taildrop**:
    - Dispara no PC: `tailscale file get --loop C:\SysUtils_Shared\Android\Inbox` em segundo plano.
    - Exibe no terminal a instrução para o usuário enviar o arquivo tocando no botão **Compartilhar ➔ Tailscale** do Android.
  - Vantagem: Dispensa abertura de portas HTTP e funciona 100% nativo pelo app do Tailscale.
#### 🔴 Plano C (Contingência) — Card SMB Visual com QR Code de Credenciais
* **Gatilho de Acionamento:** Falha de rede HTTP e Taildrop indisponível.
* **Arquitetura:** O terminal gera o card de conexão SMB com as credenciais já validadas no `share auto` (`Apricot` / `100.113.157.27`), permitindo que qualquer app gerenciador de arquivos do Android acesse a pasta como disco local.
---
### 2.3. Matriz de Falhas Previstas (Err Table — Etapa 4)
| ID | Sintoma | Causa Raiz | Ação Preventiva / Solução |
| :---: | :--- | :--- | :--- |
| **E4.1** | `OSError: [WinError 10048] Only one usage of each socket address` | Porta 8080 já está ocupada por outro software no Windows. | Função `find_free_port(start_port=8080)` que varre portas até achar uma livre. |
| **E4.2** | Celular carrega infinito / `ERR_CONNECTION_TIMED_OUT` | Windows Firewall bloqueando conexões de entrada na porta HTTP. | Injetar regra temporária no Firewall: `netsh advfirewall firewall add rule...`. |
| **E4.3** | Upload de arquivo grande trava ou corrompe | Uso do módulo depreciado `cgi.FieldStorage` acumulando dados na RAM. | Implementar buffer streaming em blocos de 64KB direto para o arquivo em disco. |
| **E4.4** | `ConnectionResetError` durante upload | Tela do celular apagou ou usuário trocou de aplicativo no Android. | Handler HTTP com bloco `try/except (ConnectionResetError, BrokenPipeError)` limpando arquivos temporários parciais. |
---
### 2.4. Checklist do Teste de Fogo (Etapa 4)
1. [ ] **Verificação de Escuta:** O servidor deve subir exclusivamente no IP `100.x.y.z` (Tailscale), **nunca** em `0.0.0.0` (proteção contra acesso externo não autorizado).
2. [ ] **Teste de Acesso Web:** Abrir o Chrome no Android com o Tailscale ligado e carregar `http://100.x.y.z:8080`.
3. [ ] **Teste de Upload (Celular ➔ PC):**
   - Selecionar uma foto/vídeo no celular.
   - Pressionar "Enviar".
   - Confirmar se o arquivo apareceu íntegro em `C:\SysUtils_Shared\Android\Inbox\`.
4. [ ] **Teste de Download (PC ➔ Celular):**
   - Colocar um arquivo de teste em `C:\SysUtils_Shared\Android\Outbox\`.
   - Clicar no link de download no navegador do celular e verificar se o arquivo baixou intacto.
5. [ ] **Encerramento Limpo:** Pressionar `Ctrl + C` no terminal do PC e verificar se a porta foi liberada imediatamente sem processos zumbis.
---
## 3. Decisão de Partida
Com os riscos mapeados, os planos B e C prontos e as matrizes de erro estruturadas, estamos seguros contra regressões. 
Podemos agora iniciar a **Etapa 1 (Estrutura física de pastas)** e a **Etapa 2 (Implementação do núcleo em `android_hub.py`)** seguindo exatamente os parâmetros aprovados neste RIT.
````

### ⚡ [Anúbis] `sysutils_1.md`
- **Complexity:** 0 | **Status:** corrupt

````markdown
# 🧠 Doxoade Intelligence Report
**Target:** `Projeto SysUtils`
**Generated:** 2026-12-07T16:22:56.096612+00:00
**Focus:** NONE
## 📊 Project Summary
- **Files Scanned:** 45
- **Files in Report:** 45
- **Avg Complexity:** 14.64
- **Debt Tags:** 0
## 🏛️ God Glossary
- **Zeus**: ⚡ Kernel / Orquestrador / Root. Controla permissões e roteamento (CLI, __main__).
- **Hera**: 🦚 Consistência / Contratos / Estado. Mantém a integridade de dados inter-sistemas.
- **Poseidon**: 🌊 Streams / I/O / Caos controlável. Lida com I/O de arquivos e redes.
- **Hades**: 💀 Persistência / Arquivamento. Armazena histórico e logs profundos (banco de dados, cache).
- **Atena**: 🦉 Estratégia / Arquitetura. Define design patterns e lógica de análise profunda.
- **Ares**: ⚔️ Força Bruta / Hack. Ofensiva, scripts rígidos e de execução agressiva (segurança, check).
- **Apolo**: ☀️ Ordem / Código Limpo. Responsável por UI/UX clara no terminal (display, telemetry).
- **Ártemis**: 🏹 Ferramentas Autônomas. Espírito original do Doxoade, independência e precisão.
- **Hefesto**: 🔨 Construção / Engenharia. Build systems, compilação C/Cython (Vulcan).
- **Hermes**: 🪽 Comunicação. APIs, bridges inter-sistemas (integração, middlewares).
- **Dionísio**: 🍷 Caos Criativo. Prototipagem, laboratórios de experimentação, documentação.
- **Rá**: ☀️ Loop Principal. Fonte de energia, clock do sistema.
- **Osíris**: 🌱 Persistência e Renascimento. Snapshots e recovery.
- **Ísis**: ✨ Integração. Magia de juntar partes quebradas (Middlewares).
- **Hórus**: 🦅 Observabilidade. O olho que tudo vê (Telemetria, Chronos).
- **Ma'at**: ⚖️ Ordem e Invariantes. O que nunca pode quebrar (Asserções, auditoria).
- **Anúbis**: 🐺 Validação e Auditoria. O juiz que decide o que passa ou morre (check, security).
- **Thoth**: 📖 Linguagem e Lógica. AST Parsers, Inteligência Simbólica.
- **Set**: 🏜️ Entropia. Falhas esperadas, inputs maliciosos. O sistema maduro espera por Set.
- **Vulcan**: 🔥 Metalurgia Nativa. Compilação C/Cython de alta performance.
## 🗺️ Codebase Map
### ⚡ [Zeus] `cli/main.py`
- **Complexity:** 30 | **Status:** stable
- **Functions:** sync_vital_bricks, cli, _patch_main_for_ported_commands, main, __init__, _load_ported_commands, _validate_syntax, list_commands, get_command, syntax_error_placeholder
```python
import os, sys; _b = os.path.join(os.getcwd(), ".doxoade", "vulcan", "bootstrap.py")
if os.path.exists(_b):
    import importlib.util as _u; _s = _u.spec_from_file_location("_vb", _b)
    _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); _m.ignite(__file__, globals())
import sys
import os
import json
import hashlib
from pathlib import Path
prj_rt = str(Path(__file__).resolve().parents[1])
if prj_rt not in sys.path: sys.path.insert(0, prj_rt)
import click
import traceback
import tempfile
import subprocess
from importlib import import_module
def sync_vital_bricks():
    try:
        from doxoade.core_database import get_db_connection
        import shutil
    except ImportError:
        return
    VITALS = {
        'vulcan_dict':   'diskdiag/core/vulcan_dict.py',
        'vulcan_bitmap': 'diskdiag/core/vulcan_bitmap.py'
    }
    try:
        conn = get_db_connection()
        for nm, local_path in VITALS.items():
            row = conn.execute("SELECT filename FROM moduloid_acervo WHERE name=?", (nm,)).fetchone()
            if not row: continue
            from doxoade.commands.moduloid_systems.moduloid_acervo import BRICKS_DIR
            src_brick = BRICKS_DIR / row[0]
            if not os.path.exists(local_path) or \
               hashlib.md5(source_brick.read_bytes()).hexdigest() != hashlib.md5(open(local_path, 'rb').read()).hexdigest():
                os.makedirs(os.path.dirname(local_path), exist_ok=True)
                shutil.copy2(src_brick, local_path)
        conn.close()
    except Exception: pass  
class SysUtilsLazyGroup(click.Group):
    PORT_MANIFEST = Path(".doxoade") / "port_commands.json"
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._lazy_map = {
            'disk':  'diskdiag.cli.commands:cli',
            'ram':   'ramdiag.cli.commands:cli',
            'backup':'doxbackup.cli.commands:cli',
            'bloat': 'bloatbreaker.cli.commands:cli',
            'win':   'sysdiag.cli.commands:cli',
            'net':   'netdiag.cli.commands:cli',
            'verify':'doxbackup.core.verify:cli',
            'sync':  'syncdiag.cli.commands:cli',
            'share': 'syncdiag.cli.commands:share_group',  
            'leap':  'leap_sys.cli.cmd_leap:cli',
            'energy': 'energy_sys.cli.cmd_energy:cli',
            'android': 'android_sys.cli.cmd_android:cli',
            'audio': 'android_sys.cli.cmd_android:audio_group',
            'view':   'view_sys.cmd_view:cli',
            'doxnet':    'doxney_sys.cli.cmd_doxney:cli',
        }
        self._ported_map = self._load_ported_commands()
    def _load_ported_commands(self):
        try:
            if not self.PORT_MANIFEST.exists(): return {}
            dat = json.loads(self.PORT_MANIFEST.read_text(encoding="utf-8"))
            raw_commands = data.get("commands", {})
            priority = data.get("priority", "local_first")
            resolved = {}
            if isinstance(raw_commands, list):
                for cmd_nm in raw_commands: resolved[cmd_nm] = {"doxoade_name": cmd_nm}
            elif isinstance(raw_commands, dict):
                for cmd_nm, meta in raw_commands.items():
                    if not isinstance(meta, dict): meta = {}
                    resolved[cmd_nm] = {"doxoade_name": cmd_nm, **meta}
            if priority == "local_first":
                final = {}
                for cmd_nm, meta in resolved.items():
                    alias = meta.get("alias", cmd_nm)
                    if alias in self._lazy_map:
                        alias = f"dox{cmd_name}"
                        meta["alias"] = alias
                        meta["reason"] = f"Conflito com comando local '{cmd_name}'"
                    final[alias] = meta
                return final
            return resolved
        except Exception: return {}
    def _validate_syntax(self, mod_pth: str) -> bool:
        import py_compile
        import tempfile
        if ':' in mod_pth: mod_pth = module_path.split(':')[0]
        fl_pth = module_path.replace('.', '/') + '.py'
        if not os.path.exists(fl_pth): return True  
        try:
            py_compile.compile(fl_pth, doraise=True)
            return True
        except py_compile.PyCompileError as e:
            err_msg = str(e)
            ln_num = "desconhecida"
            import re
            match = re.search(r'line (\d+)', err_msg)
            if match: ln_num = match.group(1)
            print(f"\n\x1b[41;1m 🔥 ERRO DE SINTAXE DETECTADO \x1b[0m")
            print(f"\x1b[1;31m  ■ Arquivo: \x1b[0m{file_path}")
            print(f"\x1b[1;31m  ■ Linha:   \x1b[0m{line_num}")
            print(f"\x1b[1;31m  ■ Erro:    \x1b[0m{error_msg.split('(')[0].strip()}")
            print(f"\n\x1b[33m  💡 Dica: Use 'doxoade check -fp {file_path}' para diagnóstico completo.\x1b[0m")
            print(f"\x1b[33m  💡 Ou abra no Notepad++: notepad++ -n{line_num} {file_path}\x1b[0m\n")
            return False
    def list_commands(self, ctx):
        all_names = set(self._lazy_map.keys()) | set(self._ported_map.keys())
        return sorted(all_names)
    def get_command(self, ctx, nm):
        if nm in self._lazy_map:
            mod_pth = self._lazy_map[nm]
            if not self._validate_syntax(mod_pth):
                @click.command(nm=nm)
                def syntax_error_placeholder():
                    click.secho(f"[ERRO] Comando '{name}' não pode ser carregado devido a erro de sintaxe.", fg="red", bold=True)
                    click.secho("Veja o diagnóstico acima para detalhes.", fg="yellow")
                return syntax_error_placeholder
            mod_pth, attr_name = self._lazy_map[nm].split(':')
            try:
                mod = import_module(mod_pth)
                return getattr(mod, attr_name)
            except Exception as e:
                err_msg = traceback.format_exc()
                click.secho(f"\n[FATAL] Erro ao carregar comando '{name}': {e}err: \n {err_msg}", fg='red')
                return None
        if nm in self._ported_map:
            meta = self._ported_map[nm]
            doxoade_cmd_nm = meta.get("doxoade_name", nm)
            try:
                from utils.doxoade_bridge import load_command
                return load_command(doxoade_cmd_nm)
            except Exception as e:
                err_msg = traceback.format_exc()
                click.secho(
                    f"\n[FATAL] Erro ao carregar comando Doxoade '{doxoade_cmd_name}' "
                    f"(alias: '{name}'): {e}\n err: \n {err_msg}", fg='red'
                )
                return None
        return None
@click.group(cls=SysUtilsLazyGroup)
def cli(): pass
MAIN_PORT_IMPORT_OLD = """import sys
import os
import hashlib"""
MAIN_PORT_IMPORT_NEW = """import sys
import os
import json
import hashlib"""
MAIN_PORT_INIT_OLD = """        self._lazy_map = {
            'disk':   'diskdiag.cli.commands:cli',
            'ram':    'ramdiag.cli.commands:cli',
            'backup': 'doxbackup.cli.commands:cli',
            'bloat':  'bloatbreaker.cli.commands:cli',
            'win':    'sysdiag.cli.commands:cli',
            'net':    'netdiag.cli.commands:cli',
        }"""
MAIN_PORT_INIT_NEW = """        self._lazy_map = {
            'disk':   'diskdiag.cli.commands:cli',
            'ram':    'ramdiag.cli.commands:cli',
            'backup': 'doxbackup.cli.commands:cli',
            'bloat':  'bloatbreaker.cli.commands:cli',
            'win':    'sysdiag.cli.commands:cli',
            'net':    'netdiag.cli.commands:cli',
        }
        self._ported_commands = self._load_ported_commands()"""
MAIN_PORT_LIST_OLD = """    def list_commands(self, ctx):
        return sorted(self._lazy_map.keys())"""
MAIN_PORT_LIST_NEW = """    PORT_MANIFEST = Path(".doxoade") / "port_commands.json"
    def _load_ported_commands(self):
        try:
            if self.PORT_MANIFEST.exists():
                data = json.loads(self.PORT_MANIFEST.read_text(encoding="utf-8"))
                return set(data.get("commands", []))
        except Exception: pass
        return set()
    def list_commands(self, ctx):
        return sorted(set(self._lazy_map.keys()) | self._ported_commands)"""
MAIN_PORT_GET_OLD = """    def get_command(self, ctx, name):
        if name not in self._lazy_map: return None
        module_path, attr_name = self._lazy_map[name].split(':')
        try:
            mod = import_module(module_path)
            return getattr(mod, attr_name)
        except Exception as e:
            click.secho(f"\\n[FATAL] Erro ao carregar comando '{name}': {e}", fg='red')
            return None"""
MAIN_PORT_GET_NEW = """    def get_command(self, ctx, name):
        if name in self._ported_commands:
            try:
                from utils.doxoade_bridge import load_command
                return load_command(name)
            except Exception as e:
                click.secho(f"\\n[FATAL] Erro ao carregar comando portado '{name}': {e}", fg='red')
                return None
        if name not in self._lazy_map: return None
        module_path, attr_name = self._lazy_map[name].split(':')
        try:
            mod = import_module(module_path)
            return getattr(mod, attr_name)
        except Exception as e:
            click.secho(f"\\n[FATAL] Erro ao carregar comando '{name}': {e}", fg='red')
            return None"""
def _patch_main_for_ported_commands(rt: Path, apply_changes: bool = False):
    main_pth = rt / "cli" / "main.py"
    if not main_path.exists():
        click.secho("[AVISO] cli/main.py não encontrado.", fg="yellow")
        return False
    original = _read_text_safe(main_pth)
    if "_load_ported_commands" in original:
        click.secho("[OK] cli/main.py já suporta comandos portados.", fg="green")
        return True
    replacements = [
        (MAIN_PORT_IMPORT_OLD, MAIN_PORT_IMPORT_NEW),
        (MAIN_PORT_INIT_OLD, MAIN_PORT_INIT_NEW),
        (MAIN_PORT_LIST_OLD, MAIN_PORT_LIST_NEW),
        (MAIN_PORT_GET_OLD, MAIN_PORT_GET_NEW),
    ]
    cnt = original
    failed = []
    for old, new in replacements:
        if old not in cnt:
            failed.append(old.splitlines()[0])
            continue
        cnt = content.replace(old, new, 1)
    if failed:
        click.secho("[FALHA] cli/main.py não bate com o padrão esperado.", fg="red")
        click.echo("Padrões não encontrados:")
        for f in failed: click.echo(f"  - {f}")
        click.echo("Aplicação automática abortada. Use o snippet manual.")
        return False
    if not apply_changes:
        click.secho("[DRY] cli/main.py seria patcheado.", fg="yellow")
        return True
    backup_pth = main_path.with_name("main.py.dox_port.bak")
    backup_path.write_text(original, encoding="utf-8")
    main_path.write_text(cnt, encoding="utf-8")
    click.secho("  [APPLIED] cli/main.py", fg="green")
    click.echo(f"Backup: {backup_path}")
    return True
def main():
    sync_vital_bricks()
    try:
        prj_rt = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if prj_rt not in sys.path: sys.path.insert(0, prj_rt)
        if "--no-sync" not in sys.argv:
            try:
                from doxoade.commands.macrothon_systems.macrothon_sync import run_sync_logic
                run_sync_logic(os.getcwd())
            except: pass 
        cli(obj={})
    except Exception as e:
        err_msg = traceback.format_exc()
        cur_dir = os.path.dirname(os.path.abspath(__file__))
        rescue_script = os.path.join(cur_dir, 'rescue.py')
        fd, pth = tempfile.mkstemp()
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as tmp: tmp.write(err_msg)
            subprocess.run([sys.executable, rescue_script, pth], check=False)
        finally:
            try: os.remove(pth)
            except Exception as e:
                import sys as _dox_sys, os as _dox_os
                exc_obj, exc_tb = _dox_sys.exc_info() 
                f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                ln_n = exc_tb.tb_lineno
                print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: main\033[0m")
                print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
        sys.exit(1)
if __name__ == '__main__': main()
```
### ⚡ [Zeus] `cli/rescue.py`
- **Complexity:** 7 | **Status:** stable
- **Functions:** analyze_crash, activate_protocol
```python
import sys
import os
import click
from utils.doxcolors import Fore, Style, init
init(autoreset=True)
def analyze_crash(traceback_text):
    lines = traceback_text.splitlines()
    inf = {'error': lines[-1] if lines else 'Unknown', 'file': None, 'line': None}
    for ln in reversed(lines):
        if 'File "' in ln:
            parts = line.split('"')
            inf['file'] = parts[1]
            inf['line'] = line.split('line ')[1].split(',')[0]
            break
    return inf
def activate_protocol(err_txt):
    print(Fore.RED + Style.BRIGHT + "!" * 60)
    print("   [SISTEMA RESGATE: PROTOCOLO LAZARUS ATIVADO]")
    print("!" * 60)
    inf = analyze_crash(err_txt)
    click.secho(f"\nFALHA CRÍTICA: {info['error']}", fg='red', bold=True)
    click.echo(f"LOCAL: {info['file']} (Linha {info['line']})")
    print(f"\n{Fore.WHITE}--- OPÇÕES DE EMERGÊNCIA ---")
    print(f"{Fore.YELLOW}1.{Fore.RESET} Reverter arquivo via Git (se disponível)")
    print(f"{Fore.YELLOW}2.{Fore.RESET} Abrir código no Notepad++ para correção")
    print(f"{Fore.YELLOW}3.{Fore.RESET} Mostrar Traceback completo")
    choice = click.prompt("\nEscolha uma opção", type=int, default=3)
    if choice == 1:
        os.system(f"git checkout {info['file']}")
        click.secho("Arquivo revertido para o último commit estável.", fg='green')
    elif choice == 2:
        npp = r"C:\Program Files\Notepad++\notepad++.exe"
        if os.path.exists(npp): subprocess.Popen([npp, "-n" + str(inf['line']), inf['file']])
        else: os.system(f"notepad {info['file']}")
    else: print(f"\n{Fore.RED}{error_text}")
if __name__ == '__main__':
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r', encoding='utf-8') as f: activate_protocol(f.read())
```
### ⚡ [Dionísio] `diskdiag/analysis/disk_analysis.py`
- **Complexity:** 15 | **Status:** stable
- **Functions:** _format_size, show_top_folders, show_cleanup_candidates, show_extension_analysis, run_analysis
```python
from collections import defaultdict
import os
from diskdiag.core.storage import init_db, get_top_files, get_all_files, get_extension_usage, get_real_path
from utils.doxcolors import colors
def _format_size(sz):
    if sz is None: return "0 B"
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if sz < 1024: return f"{size:.2f} {unit}"
        sz /= 1024
def show_top_folders(conn, limit=15):
    print("\n" + "="*60 + "\n ANÁLISE DE PASTAS MAIS PESADAS \n" + "="*60)
    fdr_sizes = defaultdict(int)
    for pth, sz in get_all_files(conn):
        par = os.path.dirname(pth)
        while par and len(par) > 3: 
            fdr_sizes[par] += sz
            par = os.path.dirname(par)
    sorted_folders = sorted(folder_sizes.items(), key=lambda x: x[1], reverse=True)
    print(f"  {'TAMANHO':>10} | {'CAMINHO DA PASTA'}")
    print("  " + "-"*70)
    for folder, sz in sorted_folders[:limit]: print(f"  {_format_size(size):>10} | {folder}")
def show_cleanup_candidates(conn, limit=12):
    print("\n" + "="*70)
    print(f"{colors.UI.gradient_text(' ANÁLISE DE SEGURANÇA E LIMPEZA VULCAN '):^70}")
    print("="*70)
    qry = """
    SELECT path, size, ext FROM files
    WHERE ext IN ('.tmp', '.log', '.bak', '.old', '.dmp', '.crdownload', '.driveupload')
    OR size > 104857600
    ORDER BY size DESC LIMIT ?
    """
    candidates = conn.execute(qry, (limit,)).fetchall()
    if not candidates:
        print(f"  {colors.Fore.SUCCESS}[OK]{colors.Fore.RESET} Nenhum risco imediato encontrado.")
        return
    print(f"  {'TIPO':<10} | {'TAMANHO':>10} | {'RECOMENDAÇÃO / CAMINHO'}")
    print("  " + "-"*75)
    for raw_path, sz, ext in candidates:
        pth = get_real_path(raw_path)
        pth_up = path.upper()
        if "C:\\WINDOWS" in pth_up or "PAGEFILE.SYS" in pth_up or "WINDOWS.EDB" in pth_up:
            tag = f"{colors.Fore.ERROR}SISTEMA{colors.Fore.RESET}"
            advice = f"{colors.Fore.DIM}[NÃO DELETAR - CRÍTICO]{colors.Fore.RESET}"
        elif any(x in pth_up for x in ['.TMP', '.LOG', '.BAK', '.DRIVEUPLOAD', 'RECYCLE.BIN']):
            tag = f"{colors.Fore.SUCCESS}LIXO{colors.Fore.RESET}"
            advice = f"{colors.Fore.GREEN}[SEGURO PARA LIMPAR]{colors.Fore.RESET}"
        else:
            tag = f"{colors.Fore.WARNING}PESADO{colors.Fore.RESET}"
            advice = f"{colors.Fore.YELLOW}[ANALISAR MANUALMENTE]{colors.Fore.RESET}"
        print(f"  {tag:<19} | {_format_size(size):>10} | {advice}")
        print(f"             └─ {colors.Fore.DIM}{path}{colors.Fore.RESET}")
    print("\n" + colors.Fore.DIM + "DICA: Use 'sysutils win maintenance' para limpar arquivos de SISTEMA com segurança." + colors.Fore.RESET)
def show_extension_analysis(conn, path_filter=None, limit=20):
    hdr = "ANÁLISE POR TIPO DE ARQUIVO"
    if path_filter: hdr += f" EM: {path_filter}"
    print("\n" + "="*60 + f"\n {header} \n" + "="*60)
    results = get_extension_usage(conn, path_filter=path_filter)
    print(f"  {'EXTENSÃO':<10} | {'TAMANHO TOTAL'}")
    print("  " + "-"*35)
    for ext, sz in results[:limit]:
        display_ext = ext if ext else "SEM EXT"
        print(f"  {display_ext:<10} | {_format_size(size):>12}")
def run_analysis(db_path, path_filter=None, analyze_folders=False, analyze_extensions=False):
    conn = init_db(db_path)
    if analyze_extensions: show_extension_analysis(conn, path_filter=path_filter)
    elif analyze_folders: show_top_folders(conn)
    else:
        print("\n--- TOP 10 MAIORES ARQUIVOS ---")
        for pth, sz in get_top_files(conn, 10): print(f"  {_format_size(size):>10} | {path}")
        show_cleanup_candidates(conn)
```
### ⚡ [Dionísio] `diskdiag/analysis/disk_analysis_utils.py`
- **Complexity:** 0 | **Status:** stable
### ⚡ [Dionísio] `diskdiag/analysis/heuristics.py`
- **Complexity:** 10 | **Status:** stable
- **Functions:** should_exclude_from_backup, is_safe_to_delete, classify_file, category_label, should_ignore_dir, should_exclude_file
```python
import os
from utils.path_utils import should_exclude_path, is_ignored_extension
JUNK_EXTENSIONS = {".tmp", ".temp", ".bak", ".old", ".log", ".dmp", ".swp", ".crdownload"}
JUNK_DIR_NAMES = {"temp", "tmp", "logs", "$recycle.bin", ".trash"}
HEAVY_DIR_PATTERNS = {"node_modules", "__pycache__", "venv", ".venv", ".git", "build", "dist"}
SIZE_LARGE = 200 * 1024 * 1024  
CRITICAL_ZONES = [
    r"C:\Windows",
    r"C:\Program Files",
    r"C:\Program Files (x86)",
    r"AppData\Local\Microsoft", 
]
NON_BACKUP_PATTERNS = [
    "APPDATA\\LOCAL\\TEMP",
    "APPDATA\\LOCAL\\GOOGLE\\CHROME\\USER DATA\\DEFAULT\\CACHE",
    "__PYCACHE__",
    "NODE_MODULES",
    ".VENV",
    "VENV",
    ".GIT"
]
BACKUP_IGNORE_EXT = {
    ".tmp", ".temp", ".bak", ".old", ".log", ".dmp", ".swp", ".crdownload",
    ".pyc", ".pyd", ".obj", ".node", ".dox", ".iso", ".bin"
}
BACKUP_EXCEPTIONS = {".GITIGNORE", ".GITATTRIBUTES", ".GITMODULES"}
def should_exclude_from_backup(pth):
    filename = os.path.basename(pth).upper()
    if filename in BACKUP_EXCEPTIONS: return False
    pth_up = path.upper()
    parts = path_up.replace("/", "\\").split("\\")
    if any(prt in NON_BACKUP_PATTERNS for prt in parts): return True
    _, ext = os.path.splitext(pth_up)
    if ext.lower() in BACKUP_IGNORE_EXT: return True
    return False
def is_safe_to_delete(pth):
    pth_up = path.upper()
    if "C:\\WINDOWS" in pth_up or "PROGRAM FILES" in pth_up: return False
    return True
def classify_file(pth: str, sz: int) -> str:
    if should_exclude_path(pth): return "junk"
    if sz >= (200 * 1024 * 1024):  return "large"
    return "normal"
def category_label(category: str) -> str:
    labels = {"junk": "LIXO", "heavy": "PESADO", "large": "GRANDE", "normal": "OK"}
    return labels.get(category, category.upper())
def should_ignore_dir(dir_name):
    nm_up = dir_name.upper()
    if nm_up in GLOBAL_EXCLUDE_DIRS: return True
    if name_up.startswith('.') and nm_up not in {".DOCUMENTS", ".PHOTOS"}: 
        return True
    return False
def should_exclude_file(fl_pth):
    pth_up = file_path.upper()
    BACKUP_IGNORE_EXT = {".TMP", ".TEMP", ".BAK", ".OLD", ".LOG", ".PYC", ".PYX", ".DOX"}
    _, ext = os.path.splitext(pth_up)
    if ext in BACKUP_IGNORE_EXT: return True
    parts = path_up.replace("/", "\\").split("\\")
    if any(p in GLOBAL_EXCLUDE_DIRS for p in parts): return True
    return False
```
### ⚡ [Zeus] `diskdiag/cli/commands.py`
- **Complexity:** 18 | **Status:** stable
- **Functions:** cli, scan, analyze, optimize, find, cleanup, pip_check, audit, pip_purge, vacuum, optimize_db, dups, prune
```python
import os, sys; _b = os.path.join(os.getcwd(), ".doxoade", "vulcan", "bootstrap.py")
if os.path.exists(_b):
    import importlib.util as _u; _s = _u.spec_from_file_location("_vb", _b)
    _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); _m.ignite(__file__, globals())
import click
from pathlib import Path
from utils.doxcolors import Fore, Style
from utils.error_handler import handle_cli_error
from utils.error_info import handle_error
from diskdiag.analysis.disk_analysis import _format_size
SYS_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB = str(SYS_ROOT / "data" / "db" / "files.db")
DEFAULT_IDX = str(SYS_ROOT / "data" / "vulcan_idx")
@click.group()
def cli(): pass
@cli.command()
@click.argument("path")
@click.option("--db", default=DEFAULT_DB, show_default=True) 
@click.option("--prune", is_flag=True, help="Remove do banco arquivos que não existem mais no disco.")
def scan(pth, db, prune):
    from diskdiag.core.indexer import run_indexer, prune_database
    os.makedirs(os.path.dirname(db), exist_ok=True)
    run_indexer(pth, db)
    if prune: prune_database(db, root_filter=pth)
@cli.command()
@click.argument("path", required=False)
@click.option("--db", default=DEFAULT_DB, show_default=True)
@click.option("--past", "-p", is_flag=True)
@click.option("--extension", "-e", is_flag=True)
def analyze(pth, db, past, extension):
    from diskdiag.analysis.disk_analysis import run_analysis
    run_analysis(db, path_filter=pth, analyze_folders=past, analyze_extensions=extension)
@cli.command()
@click.option("--db", default=DEFAULT_DB, show_default=True)
@click.option("--out", default=DEFAULT_IDX, show_default=True)
def optimize(db, out):
    from diskdiag.core.vulcan_index import compress_db_to_vulcan
    os.makedirs(out, exist_ok=True)
    compress_db_to_vulcan(db, out)
@cli.command()
@click.argument("query")
@click.option("--db", default=DEFAULT_DB)
def find(qry, db):
    import sqlite3
    import time
    from diskdiag.core.storage import search_files, _format_size
    conn = sqlite3.connect(db)
    t0 = time.perf_counter()
    results = search_files(conn, qry)
    dur = (time.perf_counter() - t0) * 1000
    click.echo(f"\n--- RESULTADOS DA BUSCA ('{query}') [{dur:.2f}ms] ---")
    if not results:
        click.echo("[-] Nada encontrado.")
        return
    for pth, sz in results: click.echo(f"  {_format_size(size):>10} | {path}")
@cli.command()
@click.option("--db", default="data/db/files.db")
@click.option("--dry-run/--force", default=True, help="Por padrão apenas simula. Use --force para deletar.")
def cleanup(db, dry_run):
    try:
        from diskdiag.core.cleaner import run_safe_cleanup
        run_safe_cleanup(db, dry_run=dry_run)
    except Exception as e: handle_cli_error(e)
@cli.command()
def pip_check():
    try:
        from diskdiag.core.pip_cleaner import scan_pip_junk
        junk, tot = scan_pip_junk()
        if not junk:
            click.secho("[OK] Seu pip global está limpo.", fg="green")
            return
        click.echo("\n" + "="*70)
        click.echo(f"{'LOCALIZAÇÃO DO LIXO PIP':<55} | {'TAMANHO'}")
        click.echo("-" * 70)
        for pth, sz in sorted(junk, key=lambda x: x[1], reverse=True): click.echo(f"{path:<55} | {_format_size(size):>10}")
        click.echo("="*70)
        click.secho(f"TOTAL RECUPERÁVEL NO PIP: {_format_size(total)}", bold=True)
    except Exception as e: handle_error(e, ctx1="pip-check", debug=True)
@cli.command()
def audit():
    from diskdiag.core.pkg_auditor import audit_global_packages
    from diskdiag.core.system_bloat import audit_appdata_bloat
    click.secho("\n--- PEGADA DE DISCO: PACOTES PYTHON GLOBAIS ---", fg="cyan", bold=True)
    pkgs = audit_global_packages()
    if not pkgs: click.echo("Nenhum pacote pesado (>1MB) encontrado no global.")
    for nm, sz in pkgs[:15]: click.echo(f"  {_format_size(size):>10} | {name}")
    click.secho("\n--- PEGADA DE DISCO: CACHES DE APLICATIVOS (AppData) ---", fg="yellow", bold=True)
    bloat = audit_appdata_bloat()
    for nm, sz in bloat[:15]: click.echo(f"  {_format_size(size):>10} | {name}")
@cli.command()
@click.option("--force", is_flag=True, help="Executa a desinstalação real.")
def pip_purge(force):
    from diskdiag.core.pip_purger import purge_global_packages
    dry_run = not force
    click.secho(f"\n[PIP-PURGE] {'SIMULANDO' if dry_run else 'EXECUTANDO'} LIMPEZA GLOBAL...", 
                fg="cyan" if dry_run else "red", bold=True)
    cnt, removed = purge_global_packages(dry_run=dry_run)
    if cnt == 0:
        click.echo("Nenhum pacote para remover.")
        return
    for pkg in removed: click.echo(f"  {'[CANDIDATO]' if dry_run else '[REMOVIDO]'} {pkg}")
    if dry_run: click.secho(f"\nTotal: {count} pacotes seriam removidos. Use --force para limpar.", fg="yellow")
    else: click.secho(f"\n[SUCESSO] {count} pacotes removidos do Python Global.", fg="green", bold=True)
@cli.command()
@click.option("--db", default=DEFAULT_DB)
def vacuum(db):
    from diskdiag.core.db_optimizer import compress_database_paths
    import os
    sz_before = os.path.getsize(db) / 1024
    compress_database_paths(db)
    import sqlite3
    conn = sqlite3.connect(db)
    conn.execute("VACUUM")
    conn.close()
    sz_after = os.path.getsize(db) / 1024
    click.echo(f"Economia: {size_before:.2f}KB -> {size_after:.2f}KB")
@cli.command()
@click.option("--db", default=DEFAULT_DB)
def optimize_db(db):
    import os
    import sqlite3
    from diskdiag.core import vulcan_dict
    from diskdiag.core.compression_presets import WINDOWS_STANDARD_DICT
    if not os.path.exists(db):
        click.secho(f"✘ Erro: Banco {db} não encontrado.", fg="red")
        return
    sz_before = os.path.getsize(db)
    click.echo(f"[*] Iniciando compressão Vulcan em: {os.path.basename(db)}")
    click.echo(f"[*] Tamanho atual: {size_before / (1024*1024):.2f} MB")
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    rows = cursor.execute("SELECT id, path FROM files WHERE path NOT LIKE 'V!%'").fetchall()
    click.echo(f"[*] Processando {len(rows)} entradas...")
    cnt = 0
    with click.progressbar(rows, lbl="Comprimindo") as bar:
        for file_id, pth in bar:
            if len(pth) > 30:
                comp = "V!" + vulcan_dict.compress_with_dict(pth, WINDOWS_STANDARD_DICT)
                cursor.execute("UPDATE files SET path = ? WHERE id = ?", (comp, file_id))
                cnt += 1
    conn.commit()
    click.echo("[*] Executando VACUUM para reconstruir o banco...")
    conn.execute("VACUUM")
    conn.close()
    sz_after = os.path.getsize(db)
    reduction = (1 - (sz_after / sz_before)) * 100
    click.secho(f"\n✅ Otimização concluída!", fg="green", bold=True)
    click.echo(f"   Entradas afetadas : {count}")
    click.echo(f"   Tamanho final     : {size_after / (1024*1024):.2f} MB")
    click.secho(f"   Economia de disco : {reduction:.2f}%", fg="cyan", bold=True)
@cli.command()
@click.option("--min-size", default=100, help="Tamanho mínimo em KB.")
@click.option("--db", default=DEFAULT_DB)
def dups(min_size, db):
    import sqlite3
    import time
    from diskdiag.core.storage import find_duplicates, _format_size
    conn = sqlite3.connect(db)
    t0 = time.perf_counter()
    clones_map = find_duplicates(conn, min_size)
    dur = (time.perf_counter() - t0) * 1000
    click.echo(f"[*] Escaneamento de assinaturas concluído em {dur:.2f}ms")
    if not clones_map:
        click.secho("✅ Nenhum clone detectado com este perfil.", fg="green")
        return
    for sig, paths in clones_map.items():
        sz = int(sig.split('_')[0])
        click.echo(f"\n{Fore.RED}SINAL DE DUPLICATA: {_format_size(size)}{Style.RESET_ALL}")
        for p in paths: click.echo(f"  • {p}")
@cli.command()
@click.option("--db", default=DEFAULT_DB, show_default=True)
def prune(db):
    from diskdiag.core.indexer import prune_database
    prune_database(db, root_filter=None)
```
### ⚡ [Hades] `diskdiag/core/cleaner.py`
- **Complexity:** 15 | **Status:** stable
- **Functions:** is_safe, run_safe_cleanup, run_cleanup
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations
```python
# diskdiag/core/cleaner.py
import sys
import os
import time
from pathlib import Path
from diskdiag.analysis.heuristics import should_exclude_from_backup
# --- INJEÇÃO DE PATH VULCAN ---
prj_rt = str(Path(__file__).parents[2])
if prj_rt not in sys.path:
    sys.path.insert(0, prj_rt)
# ------------------------------
from engine.native.cleaner_helper import vulcan_batch_delete
from diskdiag.analysis.disk_analysis import _format_size
def is_safe(pth):
    # Se o arquivo deve ser excluído de operações de backup/preservação (é lixo)
    # Então, no contexto do CLEANER, ele é "safe" (seguro) para deletar.
    # Mas cuidado: aqui a lógica inverte. 
    pth_up = path.upper()
    # Proteção absoluta: Nunca mexer no banco do próprio sistema
    if "FILES.DB" in pth_up or "VULCAN_IDX" in pth_up:
        return False
    # Se estiver em Windows ou Program Files, NÃO é seguro deletar
    if any(zone in pth_up for zone in ["C:\\WINDOWS", "PROGRAM FILES"]):
        return False
    return True
def run_safe_cleanup(db_path, dry_run=True):
    import sqlite3
    from utils.vulcan_build import ensure_native_engine
    ensure_native_engine("vulcan_cleaner.dll")
    conn = sqlite3.connect(db_path)
    # Raw string r""" resolve o SyntaxWarning: invalid escape sequence '\T'
    query = r"""
    SELECT id, pth, sz FROM files 
    WHERE pth LIKE '%\$RECYCLE.BIN\%' 
       OR pth LIKE '%__pycache__%'
       OR ext IN ('.tmp', '.log', '.bak')
    """
    candidates = conn.execute(query).fetchall()
    valid_paths = []
    total_size = 0
    for _, path, size in candidates:
        if is_safe(path):
            valid_paths.append(path)
            total_size += size
    if not valid_paths:
        print("[INFO] Nenhum arquivo seguro para limpeza foi encontrado.")
        return
    if dry_run:
        # F-string corrigida (f"...") para o título
        print("\n" + "="*75)
        print(f"{f'MOSTRANDO PRIMEIROS 20 DE {len(valid_paths)} CANDIDATOS':^75}")
        print("="*75)
        for p in valid_paths:
            print(f"  [CANDIDATO] | {p}")
        print("...")
        print("="*75)
        print(f"RESUMO: {len(valid_paths)} arquivos | TOTAL: {_format_size(total_size)}")
        print(f"[AVISO] Modo Simulação. Use --force para disparar a limpeza assíncrona em C.")
    else:
        # ALTA PERFORMANCE: Sem prints dentro do processamento
        print(f"[VULCAN] Iniciando Batch Shredder em C para {len(valid_paths)} arquivos...")
        start_t = time.perf_counter()
        # Chama a DLL compilada (Parallel Threaded Delete)
        deleted_count = vulcan_batch_delete(valid_paths)
        end_t = time.perf_counter()
        print("\n" + "="*75)
        print(f"{'LIMPEZA NATIVA CONCLUÍDA':^75}")
        print("="*75)
        print(f"  Arquivos removidos:    {deleted_count}")
        print(f"  Espaço total liberado: {_format_size(total_size)}")
        print(f"  Tempo de execução:     {end_t - start_t:.4f}s")
        print("="*75)
    if not dry_run:
        print(f"[VULCAN] Executando e Sincronizando...")
        # 1. Chama o C e recebe quais caminhos foram apagados
        # (cleaner_helper deve ser ajustado para retornar a lista de sucessos)
        deleted_paths = vulcan_batch_delete_with_feedback(valid_paths)
        # 2. Auto-Sync: Remove do SQLite apenas o que foi apagado de verdade
        if deleted_paths:
            conn.executemany("DELETE FROM files WHERE path = ?", [(p,) for p in deleted_paths])
            conn.commit()
            print(f"[SYNC] {len(deleted_paths)} registros removidos do banco local.")
def run_cleanup(db_path, dump=True):
    import sqlite3
    conn = sqlite3.connect(db_path)
    print(f"[CLEANUP] Analisando candidatos a remoção...")
    # Buscamos arquivos que batem com padrões de lixo conhecidos
    # E também tudo que está na Lixeira ou em pastas Temp
    query = r"""
    SELECT id, pth, sz FROM files 
    WHERE pth LIKE '%$RECYCLE.BIN%' 
       OR pth LIKE r'%\Temp\%'
       OR ext IN ('.tmp', '.log', '.pyc', '.bak')
    """
    candidates = conn.execute(query).fetchall()
    total_trash_size = 0
    count = 0
    if dump:
        print("\n" + "="*70)
        print(f"{'DUMP DE LIMPEZA - ARQUIVOS IDENTIFICADOS':^70}")
        print("="*70)
        print(f"  {'TAMANHO':>10} | {'CAMINHO'}")
        print(f"  {'-'*10} | {'-'*55}")
    for _, path, size in candidates:
        # Validação extra via heurística
        cat = classify_file(path, size)
        if cat in ("junk", "heavy") or "$RECYCLE.BIN" in path.upper() or "\\TEMP\\" in path.upper():
            if dump:
                print(f"  {_format_size(sz):>10} | {pth}")
            total_trash_size += size
            count += 1
    print("="*70)
    print(f"[SUMÁRIO]")
    print(f"  Arquivos encontrados: {cnt}")
    print(f"  Espaço recuperável:  {_format_size(tot_trash_sz)}")
    print("="*70)
    if dump:
        print("\n[DICA] Para apagar de verdade, precisaremos implementar a flag --force.")
        print("Por enquanto, o Doxoade Vulcan recomenda apenas o --dump para segurança.")
```
### ⚡ [Poseidon] `diskdiag/core/compression_presets.py`
- **Complexity:** 0 | **Status:** stable
```python
# -*- coding: utf-8 -*-
from . import vulcan_dict
VULCAN_LEXICON = [
    "C:\\Windows\\", "System32", "Program Files", "AppData\\Local\\", "AppData\\Roaming\\", 
    "Microsoft\\", "WinSxS\\", "amd64_", "servicingstack_", "drivers", "utils", "diskdiag", 
    "core", "cli", "bloatbreaker", "doxbackup", "venv", ".py", ".dll", ".exe", ".sys", 
    ".log", ".bak", ".tmp", ".json", "google", "chrome", "users", "common"
]
WINDOWS_STANDARD_DICT = vulcan_dict.train_dictionary(VULCAN_LEXICON)
```
### ⚡ [Hades] `diskdiag/core/db_optimizer.py`
- **Complexity:** 3 | **Status:** stable
- **Functions:** compress_database_paths, decompress_path
```python
import sqlite3
from diskdiag.core import vulcan_dict
from pathlib import Path
WINDOWS_PATH_DICT = vulcan_dict.train_dictionary([
    "C:\\Windows\\System32\\",
    "C:\\Program Files\\",
    "C:\\Users\\",
    "AppData\\Local\\",
    ".exe", ".dll", ".sys", ".tmp"
])
def compress_database_paths(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    print("[VULCAN] Iniciando compressão de caminhos no banco...")
    files = cursor.execute("SELECT id, path FROM files").fetchall()
    updated_cnt = 0
    for file_id, raw_path in files:
        if len(raw_path) > 20:
            compressed = vulcan_dict.compress_with_dict(raw_path, WINDOWS_PATH_DICT)
            cursor.execute("UPDATE files SET path = ? WHERE id = ?", (f"[V!]{compressed}", file_id))
            updated_cnt += 1
    conn.commit()
    conn.close()
    print(f"[SUCESSO] {updated_count} caminhos otimizados com Vulcan Dictionary.")
def decompress_path(compressed_path):
    if compressed_path.startswith("[V!]"):
        pure_data = compressed_path.replace("[V!]", "")
        return vulcan_dict.decompress_with_dict(pure_data, WINDOWS_PATH_DICT)
    return compressed_path
```
### ⚡ [Hades] `diskdiag/core/indexer.py`
- **Complexity:** 15 | **Status:** stable
- **Functions:** run_indexer, prune_database
```python
import os
import time
from collections import deque
from utils.path_utils import normalize_path, get_extension
from utils.file_utils import safe_stat
from diskdiag.core.storage import init_db, insert_files
def run_indexer(root_path, db_path):
    root_path = normalize_path(root_path)
    conn = init_db(db_path)
    print(f"[INFO] Iniciando varredura em: {root_path}")
    stk = deque([root_path])
    bch = []
    tot = 0
    while stk:
        curr = stack.pop()
        try:
            with os.scandir(curr) as it:
                for ent in it:
                    if entry.is_dir(follow_symlinks=False): stack.append(entry.path)
                    elif entry.is_file(follow_symlinks=False):
                        stat = safe_stat(entry.path)
                        if stat:
                            batch.append((entry.path, stat.st_size, stat.st_mtime, get_extension(entry.path)))
                            tot += 1
                    if len(bch) >= 1000:
                        insert_files(conn, bch)
                        bch = []
        except PermissionError: continue
    if bch: insert_files(conn, bch)
    print(f"[SUCESSO] {total} arquivos indexados.")
def prune_database(db_path, root_filter=None):
    import sqlite3
    from diskdiag.core.storage import get_real_path
    conn = sqlite3.connect(db_path)
    cursor = conn.execute("SELECT id, path FROM files")
    rows = cursor.fetchall()
    ids_to_del = []
    checked = 0
    print(f"[SYNC] Iniciando auditoria de integridade em {len(rows)} registros...")
    for row_id, raw_path in rows:
        real_pth = get_real_path(raw_path)
        if not real_pth:
            ids_to_delete.append(row_id)
            continue
        if root_filter:
            if not os.path.abspath(real_pth).startswith(os.path.abspath(root_filter)): continue
        if not os.path.exists(real_pth): ids_to_delete.append(row_id)
        checked += 1
        if checked % 5000 == 0: print(f"  [SYNC] Verificados {checked} registros...")
    if ids_to_del:
        for i in range(0, len(ids_to_del), 1000):
            bch = ids_to_del[i:i+1000]
            conn.executemany("DELETE FROM files WHERE id = ?", [(i,) for i in bch])
        conn.commit()
        print(f"[SUCESSO] {len(ids_to_delete)} registros fantasmas removidos do banco.")
    else: print("[INFO] Nenhum registro fantasma encontrado. Banco está limpo.")
    conn.close()
```
### ⚡ [Dionísio] `diskdiag/core/pip_cleaner.py`
- **Complexity:** 18 | **Status:** stable
- **Functions:** get_pip_targets, scan_pip_junk
```python
import os
import sys
from pathlib import Path
from utils.error_info import handle_error
def get_pip_targets():
    targets = set()
    roaming = os.environ.get('APPDATA')
    if roaming:
        python_roaming = Path(roaming) / "Python"
        if python_roaming.exists():
            for ver_dir in python_roaming.glob("Python*"):
                sp = ver_dir / "site-packages"
                if sp.exists(): targets.add(str(sp))
    lcl = os.environ.get('LOCALAPPDATA')
    if lcl:
        pip_cch = Path(lcl) / "pip" / "cache"
        if pip_cache.exists(): targets.add(str(pip_cch))
        programs_python = Path(lcl) / "Programs" / "Python"
        if programs_python.exists():
            for py_install in programs_python.glob("Python*"):
                sp = py_install / "Lib" / "site-packages"
                if sp.exists(): targets.add(str(sp))
    glb_sp = Path(sys.base_prefix) / "Lib" / "site-packages"
    if global_sp.exists(): targets.add(str(glb_sp))
    return list(targets)
def scan_pip_junk():
    targets = get_pip_targets()
    junk_list = []
    tot_sz = 0
    cur_venv = sys.prefix
    for base_pth in targets:
        if cur_venv in base_pth: continue
        p = Path(base_pth)
        if not p.exists(): continue
        try:
            is_cch = "pip" in str(p).lower()
            entries = p.rglob('*') if is_cch else p.iterdir()
            for ent in entries:
                nm = entry.name.lower()
                is_junk = False
                if name.startswith('~') or nm == "__pycache__": is_junk = True
                elif entry.suffix == ".whl" or "pip-req-build-" in nm: is_junk = True
                if is_junk and entry.exists():
                    try:
                        if entry.is_file(): sz = entry.stat().st_size
                        else:
                            sz = sum(f.stat().st_size for f in entry.rglob('*') if f.is_file())
                        junk_list.append((str(ent), sz))
                        tot_sz += sz
                    except Exception as e:
                        import sys as _dox_sys, os as _dox_os
                        exc_obj, exc_tb = _dox_sys.exc_info() 
                        f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                        ln_n = exc_tb.tb_lineno
                        print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: scan_pip_junk\033[0m")
                        print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
        except Exception as e: handle_error(e, ctx1=f"pip_scan:{p.name}", silent=True)
    return junk_list, tot_sz
```
### ⚡ [Dionísio] `diskdiag/core/pip_purger.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** purge_global_packages
```python
import subprocess
import sys
from utils.error_info import handle_error
PROTECTED_PACKAGES = {
    "pip", "setuptools", "wheel", "sysutils", 
    "psutil", "click", "colorama", "doxoade",
    "ocsys",
}
def purge_global_packages(dry_run=True):
    try:
        base_exe = sys.base_prefix + "\\python.exe"
        out = subprocess.check_output([base_exe, "-m", "pip", "list", "--format=freeze"], text=True)
        to_rmv = []
        for ln in output.splitlines():
            nm = line.split("==")[0].lower()
            if nm not in PROTECTED_PACKAGES: to_remove.append(nm)
        if not to_rmv: return 0, []
        if not dry_run:
            cmd = [base_exe, "-m", "pip", "uninstall", "-y"] + to_rmv
            subprocess.run(cmd, capture_output=True)
        return len(to_rmv), to_rmv
    except Exception as e:
        handle_error(e, ctx1="pip_purger.purge")
        return 0, []
```
### ⚡ [Anúbis] `diskdiag/core/pkg_auditor.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** audit_global_packages
```python
import os
import sys
from pathlib import Path
from diskdiag.analysis.disk_analysis import _format_size
def audit_global_packages():
    glb_sp = Path(sys.base_prefix) / "Lib" / "site-packages"
    if not global_sp.exists(): return []
    pkg_stats = []
    for ent in global_sp.iterdir():
        if entry.is_dir() and not entry.name.endswith(('.dist-info', '.egg-info')):
            try:
                sz = sum(f.stat().st_size for f in entry.rglob('*') if f.is_file())
                if sz > 1024 * 1024: 
                    pkg_stats.append((entry.name, sz))
            except Exception as e:
                import sys as _dox_sys, os as _dox_os
                exc_obj, exc_tb = _dox_sys.exc_info() 
                f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                ln_n = exc_tb.tb_lineno
                print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: audit_global_packages\033[0m")
                print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
                continue
    return sorted(pkg_stats, key=lambda x: x[1], reverse=True)
```
### ⚡ [Dionísio] `diskdiag/core/scanner.py`
- **Complexity:** 0 | **Status:** stable
### ⚡ [Dionísio] `diskdiag/core/scanner_utils.py`
- **Complexity:** 0 | **Status:** stable
### ⚡ [Hades] `diskdiag/core/storage.py`
- **Complexity:** 13 | **Status:** stable
- **Functions:** init_db, get_real_path, insert_files, search_files_turbo, search_files, get_top_files, get_all_files, get_extension_usage, _format_size, find_duplicates
```python
# -*- coding: utf-8 -*-
import sqlite3
import os
import array
import ctypes
from pathlib import Path
from . import vulcan_dict, vulcan_bitmap
from .compression_presets import WINDOWS_STANDARD_DICT
VLS_DLL = Path(__file__).resolve().parents[2] / "doxoade" / "tools" / "vulcan" / "native" / "vls_scanner.dll"
def init_db(db_path):
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path BLOB UNIQUE, 
            size INTEGER,
            mtime REAL,
            ext TEXT,
            bitmap INTEGER DEFAULT 0
        )
    """)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_bitmap ON files(bitmap)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_ext ON files(ext)")
    return conn
def get_real_path(stored_data):
    if not stored_data: return ""
    raw_bytes = bytes(stored_data)
    if raw_bytes.startswith(b"V!"): return vulcan_dict.decompress_from_binary(raw_bytes[2:], WINDOWS_STANDARD_DICT)
    try: return raw_bytes.decode('utf-8', errors='ignore')
    except: return str(stored_data)
def insert_files(conn, bch):
    processed = []
    for pth, sz, mtime, ext in bch:
        bmap = vulcan_bitmap.generate_bitmap(pth)
        if len(pth) > 30:
            comp = b"V!" + vulcan_dict.compress_to_binary(pth, WINDOWS_STANDARD_DICT)
            processed.append((comp, sz, mtime, ext, bmap))
        else: processed.append((path.encode('utf-8'), sz, mtime, ext, bmap))
    conn.executemany("INSERT OR IGNORE INTO files (path, size, mtime, ext, bitmap) VALUES (?,?,?,?,?)", processed)
    conn.commit()
def search_files_turbo(conn, query_text, limit=30):
    mask, is_mappable = vulcan_bitmap.get_query_mask(query_text)
    if is_mappable and VLS_DLL.exists():
        cursor = conn.execute("SELECT bitmap FROM files")
        bitmap_stm = array.array('Q', [row[0] for row in cursor])
        tot = len(bitmap_stm)
        res_buf = array.array('i', [0] * tot) 
        lib = ctypes.CDLL(str(VLS_DLL))
        match_cnt = lib.vls_filter_bitmaps(
            ctypes.cast(bitmap_stream.buffer_info()[0], ctypes.POINTER(ctypes.c_uint64)),
            ctypes.cast(res_buffer.buffer_info()[0], ctypes.POINTER(ctypes.c_int32)),
            tot,
            mask
        )
        ids = res_buf[:match_cnt][:limit]
        if not ids: return []
        placeholders = ",".join(["?"] * len(ids))
        rows = conn.execute(f"SELECT path, size FROM files WHERE id IN ({placeholders})", ids).fetchall()
        return [(get_real_path(r[0]), r[1]) for r in rows]
def search_files(conn, query_text, limit=30):
    mask, is_mappable = vulcan_bitmap.get_query_mask(query_text)
    if is_mappable:
        sql = "SELECT path, size FROM files WHERE (bitmap & ?) == ? ORDER BY size DESC LIMIT ?"
        params = (mask, mask, limit)
    else:
        sql = "SELECT path, size FROM files WHERE CAST(path AS TEXT) LIKE ? ORDER BY size DESC LIMIT ?"
        params = (f"%{query_text}%", limit)
    rows = conn.execute(sql, params).fetchall()
    return [(get_real_path(r[0]), r[1]) for r in rows]
def get_top_files(conn, limit=20):
    rows = conn.execute("SELECT path, size FROM files ORDER BY size DESC LIMIT ?", (limit,)).fetchall()
    return [(get_real_path(r[0]), r[1]) for r in rows]
def get_all_files(conn):
    cursor = conn.execute("SELECT path, size FROM files")
    for row in cursor: yield (get_real_path(row[0]), row[1])
def get_extension_usage(conn, path_filter=None): return conn.execute("SELECT ext, SUM(size) as total FROM files GROUP BY ext ORDER BY total DESC").fetchall()
def _format_size(sz):
    if sz is None: return "0 B"
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if sz < 1024: return f"{size:.2f} {unit}"
        sz /= 1024
    return f"{size:.2f} PB"
def find_duplicates(conn, min_size_kb=50):
    qry = """
        SELECT path, size, bitmap FROM files 
        WHERE size > ? AND (size, bitmap) IN (
            SELECT size, bitmap FROM files 
            GROUP BY size, bitmap HAVING COUNT(*) > 1
        )
        ORDER BY size DESC
    """
    min_bytes = min_size_kb * 1024
    rows = conn.execute(qry, (min_bytes,)).fetchall()
    clones = {}
    for pth, sz, bmap in rows:
        sig = f"{size}_{bmap}"
        if sig not in clones: clones[sig] = []
        clones[sig].append(get_real_path(pth))
    return clones
```
### ⚡ [Dionísio] `diskdiag/core/system_bloat.py`
- **Complexity:** 7 | **Status:** stable
- **Functions:** audit_appdata_bloat
```python
import os
from pathlib import Path
def audit_appdata_bloat(limit=15):
    lcl = os.environ.get('LOCALAPPDATA')
    roaming = os.environ.get('APPDATA')
    heavy_folders = []
    for base in [lcl, roaming]:
        if not base: continue
        p = Path(base)
        for ent in p.iterdir():
            if entry.is_dir():
                try:
                    sz = sum(f.stat().st_size for f in entry.iterdir() if f.is_file())
                    for sub in ["Cache", "Local Storage", "Code Cache"]:
                        sub_p = ent / sub
                        if sub_p.exists(): sz += sum(f.stat().st_size for f in sub_p.rglob('*') if f.is_file())
                    if sz > 10 * 1024 * 1024: 
                        heavy_folders.append((entry.name, sz))
                except Exception as e:
                    import sys as _dox_sys, os as _dox_os
                    exc_obj, exc_tb = _dox_sys.exc_info() 
                    f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                    ln_n = exc_tb.tb_lineno
                    print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: audit_appdata_bloat\033[0m")
                    print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
                    continue
    return sorted(heavy_folders, key=lambda x: x[1], reverse=True)[:limit]
```
### ⚡ [Anúbis] `diskdiag/core/tokenizer.py`
- **Complexity:** 0 | **Status:** stable
- **Functions:** tokenize_path
```python
import re
def tokenize_path(pth):
    pth = path.lower()
    tokens = re.split(r'[\\/._ \-]', pth)
    return [t for t in tokens if len(t) > 1]
```
### ⚡ [Dionísio] `diskdiag/core/vulcan_bitmap.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** generate_bitmap, get_query_mask
```python
# -*- coding: utf-8 -*-
BITMAP_TERMS = [
    "windows", "system32", "program files", "appdata", "local", "roaming",
    "microsoft", "temp", "drivers", "winsxs", "users", "common", "cache",
    "utils", "diskdiag", "core", "cli", "bloatbreaker", "doxbackup", 
    ".py", ".dll", ".exe", ".sys", ".log", ".bak", ".tmp", ".json"
]
def generate_bitmap(pth: str) -> int:
    pth_low = path.lower()
    bitmap = 0
    for i, term in enumerate(BITMAP_TERMS):
        if term in pth_low: bitmap |= (1 << i)
    return bitmap
def get_query_mask(query_str: str) -> tuple:
    qry_low = query_str.lower()
    mask = 0
    for i, term in enumerate(BITMAP_TERMS):
        if term in qry_low: mask |= (1 << i)
    return mask, (mask > 0)
```
### ⚡ [Dionísio] `diskdiag/core/vulcan_dict.py`
- **Complexity:** 1 | **Status:** stable
- **Functions:** train_dictionary, compress_to_binary, decompress_from_binary
```python
# -*- coding: utf-8 -*-
import zlib
def train_dictionary(corpus_list):
    if not corpus_list: return b""
    unified = b" ".join(s.encode('utf-8', errors='ignore') for s in corpus_list)
    return unified[:4000]
def compress_to_binary(dat, dictionary):
    co = zlib.compressobj(level=9, method=zlib.DEFLATED, wbits=-15, zdict=dictionary)
    return co.compress(data.encode('utf-8', errors='ignore')) + co.flush()
def decompress_from_binary(compressed_bytes, dictionary):
    try:
        do = zlib.decompressobj(wbits=-15, zdict=dictionary)
        return do.decompress(compressed_bytes).decode('utf-8', errors='ignore')
    except Exception as e: return f"[VULCAN_FAIL: {str(e)[:10]}]"
```
### ⚡ [Hades] `diskdiag/core/vulcan_index.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** compress_db_to_vulcan
```python
from pathlib import Path
import sqlite3
import sys
import os
prj_rt = str(Path(__file__).parents[2])
if prj_rt not in sys.path: sys.path.insert(0, prj_rt)
from diskdiag.core.storage import get_all_files, init_db
from diskdiag.core.storage import init_db
from diskdiag.core.tokenizer import tokenize_path
from engine.tools.inverted_index import InvertedIndexBuilder
def compress_db_to_vulcan(sqlite_db_path, output_dir):
    conn = init_db(sqlite_db_path)
    bld = InvertedIndexBuilder()
    term_to_id = {}
    nxt_term_id = 0
    print(f"[VULCAN] Lendo registros do SQLite...")
    files = conn.execute("SELECT id, path, size FROM files").fetchall()
    for doc_id, pth, sz in files:
        tokens = tokenize_path(pth)
        tok_ids = []
        for t in tokens:
            if t not in term_to_id:
                term_to_id[t] = nxt_term_id
                nxt_term_id += 1
            token_ids.append(term_to_id[t])
        builder.add_document(doc_id, tok_ids)
    print(f"[VULCAN] Gerando arquivos binários em {output_dir}...")
    dest = Path(output_dir)
    builder.write(dest)
    import json
    with open(dest / "terms.json", "w") as f: json.dump(term_to_id, f)
    print(f"[SUCESSO] Índice Vulcan gerado. Termos únicos: {next_term_id}")
```
### ⚡ [Hades] `diskdiag/core/vulcan_search.py`
- **Complexity:** 6 | **Status:** stable
- **Functions:** run_vulcan_find
```python
import json
import sqlite3
import sys
import os
from pathlib import Path
prj_rt = str(Path(__file__).parents[2])
if prj_rt not in sys.path: sys.path.insert(0, prj_rt)
from diskdiag.core.tokenizer import tokenize_path
from engine.tools.inverted_index import InvertedIndexSearcher
from diskdiag.analysis.disk_analysis import _format_size
def run_vulcan_find(query_str, index_dir, sqlite_db, limit=15):
    idx_pth = Path(index_dir)
    terms_pth = idx_pth / "terms.json"
    if not terms_path.exists():
        print("[ERRO] Índice não encontrado. Rode 'sysutils disk optimize' primeiro.")
        return
    with open(terms_pth, "r") as f: term_to_id = json.load(f)
    qry_tokens = tokenize_path(query_str)
    tok_ids = [term_to_id[t] for t in qry_tokens if t in term_to_id]
    if not tok_ids:
        print(f"[INFO] Nenhum arquivo encontrado para: {query_str}")
        return
    print(f"[VULCAN] Pesquisando binários por: {query_tokens}...")
    with InvertedIndexSearcher(idx_pth) as searcher:
        results = searcher.search_bm25(tok_ids, limit=limit)
    if not results:
        print("[INFO] Nada encontrado no índice binário.")
        return
    doc_ids = [r["doc_id"] for r in results]
    conn = sqlite3.connect(sqlite_db)
    placeholders = ",".join(["?"] * len(doc_ids))
    pth = {row[0]: (row[1], row[2]) for row in conn.execute(
        f"SELECT id, path, size FROM files WHERE id IN ({placeholders})", doc_ids
    ).fetchall()}
    print("\n" + "="*60)
    print(f"{'RESULTADOS DA BUSCA VULCAN':^60}")
    print("="*60)
    print(f"  {'SCORE':<8} | {'TAMANHO':>10} | {'CAMINHO'}")
    print(f"  {'-'*8} | {'-'*10} | {'-'*35}")
    for r in results:
        doc_id = r["doc_id"]
        if doc_id in pth:
            pth, sz = pth[doc_id]
            print(f"  {r['score']:<8.2f} | {_format_size(size):>10} | {path}")
    print("="*60)
```
### ⚡ [Dionísio] `diskdiag/envieronment/windows/drives.py`
- **Complexity:** 0 | **Status:** stable
### ⚡ [Dionísio] `utils/aegis_core.py`
- **Complexity:** 8 | **Status:** stable
- **Functions:** nexus_eval, nexus_exec, _validate_dynamic_payload
```python
import os
import logging
from typing import Any, Dict
NEXUS_FORBIDDEN = {
    '__import__', 'os.system', 'os.popen', 'subprocess', 
    'shutil', 'getattr', 'setattr', 'delattr', '__subclasses__',
    '__globals__', '__builtins__'
}
def nexus_eval(expression: str, globals_dict: Dict = None, locals_dict: Dict = None) -> Any:
    _validate_dynamic_payload(expression, "EVAL")
    if globals_dict is None: globals_dict = {"__builtins__": {}}
    elif "__builtins__" not in globals_dict:
        import builtins as _builtins_mod
        globals_dict["__builtins__"] = _builtins_mod.__dict__
    return eval(expression, globals_dict, locals_dict) 
def nexus_exec(src: Any, globals_dict: Dict = None, locals_dict: Dict = None):
    if isinstance(src, str): _validate_dynamic_payload(src, "EXEC")
    if globals_dict is None: globals_dict = {"__builtins__": {}}
    elif "__builtins__" not in globals_dict:
        import builtins as _builtins_mod
        globals_dict["__builtins__"] = _builtins_mod.__dict__
    return exec(src, globals_dict, locals_dict) 
def _validate_dynamic_payload(payload: str, mode: str):
    if os.environ.get('DOXOADE_AUTHORIZED_RUN') == '1': return
    pyl_cln = payload.replace(" ", "").replace("\t", "").lower()
    for forbidden in NEXUS_FORBIDDEN:
        if forbidden.lower() in pyl_cln:
            logging.warning(f"Aegis Breach Attempt: {mode} payload contém {forbidden}")
            raise PermissionError(
                f"AEGIS SHIELD: Bloqueio de {mode}. Termo proibido detectado: {forbidden}"
            )
```
### ⚡ [Zeus] `utils/core_database.py`
- **Complexity:** 12 | **Status:** stable
- **Functions:** get_db_connection, _m_v1_v3_core, _m_v4_v9_incidents, _m_v10_v14_genesis, _m_v15_chronos, _m_v19_payloads, _m_v20_nexus_vault, _m_v21_operational_logs, _m_v22_moduloid_acervo, _m_v23_hades_optimization_and_lexicon, _m_v24_lexicon_expansion, _m_v132_lexicon_expansion, _m_v134_incident_schema_repair, _apply_incremental_patches, _log_execution, init_db, get_db_stats, optimize_database, get_db_path, start_persistence_worker, get_active_db_path, _resolve_db_logic, _validate_dynamic_payload, alexandria_write
```python
# -*- coding: utf-8 -*-
import click
import zlib
import json
import time
import sys
import os
from pathlib import Path
import sqlite3 as real_sqlite3
from . import nexus_db as sqlite3  
from .core_locator import CORE_ROOT, GLOBAL_DATA_DIR, GLOBAL_DB_FILE
from .error_info             import formated_traceback
from .alexandria.engine      import alexandria_write
from .telemetry import chief_heartbeat
from .filesystem             import _find_project_root
DOXOADE_INSTALL_DIR = Path(__file__).resolve().parents[1]
current_exec = os.environ.get("DOXOADE_PROJECT_ROOT", os.getcwd())
TARGET_ROOT = Path(_find_project_root(current_exec))
PROJECT_ROOT = Path(__file__).resolve().parents[1] 
BASE_DIR = Path(__file__).resolve().parent
PACKAGE_ROOT = Path(__file__).resolve().parent
DOXOADE_GLOBAL_DIR = Path.home() / ".doxoade"
DB_DIR = GLOBAL_DATA_DIR
DB_FILE = GLOBAL_DB_FILE
DB_VERSION = 134
_CACHED_DB_PATH = None
_LOG_QUEUE = None
if os.environ.get("VULCAN_VERBOSE") == "1":
    click.echo(f"[DB-TRACE] 📡 Beacon travou o DB Global em: {DB_FILE}")
    click.echo(f"[DB-TRACE] 🏭 Core Root detectado em: {CORE_ROOT}")
def get_db_connection():
    if not DB_FILE.parent.exists(): DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    from . import nexus_db as sqlite3
    import inspect
    try:
        stk = inspect.stack()
        clr_pth = stk[1].filename if len(stk) > 1 else "unknown"
        clr_nm = os.path.basename(clr_pth)
    except Exception: clr_nm = "internal"
    db_verbose = os.environ.get("DOXOADE_DATABASE_VERBOSE") == "1"
    quiet_boot = os.environ.get("DOXOADE_QUIET_BOOT") == "1"
    if db_verbose and not quiet_boot:
        print(f"\x1b[90m[DB-TRACE] Conexão aberta por: {caller_name}\x1b[0m")
        print(f"\x1b[90m[HADES:CONNECT] {DB_FILE}\x1b[0m")
    t0 = time.perf_counter()
    conn = sqlite3.connect(str(DB_FILE), check_same_thread=False, timeout=30.0)
    try:
        from .telemetry import chief_heartbeat
        chief_heartbeat("HADES", "DB_CONNECTION_OPEN", {"path": str(DB_FILE), "by": clr_nm})
    except Exception: pass
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA cache_size=-4000")
    if os.environ.get("DOXOADE_HORUS_ACTIVE") == "1": conn.execute("PRAGMA synchronous=FULL")
    else: conn.execute("PRAGMA synchronous=NORMAL")
    conn.row_factory = sqlite3.Row
    return conn
def _m_v1_v3_core(cursor):
    cursor.execute('\n    CREATE TABLE IF NOT EXISTS events (\n        id INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT NOT NULL, doxoade_version TEXT,\n        command TEXT NOT NULL, project_path TEXT NOT NULL, execution_time_ms REAL, status TEXT\n    );')
    cursor.execute('\n    CREATE TABLE IF NOT EXISTS findings (\n        id INTEGER PRIMARY KEY AUTOINCREMENT, event_id INTEGER NOT NULL, severity TEXT NOT NULL,\n        message TEXT NOT NULL, details TEXT, file TEXT, line INTEGER, finding_hash TEXT,\n        category TEXT, FOREIGN KEY (event_id) REFERENCES events (id)\n    );')
    cursor.execute('\n    CREATE TABLE IF NOT EXISTS solutions (\n        id INTEGER PRIMARY KEY AUTOINCREMENT, finding_hash TEXT NOT NULL UNIQUE,\n        stable_content TEXT NOT NULL, commit_hash TEXT NOT NULL, project_path TEXT NOT NULL,\n        timestamp TEXT NOT NULL, file_path TEXT NOT NULL, message TEXT, error_line INTEGER\n    );')
def _m_v4_v9_incidents(cursor): cursor.execute("\n    CREATE TABLE IF NOT EXISTS open_incidents (\n        finding_hash TEXT PRIMARY KEY, file_path TEXT NOT NULL,\n        commit_hash TEXT NOT NULL, timestamp TEXT NOT NULL,\n        project_path TEXT NOT NULL DEFAULT '', message TEXT NOT NULL DEFAULT '',\n        line INTEGER, category TEXT\n    );")
def _m_v10_v14_genesis(cursor): cursor.execute("\n    CREATE TABLE IF NOT EXISTS solution_templates (\n        id INTEGER PRIMARY KEY AUTOINCREMENT,\n        problem_pattern TEXT NOT NULL UNIQUE,\n        solution_template TEXT NOT NULL,\n        category TEXT NOT NULL,\n        confidence INTEGER DEFAULT 1,\n        created_at TEXT NOT NULL,\n        type TEXT DEFAULT 'HARDCODED',\n        diff_pattern TEXT\n    );")
def _m_v15_chronos(cursor):
    cursor.execute('\n    CREATE TABLE IF NOT EXISTS command_history (\n        id INTEGER PRIMARY KEY AUTOINCREMENT, session_uuid TEXT NOT NULL,\n        timestamp TEXT NOT NULL, command_name TEXT NOT NULL,\n        full_command_line TEXT NOT NULL, working_dir TEXT NOT NULL,\n        exit_code INTEGER, duration_ms REAL, cpu_percent REAL DEFAULT 0,\n        peak_memory_mb REAL DEFAULT 0, io_read_mb REAL DEFAULT 0,\n        io_write_mb REAL DEFAULT 0, profile_data TEXT, system_info TEXT,\n        line_profile_data TEXT\n    );')
    cursor.execute('\n    CREATE TABLE IF NOT EXISTS file_audit (\n        id INTEGER PRIMARY KEY AUTOINCREMENT, command_id INTEGER NOT NULL,\n        file_path TEXT NOT NULL, operation_type TEXT NOT NULL,\n        diff_content TEXT, backup_path TEXT,\n        FOREIGN KEY (command_id) REFERENCES command_history (id)\n    );')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_cmd_hist_ts ON command_history(timestamp);')
def _m_v19_payloads(cursor):
    try: cursor.execute('ALTER TABLE command_history ADD COLUMN compressed_payload BLOB;')
    except Exception as e:
        import sys as _dox_sys, os as _dox_os
        from traceback import print_tb as exc_trace
        exc_obj, exc_tb = _dox_sys.exc_info()
        f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        ln_n = exc_tb.tb_lineno
        exc_trace(exc_tb)
        print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: _m_v19_payloads\033[0m")
        print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
def _m_v20_nexus_vault(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vault_config (
            key TEXT PRIMARY KEY,
            value TEXT,
            salt TEXT
        );
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vault_session (
            id INTEGER PRIMARY KEY,
            unlocked_until TEXT, -- Timestamp de expiração
            session_key TEXT
        );
    ''')
def _m_v21_operational_logs(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS operational_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            subsystem TEXT NOT NULL,
            action TEXT NOT NULL,
            data TEXT,
            pid INTEGER
        );
    ''')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_op_logs_ts ON operational_logs(timestamp);')
def _m_v22_moduloid_acervo(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS moduloid_acervo (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            category TEXT,
            filename TEXT,
            docstring TEXT,
            capabilities TEXT, -- JSON com lista de funções extraídas
            version INTEGER DEFAULT 1,
            last_updated DATETIME,
            origin_project TEXT
        );
    ''')
def _m_v23_hades_optimization_and_lexicon(cursor):
    click.secho("⚒️  [HADES] Injetando Motores de Performance e Acervo...", fg='cyan')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_findings_hash ON findings(finding_hash);')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_findings_event ON findings(event_id);')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_events_path ON events(project_path);')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS knowledge_lexicon (
            finding_hash TEXT PRIMARY KEY,
            message TEXT NOT NULL,
            category TEXT,
            first_seen TEXT,
            last_seen TEXT,
            occurrence_count INTEGER DEFAULT 1,
            solution_id INTEGER,
            tags TEXT,
            FOREIGN KEY (solution_id) REFERENCES solutions(id)
        );
    ''')
    cursor.execute('ANALYZE;')
def _m_v24_lexicon_expansion(cursor):
    try:
        cursor.execute('ALTER TABLE knowledge_lexicon ADD COLUMN snippet_broken TEXT;')
        cursor.execute('ALTER TABLE knowledge_lexicon ADD COLUMN snippet_fixed TEXT;')
        cursor.execute('ALTER TABLE knowledge_lexicon ADD COLUMN diff_patch TEXT;')
    except Exception as e: print(e)
def _m_v132_lexicon_expansion(cursor):
    click.secho("💎 [HADES] Expandindo Córtex de Conhecimento...", fg='cyan')
    cols = [
        ('knowledge_lexicon', 'snippet_broken', 'TEXT'),
        ('knowledge_lexicon', 'snippet_fixed', 'TEXT'),
        ('knowledge_lexicon', 'diff_patch', 'TEXT')
    ]
    for table, col, col_type in cols:
        try: cursor.execute(f'ALTER TABLE {table} ADD COLUMN {col} {col_type};')
        except sqlite3.OperationalError: pass
def _m_v134_incident_schema_repair(cursor):
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_incidents_hash ON open_incidents(finding_hash);')
def _apply_incremental_patches(cursor, cur_ver):
    alterations = [(2, 'ALTER TABLE findings ADD COLUMN category TEXT;'), (6, "ALTER TABLE solutions ADD COLUMN message TEXT NOT NULL DEFAULT '';"), (12, 'ALTER TABLE open_incidents ADD COLUMN category TEXT;')]
    for ver, sql in alterations:
        if cur_ver < ver:
            try: cursor.execute(sql)
            except sqlite3.OperationalError: pass
def _log_execution(command_name, pth, results, arguments, execution_time_ms, exit_code=0):
    start_persistence_worker()
    from datetime import datetime, timezone
    import uuid
    pyl = {
        "input": {
            "cwd": os.path.abspath(pth),
            "args": arguments,
            "full_argv": sys.argv
        },
        "output": {
            "findings": results.get('findings', []), 
            "summary": results.get('summary', {})
        }
    }
    json_bytes = json.dumps(pyl).encode('utf-8')
    compressed = zlib.compress(json_bytes, level=6)
    _ts = datetime.now(timezone.utc).isoformat()
    ses = uuid.uuid4().hex
    qry = '''
        INSERT INTO command_history 
        (session_uuid, timestamp, command_name, full_command_line, working_dir, exit_code, duration_ms, compressed_payload)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    '''
    _params = (
        ses, _ts, command_name, " ".join(sys.argv), 
        os.path.abspath(pth), exit_code, execution_time_ms, compressed
    )
    _LOG_QUEUE.put((qry, _params))
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("CREATE TABLE IF NOT EXISTS schema_version (version INTEGER PRIMARY KEY)")
        cursor.execute("SELECT version FROM schema_version")
        row = cursor.fetchone()
        if not row:
            cur_ver = 0
            cursor.execute("INSERT INTO schema_version (version) VALUES (0)")
            _m_v1_v3_core(cursor)
            _m_v4_v9_incidents(cursor)
            _m_v10_v14_genesis(cursor)
            _m_v15_chronos(cursor)
            _m_v19_payloads(cursor)
            _m_v20_nexus_vault(cursor)
            _m_v21_operational_logs(cursor)
            _m_v22_moduloid_acervo(cursor)
            _m_v23_hades_optimization_and_lexicon(cursor)
            _m_v24_lexicon_expansion(cursor)
            _m_v132_lexicon_expansion(cursor)
            _m_v134_incident_schema_repair(cursor)
            cursor.execute("UPDATE schema_version SET version = 134")
            conn.commit()
            cur_ver = 134
        else:
            cur_ver = row[0]
        _apply_incremental_patches(cursor, cur_ver)
        conn.commit()
    except Exception as e:
        from .error_info import formated_traceback
        formated_traceback(e, "erro no database - init_db")
    finally: conn.close()
def get_db_stats():
    conn = get_db_connection()
    stats = {}
    try:
        stats['integrity'] = alexandria_write("PRAGMA integrity_check").fetchone()[0]
        stats['page_count'] = alexandria_write("PRAGMA page_count").fetchone()[0]
        stats['page_size'] = alexandria_write("PRAGMA page_size").fetchone()[0]
        stats['freelist_count'] = alexandria_write("PRAGMA freelist_count").fetchone()[0]
        stats['size_mb'] = round((stats['page_count'] * stats['page_size']) / (1024 * 1024), 2)
        stats['bloat_pct'] = round((stats['freelist_count'] / stats['page_count']) * 100, 2) if stats['page_count'] > 0 else 0
        tables = ['events', 'findings', 'command_history', 'knowledge_lexicon']
        stats['counts'] = {}
        for t in tables:
            try: stats['counts'][t] = alexandria_write(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
            except Exception as e:
                import sys as _dox_sys, os as _dox_os
                from traceback import print_tb as exc_trace
                exc_obj, exc_tb = _dox_sys.exc_info()
                f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                ln_n = exc_tb.tb_lineno
                exc_trace(exc_tb)
                print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: get_db_stats\033[0m")
                print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
    finally:
        if conn: conn.close()
    return stats
def optimize_database():
    conn = get_db_connection()
    try:
        click.secho("🧹 [HADES] Iniciando compactação e recalibração...", fg='cyan')
        alexandria_write("VACUUM")
        alexandria_write("ANALYZE")
        return True
    except Exception as e:
        click.echo(f"Erro na otimização: {e}")
        return False
    finally: conn.close()
def get_db_path(): return GLOBAL_DB_FILE
def start_persistence_worker():
    from .tools.db_utils import start_persistence_worker as start_real
    start_real()
def get_active_db_path(): return GLOBAL_DB_FILE
def _resolve_db_logic(): return GLOBAL_DB_FILE
def _validate_dynamic_payload(payload: str, mode: str):
    if os.environ.get('DOXOADE_AUTHORIZED_RUN') == '1': return 
    pyl_cln = payload.replace(" ", "").replace("\t", "").lower()
def alexandria_write(qry, params=()):
    from .alexandria.engine import alexandria
    q = query.strip().upper()
    if q.startswith(('SELECT', 'PRAGMA', 'EXPLAIN')):
        from doxoade.core_database import get_db_connection
        conn = get_db_connection()
        try: return conn.execute(qry, params)
        finally: pass  
    alexandria.enqueue(qry, params)
DB_FILE = get_active_db_path()
```
### ⚡ [Hades] `utils/db_utils.py`
- **Complexity:** 21 | **Status:** stable
- **Functions:** _db_worker, start_persistence_worker, stop_persistence_worker, _log_execution, _update_open_incidents, encrypt_payload, _hades_worker, async_db_exec, chief_heartbeat, check_alexandria_compliance
```python
import threading
import queue
import os
import hashlib
from pathlib import Path
from doxoade.core_database import get_db_connection
from .git import _get_git_commit_hash 
_LOG_QUEUE = queue.Queue()
_WORKER_THREAD = None
_HADES_QUEUE = queue.Queue(maxsize=1000)
_STOP_EVENT = threading.Event()
def _db_worker():
    from doxoade.core_database import get_db_connection
    import time
    time.sleep(0.5) 
    conn = get_db_connection()
    try: conn.execute("SELECT 1 FROM events LIMIT 1")
    except Exception:
        conn.close()
        return
    conn.execute("PRAGMA busy_timeout = 10000") 
    cursor = conn.cursor()
    bch_buf = []
    while not _STOP_EVENT.is_set() or not _LOG_QUEUE.empty():
        try:
            itm = _LOG_QUEUE.get(timeout=0.5)
            if itm is None: break
            batch_buffer.append(itm)
            if len(bch_buf) >= 50:
                for qry, params in bch_buf: cursor.execute(qry, params)
                conn.commit()
                bch_buf = []
        except queue.Empty:
            if bch_buf:
                for qry, params in bch_buf: cursor.execute(qry, params)
                conn.commit()
                bch_buf = []
            continue
    if bch_buf:
        for qry, params in bch_buf: cursor.execute(qry, params)
        conn.commit()
    conn.close()
def start_persistence_worker():
    global _WORKER_THREAD
    if _WORKER_THREAD is None or not _WORKER_THREAD.is_alive():
        _STOP_EVENT.clear()
        _WORKER_THREAD = threading.Thread(target=_db_worker, daemon=True)
        _WORKER_THREAD.start()
def stop_persistence_worker():
    global _WORKER_THREAD
    if _WORKER_THREAD:
        _STOP_EVENT.set()
        _LOG_QUEUE.put(None)
        _WORKER_THREAD.join(timeout=3.0)
        _WORKER_THREAD = None
def _log_execution(command_name, pth, results, arguments, execution_time_ms, exit_code=0, payload=None):
    start_persistence_worker() 
    from datetime import datetime, timezone
    import json
    import uuid
    import sys
    _ts = datetime.now(timezone.utc).isoformat()
    _p_abs = os.path.abspath(pth)
    ses = uuid.uuid4().hex
    ful_cmd = "doxoade " + " ".join(sys.argv[1:])
    qry_events = '''
        INSERT INTO events (timestamp, doxoade_version, command, project_path, execution_time_ms, status)
        VALUES (?, ?, ?, ?, ?, ?)
    '''
    _params_events = (_ts, "85.2", command_name, _p_abs, execution_time_ms, "completed")
    qry_hist = '''
        INSERT INTO command_history 
        (session_uuid, timestamp, command_name, full_command_line, working_dir, 
         exit_code, duration_ms, system_info, compressed_payload)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    '''
    _sys_info = json.dumps({"args": arguments, "summary": results.get('summary', {})})
    _params_hist = (ses, _ts, command_name, ful_cmd, _p_abs, exit_code, execution_time_ms, _sys_info, payload)
    _LOG_QUEUE.put((qry_events, _params_events))
    _LOG_QUEUE.put((qry_hist, _params_hist))
def _update_open_incidents(findings, project_path):
    if not isinstance(findings, list): return
    from doxoade.core_database import get_db_connection
    conn = get_db_connection()
    cursor = conn.cursor()
    prj_pth_abs = os.path.abspath(project_path)
    cur_git_hash = _get_git_commit_hash(prj_pth_abs) or "local"
    cur_hashes = [f.get('finding_hash') for f in findings if isinstance(f, dict) and f.get('finding_hash')]
    if cur_hashes:
        placeholders = ', '.join(['?'] * len(cur_hashes))
        cursor.execute(f'DELETE FROM open_incidents WHERE project_path = ? AND finding_hash NOT IN ({placeholders})', (prj_pth_abs, *cur_hashes))
    else: cursor.execute('DELETE FROM open_incidents WHERE project_path = ?', (prj_pth_abs,))
    from datetime import datetime, timezone
    for f in findings:
        if not isinstance(f, dict) or not f.get('finding_hash'): continue
        cursor.execute('''
            INSERT OR REPLACE INTO open_incidents 
            (finding_hash, file_path, line, message, severity, category, project_path, timestamp, commit_hash)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            f['finding_hash'], f.get('file'), f.get('line'), 
            f.get('message'), f.get('severity'), f.get('category'), 
            prj_pth_abs, datetime.now(timezone.utc).isoformat(),
            cur_git_hash
        ))
    conn.commit()
    conn.close()
def encrypt_payload(data_bytes, password):
    key = hashlib.sha256(password.encode()).digest()
    return bytes([b ^ key[i % len(key)] for i, b in enumerate(data_bytes)])
def _hades_worker():
    while not _STOP_EVENT.is_set():
        try:
            bch = []
            try:
                while len(bch) < 50:
                    itm = _HADES_QUEUE.get(timeout=1.0)
                    if itm is None: break
                    batch.append(itm)
            except queue.Empty: pass
            if bch:
                conn = get_db_connection()
                for sql, params in bch: conn.execute(sql, params)
                conn.commit()
                conn.close()
        except Exception: pass
threading.Thread(target=_hades_worker, daemon=True).start()
def async_db_exec(sql, params=()):
    try: _HADES_QUEUE.put_nowait((sql, params))
    except queue.Full:
        conn = get_db_connection()
        conn.execute(sql, params)
        conn.commit()
        conn.close()
def chief_heartbeat(subsystem: str, action: str, details: dict):
    import json, os
    from datetime import datetime
    from doxoade.core_database import get_db_connection
    pyl = json.dumps(details, ensure_ascii=False)
    if os.environ.get('DOXOADE_HORUS_ACTIVE') == '1' or subsystem == 'HORUS':
        try:
            conn = get_db_connection()
            conn.execute('''
                INSERT INTO operational_logs (timestamp, subsystem, action, data, pid)
                VALUES (?, ?, ?, ?, ?)
            ''', (datetime.now().isoformat(), subsystem.upper(), action.upper(), pyl, os.getpid()))
            conn.commit()
            conn.close()
            return
        except Exception as e:
            import logging as _dox_log
            _dox_log.error(f"[INFRA] chief_heartbeat: {e}")
    from .db_utils import _LOG_QUEUE 
    qry = 'INSERT INTO operational_logs (timestamp, subsystem, action, data, pid) VALUES (?, ?, ?, ?, ?)'
    _params = (datetime.now().isoformat(), subsystem.upper(), action.upper(), pyl, os.getpid())
    _LOG_QUEUE.put((qry, _params))
def check_alexandria_compliance(fl_pth: Path):
    if is_violating_policy(fl_pth):
        alexandria_refactor(fl_pth, dry_run=False)
```
### ⚡ [Anúbis] `utils/doxcolors.py`
- **Complexity:** 53 | **Status:** stable
- **Functions:** _get_console_info, _force_reset, _ansi_enabled, rgb, hex_to_ansi, safe_print, init, __new__, __new__, gradient_text, decode_effect, pulse, play_animation, apply_tags, load_animation, loader, __init__, step, finish, __init__, update, __init__, _animate, _cleanup_display, start, stop, print, __enter__, __exit__
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations
```python
# -*- coding: utf-8 -*-
import os
import sys
import builtins
import time
import threading
import atexit
import ctypes
import ctypes.wintypes
class _COORD(ctypes.Structure): _fields_ = [("X", ctypes.wintypes.SHORT), ("Y", ctypes.wintypes.SHORT)]
class _SMALL_RECT(ctypes.Structure):
    _fields_ = [
        ("Left", ctypes.wintypes.SHORT), ("Top", ctypes.wintypes.SHORT),
        ("Right", ctypes.wintypes.SHORT), ("Bottom", ctypes.wintypes.SHORT),
    ]
class _CONSOLE_SCREEN_BUFFER_INFO(ctypes.Structure):
    _fields_ = [
        ("dwSize", _COORD),
        ("dwCursorPosition", _COORD),
        ("wAttributes", ctypes.wintypes.WORD),
        ("srWindow", _SMALL_RECT),
        ("dwMaximumWindowSize", _COORD),
    ]
def _get_console_info():
    if os.name != 'nt': return -1, -1
    try:
        handle = ctypes.windll.kernel32.GetStdHandle(-11)
        csbi = _CONSOLE_SCREEN_BUFFER_INFO()
        ctypes.windll.kernel32.GetConsoleScreenBufferInfo(handle, ctypes.byref(csbi))
        return csbi.dwCursorPosition.Y, csbi.srWindow.Top
    except Exception: return -1, -1
def _force_reset():
    try:
        if os.name == 'nt': os.system('')
        sys.stdout.write('\033[0m')
        sys.stdout.flush()
        sys.stderr.write('\033[0m')
        sys.stderr.flush()
    except KeyboardInterrupt: print("KeyboardInterrupt")
class AnsiCode(str):
    __slots__ = ()
    def __new__(cls, code: str):
        try:
            if not ANSI_ENABLED: return str.__new__(cls, '')
            return str.__new__(cls, f'\x1b[{code}m')
        except Exception:
            return str.__new__(cls, '')
def _ansi_enabled():
    if os.name != 'nt': return sys.stdout.isatty()
    return sys.stdout.isatty() or 'ANSICON' in os.environ or 'WT_SESSION' in os.environ or (os.environ.get('TERM_PROGRAM') == 'vscode')
ANSI_ENABLED = sys.stdout.isatty() if hasattr(sys.stdout, 'isatty') else False
if os.name == 'nt' and ANSI_ENABLED:
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_ulong()
        kernel32.GetConsoleMode(handle, ctypes.byref(mode))
        kernel32.SetConsoleMode(handle, mode.value | 4)
    except Exception: pass
class AnsiCode(str):
    __slots__ = ()
    def __new__(cls, code: str):
        if not ANSI_ENABLED: return str.__new__(cls, '')
        return str.__new__(cls, f'\x1b[{code}m')
class Back: 
    BLACK   = AnsiCode('40')
    BLUE    = AnsiCode('44')
    CYAN    = AnsiCode('46')
    GREEN   = AnsiCode('42')
    MAGENTA = AnsiCode('45')
    RED     = AnsiCode('41')
    RESET   = AnsiCode('49')
    WHITE   = AnsiCode('47')
    YELLOW  = AnsiCode('43')
class Fore:
    BLACK   = AnsiCode('30')
    BLUE    = AnsiCode('34')
    CYAN    = AnsiCode('36')
    DIM     = AnsiCode('2') 
    GREEN   = AnsiCode('32')
    MAGENTA = AnsiCode('35')
    RED     = AnsiCode('31')
    RESET   = AnsiCode('0')
    WHITE   = AnsiCode('37')
    YELLOW  = AnsiCode('33')
    LIGHTBLUE_EX    = AnsiCode('94')
    LIGHTCYAN_EX    = AnsiCode('96')
    LIGHTBLACK_EX   = AnsiCode('90')
    LIGHTRED_EX   = AnsiCode('91')
    LIGHTGREEN_EX   = AnsiCode('92')
    LIGHTYELLOW_EX  = AnsiCode('93')
    LIGHTMAGENTA_EX = AnsiCode('95')
    LIGHTWHITE_EX   = AnsiCode('97')
    ORANGE      = AnsiCode('38;2;255;100;0')   
    LIGHTYELLOW = AnsiCode('38;2;255;255;100')   
    EMERALD     = AnsiCode('38;2;38;188;95')   
    GREY        = AnsiCode('38;2;100;100;100')   
    PRIMARY     = AnsiCode('38;2;0;108;255')   
    SUCCESS     = AnsiCode('38;2;38;188;95')   
    ERROR       = AnsiCode('38;2;255;103;0')   
    WARNING     = AnsiCode('38;2;232;170;0')   
    STABLE      = AnsiCode('38;2;176;176;176') 
    VOLATILE    = AnsiCode('38;2;255;0;255')   
    XYZ          = AnsiCode('38;2;255;155;0')   
class Style:
    DIM = AnsiCode('2'); NORMAL = AnsiCode('22'); BRIGHT = AnsiCode('1')
    RESET_ALL = AnsiCode('0'); BLINK = AnsiCode('5'); ITALIC = AnsiCode('3')
    HIDDEN = AnsiCode('?25l'); SHOW = AnsiCode('?25h') 
def rgb(r, g, b): return AnsiCode(f'38;2;{r};{g};{b}')
def hex_to_ansi(hex_code: str):
    h = hex_code.lstrip('#')
    return rgb(*(int(h[i:i+2], 16) for i in (0, 2, 4)))
class NexusUI:
    @staticmethod
    def gradient_text(text, start_hex="#006CFF", end_hex="#26BC5F"):
        if not ANSI_ENABLED: return text
        h1, h2 = start_hex.lstrip('#'), end_hex.lstrip('#')
        r1, g1, b1 = (int(h1[i:i+2], 16) for i in (0, 2, 4))
        r2, g2, b2 = (int(h2[i:i+2], 16) for i in (0, 2, 4))
        res = ""
        steps = len(text)
        for i, char in enumerate(text):
            r = int(r1 + (r2 - r1) * (i / max(1, steps-1)))
            g = int(g1 + (g2 - g1) * (i / max(1, steps-1)))
            b = int(b1 + (b2 - b1) * (i / max(1, steps-1)))
            res += f"\x1b[38;2;{r};{g};{b}m{char}"
        return res + "\x1b[0m"
    @staticmethod
    def decode_effect(target_text, duration=1.0):
        import string
        import random
        chars = string.ascii_letters + string.digits + "!@#$%^&*"
        str_time = time.time()
        while time.time() - str_time < duration:
            cur = "".join(random.choice(chars) for _ in range(len(target_text)))
            sys.stdout.write(f"\r{Fore.PRIMARY}{current}{Style.RESET_ALL}")
            sys.stdout.flush()
            time.sleep(0.05)
        sys.stdout.write(f"\r{NexusUI.gradient_text(target_text)}\n")
    @staticmethod
    def pulse(text, hex_color="#FF00FF", speed=1.0):
        pass 
    @staticmethod
    def play_animation(frames, interval=0.1, loops=2):
        if not ANSI_ENABLED: return
        sys.stdout.write("\x1b[?25l") 
        try:
            for loop in range(loops):
                for frm in frames:
                    lines = frame.strip('\n').split('\n')
                    num_lines = len(lines)
                    for ln in lines:
                        sys.stdout.write("\r\x1b[2K" + ln + "\n")
                    sys.stdout.flush()
                    time.sleep(interval)
                    sys.stdout.write(f"\x1b[{num_lines}A")
            sys.stdout.write(f"\x1b[{num_lines}B\n")
        finally:
            sys.stdout.write("\x1b[?25h") 
            sys.stdout.flush()
    @staticmethod
    def apply_tags(text: str) -> str:
        if not text or not isinstance(text, str): return ""
        try:
            return rendered_text
        except Exception:
            return text
    @staticmethod
    def load_animation(fl_pth, separator="===FRAME==="):
        try:
            with open(fl_pth, 'r', encoding='utf-8') as f: cnt = f.read()
            cnt = NexusUI.apply_tags(cnt)
            import re
            raw_parts = re.split(re.escape(separator), cnt)
            return [p.strip('\r\n') for p in raw_parts if p.strip()]
        except Exception as e:
            import logging as _dox_log
            _dox_log.error(f"[INFRA] load_animation: {e}")
            return []
    @staticmethod
    def ldr(fl_pth, interval=0.1, debug=False, ping_pong=False, clr=""):
        frames = NexusUI.load_animation(fl_pth)
        return AsyncAnimation(frames, interval, debug=debug, ping_pong=ping_pong, base_color=clr)
class Spinner:
    frames = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    def __init__(self, msg="Processando"):
        self.message = msg
        self.idx = 0
    def stp(self):
        frm = self.frames[self.idx % len(self.frames)]
        sys.stdout.write(f"\r{Fore.CYAN}{frame}{Fore.RESET} {self.message}...")
        sys.stdout.flush()
        self.idx += 1
    def finish(self, success=True):
        symbol = f"{Fore.SUCCESS}✔" if success else f"{Fore.ERROR}✘"
        sys.stdout.write(f"\r{symbol}{Fore.RESET} {self.message} Finalizado.\n")
class ProgressBar:
    def __init__(self, tot, lbl="Progresso", width=30):
        self.total = tot
        self.label = lbl
        self.width = width
    def update(self, cur):
        perc = min(100, int((cur / self.total) * 100))
        filled = int((self.width * cur) // self.total)
        bar = "█" * filled + "░" * (self.width - filled)
        clr = Fore.SUCCESS if perc == 100 else Fore.PRIMARY
        sys.stdout.write(f"\r{self.label} {color}[{bar}] {perc}%{Fore.RESET}")
        sys.stdout.flush()
class AsyncAnimation:
    def __init__(self, frames, interval=0.1, debug=False, ping_pong=False, base_color=""):
        import shutil
        self.interval = interval
        self.running = threading.Event()
        self.lock = threading.Lock()
        self.ping_pong = ping_pong
        self.debug = debug
        self.base_color = base_color
        self.canvas_height = 0
        self.atomic_frames = [] 
        self._force_redraw = True
        self.last_draw_y = -1
        if frames:
            term_wid = shutil.get_terminal_size().columns
            cleaned_frames = []
            for f in frames:
                lines = f.split('\n')
                while lines and not lines[-1].strip(): lines.pop()
                if lines:  
                    cleaned_frames.append('\n'.join(lines))
            if not cleaned_frames: return
            self.canvas_height = max(len(f.split('\n')) for f in cleaned_frames)
            for f in cleaned_frames:
                lines = f.split('\n')
                while len(lines) < self.canvas_height: lines.append("")
                frm_buf = ""
                for i, ln in enumerate(lines):
                    cln_ln = line.rstrip()
                    sfe_ln = cln_ln[:term_wid - 15]
                    prefix = f"\x1b[90m{i+1:02} |\x1b[0m " if self.debug else ""
                    frm_buf += f"\r{prefix}{self.base_color}{safe_line}\x1b[0m\x1b[K"
                    if i < self.canvas_height - 1: frm_buf += "\n"
                self.atomic_frames.append(frm_buf)
    def _animate(self):
        if hasattr(sys, '_doxoade_current_tracer'): sys.settrace(sys._doxoade_current_tracer)
        sys.stdout.write("\x1b[?25l")
        sys.stdout.flush()
        idx = 0
        stp = 1
        cnt = len(self.atomic_frames)
        while self.running.is_set():
            frm = self.atomic_frames[idx]
            t_str = time.perf_counter()
            try:
                with self.lock:
                    current_y, window_top = _get_console_info()
                    should_clr_old = False
                    should_move_up = False
                    if self.last_draw_y != -1 and not self._force_redraw:
                        if self.last_draw_y >= window_top:
                            exp_cursor_y = self.last_draw_y + self.canvas_height
                            if current_y == exp_cursor_y: should_move_up = True
                            elif current_y > exp_cursor_y:
                                should_clr_old = True
                    if should_clr_old:
                        sys.stdout.write(f"\x1b[{self.last_draw_y + 1};1H")
                        for _ in range(self.canvas_height):
                            sys.stdout.write("\x1b[2K\x1b[B")
                        sys.stdout.write(f"\x1b[{current_y + 1};1H")
                    elif should_move_up:
                        sys.stdout.write(f"\x1b[{self.canvas_height - 1}A\r")
                    elif self._force_redraw or self.last_draw_y == -1: sys.stdout.write("\r")
                    sys.stdout.write(frm)
                    sys.stdout.flush()
                    if self._force_redraw or self.last_draw_y == -1 or should_clr_old or not should_move_up: self.last_draw_y = current_y
                    self._force_redraw = False
            except Exception as e:
                import logging as _dox_log
                _dox_log.error(f"[INFRA] _animate: {e}")
                break
            if self.ping_pong and cnt > 1:
                idx += stp
                if idx >= cnt - 1 or idx <= 0: stp *= -1
            else: idx = (idx + 1) % cnt
            t_elapsed = time.perf_counter() - t_str
            time.sleep(max(0, self.interval - t_elapsed))
        self._cleanup_display()
    def _cleanup_display(self):
        with self.lock:
            try:
                current_y, window_top = _get_console_info()
                if self.last_draw_y != -1 and self.last_draw_y >= window_top:
                    sys.stdout.write(f"\x1b[{self.last_draw_y + 1};1H")
                    for _ in range(self.canvas_height):
                        sys.stdout.write("\x1b[2K\x1b[B")
                    sys.stdout.write(f"\x1b[{self.last_draw_y + self.canvas_height + 1};1H")
                else:
                    if self.canvas_height > 0:
                        sys.stdout.write(f"\r\x1b[{self.canvas_height - 1}A")
                        for i in range(self.canvas_height):
                            sys.stdout.write("\x1b[2K")
                            if i < self.canvas_height - 1: sys.stdout.write("\n")
                        sys.stdout.write(f"\r\x1b[{self.canvas_height - 1}A")
                sys.stdout.write("\x1b[?25h")
                sys.stdout.flush()
                self.last_draw_y = -1
            except Exception as e:
                import logging as _dox_log
                _dox_log.error(f"[INFRA] _cleanup_display: {e}")
    def str(self):
        if not self.atomic_frames: return
        self.running.set()
        self._thread = threading.Thread(target=self._animate, daemon=True)
        self._thread.start()
    def stop(self):
        if self.running.is_set():
            self.running.clear()
            if self._thread and self._thread.is_alive(): self._thread.join(timeout=1.0)
    def print(self, text):
        from .doxcolors import NexusUI
        formatted = NexusUI.apply_tags(text)
        with self.lock:
            was_running = self.running.is_set()
            if was_running: self.running.clear()
            if self.canvas_height > 0:
                sys.stdout.write(f"\r\x1b[{self.canvas_height}A")
                for _ in range(self.canvas_height):
                    sys.stdout.write("\x1b[2K\n")
                sys.stdout.write(f"\r\x1b[{self.canvas_height}A")
            sys.stdout.write(f"\x1b[2K{formatted}\n")
            sys.stdout.flush()
            if was_running:
                self.running.set()
                self._force_redraw = True
    def __enter__(self):
        self.start()
        return self
    def __exit__(self, *args): self.stop()
def safe_print(*args, **kwargs):
    try:
        if ANSI_ENABLED:
            _original_print('\x1b[0m', end='')  
        _original_print(*args, **kwargs)
        if ANSI_ENABLED:
            _original_print('\x1b[0m', end='')  
    except RecursionError:
        builtins._doxoade_original_print(*args, **kwargs)
    except Exception:
        try: builtins._doxoade_original_print(*args, **kwargs)
        except: pass  
builtins.print = safe_print
class DoxColors:
    Fore = Fore; Back = Back; Style = Style; UI = NexusUI
    rgb = staticmethod(rgb); hex = staticmethod(hex_to_ansi)
    AsyncAnimation = AsyncAnimation
colors = DoxColors
def init(autoreset=True):
    if os.name == 'nt' and ANSI_ENABLED:
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            handle = kernel32.GetStdHandle(-11)
            mode = ctypes.c_ulong()
            if kernel32.GetConsoleMode(handle, ctypes.byref(mode)): kernel32.SetConsoleMode(handle, mode.value | 4)
        except Exception as e:
            pass
    if autoreset:
        atexit.register(_force_reset)
```
### ⚡ [Zeus] `utils/doxoade_bridge.py`
- **Complexity:** 3 | **Status:** stable
- **Functions:** _load_doxoade_cli, load_command, _fallback, _missing
```python
import importlib
import os
import click
_CANDIDATES = (
    ("doxoade.cli", "cli"),
    ("doxoade.cli.main", "cli"),
    ("doxoade", "cli"),
)
def _load_doxoade_cli():
    errors = []
    for module_name, attr_name in _CANDIDATES:
        try:
            mod = importlib.import_module(module_name)
            return getattr(mod, attr_name)
        except Exception as e: errors.append(f"{module_name}:{attr_name} -> {type(e).__name__}: {e}")
    @click.group()
    def _fallback():
        click.secho("[DOX BRIDGE] CLI do Doxoade não disponível.", fg="red", bold=True)
        for err in errors: click.echo(err)
    return _fallback
def load_command(nm: str):
    base_cli = _load_doxoade_cli()
    try:
        ctx = click.Context(base_cli, info_name="doxoade")
        cmd = base_cli.get_command(ctx, nm)
    except Exception: cmd = None
    if cmd is None:
        @click.command(nm=nm)
        def _missing():
            click.secho(
                f"[DOX BRIDGE] Comando '{name}' não encontrado no Doxoade.",
                fg="red",
                bold=True
            )
        return _missing
    return cmd
```
### ⚡ [Zeus] `utils/error_handler.py`
- **Complexity:** 0 | **Status:** stable
- **Functions:** handle_error, debug_trace, handle_cli_error
```python
import traceback
import logging
import sys
import click
logging.basicConfig(
    filename="diskdiag.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def handle_error(error: Exception):
    err_typ = type(error).__name__
    msg = str(error)
    print(f"[ERRO] {error_type}: {message}")
    logging.error("Erro capturado", exc_info=True)
def debug_trace(): traceback.print_exc(file=sys.stderr)
def handle_cli_error(e): click.echo(f"[ERRO] {type(e).__name__}: {e}")
```
### ⚡ [Dionísio] `utils/error_info.py`
- **Complexity:** 9 | **Status:** stable
- **Functions:** handle_error, _extract_function_signatures, validate_command_bridge, print_forensic_exception, formated_traceback
```python
def handle_error(err: Exception, ctx1: str='', silent: bool=False, debug: bool=False):
    if silent: return
    err_typ = type(err).__name__
    msg = str(err)
    prefix = '⚠️ [DOXOADE ERROR]'
    if ctx1: print(f'{prefix} ({context}) -> {err_type}: {msg}')
    else: print(f'{prefix} {err_type}: {msg}')
    from traceback import print_exc
    if debug:
        print('---- TRACEBACK ----')
        print_exc()
def _extract_function_signatures(cnt: str) -> dict:
    if not cnt: return {}
    import ast
    try:
        tr = ast.parse(cnt)
        functions = {}
        for nd in ast.walk(tr):
            if isinstance(nd, (ast.FunctionDef, ast.AsyncFunctionDef)):
                args = [arg.arg for arg in node.args.args]
                functions[node.name] = {'args': args, 'is_async': isinstance(nd, ast.AsyncFunctionDef)}
        return functions
    except SyntaxError: return {}
    except Exception as e:
        from .error_info import handle_error
        handle_error(e, ctx1='analysis._extract_function_signatures', silent=True)
        return {}
def validate_command_bridge(ctx):
    if ctx.parent and ctx.parent.command.name == 'flow':
        import os
        os.environ['PYTHONUNBUFFERED'] = '1'
def print_forensic_exception():
    import sys
    import os
    from traceback import print_tb
    exc_type, exc_obj, exc_tb = sys.exc_info()
    if not exc_tb: return
    curr_tb = exc_tb
    while curr_tb.tb_next: curr_tb = curr_tb.tb_next
    fname = os.path.split(curr_tb.tb_frame.f_code.co_filename)[1]
    ln_n = curr_tb.tb_lineno
    print("\n\x1b[41;1m 🔥 CRASH FORENSE \x1b[0m")
    print(f"\x1b[31m ■ Local : {fname}:{line_n}")
    print(f" ■ Tipo  : {exc_type.__name__}")
    print(f" ■ Valor : {str(exc_obj)}\x1b[0m")
    print("\x1b[90m--- CADEIA DE EVENTOS ---")
    print_tb(exc_tb)
    print("-------------------------\x1b[0m")
def formated_traceback(e, title="Error"):
    import sys as _sys, os as _os
    from traceback import print_tb as _print_tb
    _, exc_obj, exc_tb = _sys.exc_info()
    fname = _os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
    ln_no = exc_tb.tb_lineno
    exc_val = str(exc_obj).replace("'", "")
    print(f"\033[31m ■ {title}")
    print(f" ■ Archive: {fname} - line: {line_no}")
    print(f" ■ Exception type: {type(e).__name__}")
    print(f" ■ Exception value: {exc_val}\033[0m")
    _print_tb(exc_tb)
```
### ⚡ [Dionísio] `utils/file_utils.py`
- **Complexity:** 0 | **Status:** stable
- **Functions:** safe_stat, is_file, is_dir
```python
import os
def safe_stat(pth):
    try: return os.stat(pth)
    except (PermissionError, FileNotFoundError, OSError): return None
def is_file(pth): return os.path.isfile(pth)
def is_dir(pth): return os.path.isdir(pth)
```
### ⚡ [Dionísio] `utils/lib_optimizer.py`
- **Complexity:** 79 | **Status:** stable
- **Functions:** _worker_optimize_file, _call_name, bytes_saved, was_changed, _uses_structural_meta, optimize_file, optimize_directory, _has_scope_accessor, compact_lines_safely, __init__, _strip, visit_Module, visit_FunctionDef, visit_ClassDef, __init__, _always_false, _always_true, visit_If, visit_While, __init__, process, _collect_used_names, __init__, visit_Import, __init__, _combine, generic_visit, __init__, visit_FunctionDef, _minify, _all_names_in, _gen_name, __init__, visit_Name, visit_arg, visit_FunctionDef, visit_Lambda, __init__, _get_alias, visit_ImportFrom, visit_Import, visit_Name, __init__, _short_name_generator, get_indent, __init__, visit_Call, visit_Global, visit_Nonlocal, visit_Name, visit_Import, visit_ImportFrom
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations
```python
from __future__ import annotations
import ast
import os
import string
import itertools
import concurrent.futures
from dataclasses import dataclass
from pathlib import Path
from typing import Optional
try: _ast_unparse = ast.unparse
except AttributeError:
    try:
        import astor
        _ast_unparse = astor.to_source
    except Exception: _ast_unparse = None
@dataclass
class FileOptReport:
    pth: str
    original_bytes: int = 0
    final_bytes: int = 0
    docstrings_removed: int = 0
    dead_branches: int = 0
    imports_removed: int = 0
    locals_minified: int = 0
    skipped: bool = False
    skip_reason: str = ''
    @property
    def bytes_saved(self) -> int: return max(0, self.original_bytes - self.final_bytes)
    @property
    def was_changed(self) -> bool: return not self.skipped and self.bytes_saved > 0
_opt_thread_local = __import__('threading').local()
def _worker_optimize_file(pth: Path) -> FileOptReport:
    if not hasattr(_opt_thread_local, 'optimizer'): _opt_thread_local.optimizer = LibOptimizer()
    return _opt_thread_local.optimizer.optimize_file(pth)
class LibOptimizer:
    _SCOPE_ACCESSORS = frozenset({'locals', 'vars', 'exec', 'eval', 'globals', 'dir', 'inspect'})
    def _uses_structural_meta(self, tr: ast.AST) -> bool:
        for n in ast.walk(tr):
            if isinstance(n, ast.Attribute) and n.attr in {'_fields', '__dataclass_fields__', '__slots__'}: return True
            if isinstance(n, ast.Call):
                if isinstance(n.func, ast.Name) and n.func.id in {'namedtuple', 'dataclass'}: return True
        return False
    def optimize_file(self, pth: Path) -> FileOptReport:
        rpt = FileOptReport(pth=str(pth))
        try: src = path.read_text(encoding='utf-8', errors='ignore')
        except Exception as exc:
            report.skipped = True
            report.skip_reason = f'leitura falhou: {exc}'
            return rpt
        report.original_bytes = len(source.encode('utf-8'))
        try: tr = ast.parse(src, filename=str(pth))
        except SyntaxError as exc:
            report.skipped = True
            report.skip_reason = f'parse error: {exc}'
            return rpt
        has_scp_access = self._has_scope_accessor(tr)
        uses_structural_meta = any((isinstance(n, ast.Attribute) and n.attr == '_fields' for n in ast.walk(tr)))
        tot_mutations = 0
        try:
            ds = DocstringRemover()
            tr = ds.visit(tr)
            report.docstrings_removed = ds.count
            tot_mutations += ds.count
            db = DeadBranchEliminator()
            tr = db.visit(tr)
            report.dead_branches = db.count
            tot_mutations += db.count
            ui = UnusedImportRemover()
            tr = ui.process(tr)
            report.imports_removed = ui.count
            tot_mutations += ui.count
            if not uses_structural_meta:
                ic = ImportCombiner()
                tr = ic.visit(tr)
                tot_mutations += ic.count
            if not uses_structural_meta:
                ga = GlobalImportAliaser()
                tr = ga.visit(tr)
                tot_mutations += len(ga.import_map)
            uses_structural_meta = self._uses_structural_meta(tr)
            if not has_scp_access and (not uses_structural_meta):
                mn = LocalNameMinifier()
                tr = mn.visit(tr)
                report.locals_minified = mn.count
                tot_mutations += mn.count
            ast.fix_missing_locations(tr)
            if tot_mutations == 0:
                report.final_bytes = report.original_bytes
                return rpt
            if not _ast_unparse: raise RuntimeError('ast.unparse indisponível.')
            optimized = _ast_unparse(tr)
            optimized = self.compact_lines_safely(optimized)
            ast.parse(optimized)
            path.write_text(optimized, encoding='utf-8')
            report.final_bytes = len(optimized.encode('utf-8'))
        except Exception as exc:
            try: path.write_text(src, encoding='utf-8')
            except Exception: pass
            report.skipped = True
            report.skip_reason = f'otimização revertida: {exc}'
            report.final_bytes = report.original_bytes
        return rpt
    def optimize_directory(self, directory: Path) -> dict:
        files = sorted(directory.rglob('*.py'))
        max_workers = min(os.cpu_count() or 2, len(files)) if files else 1
        files_processed = 0
        files_optimized = 0
        files_skipped = 0
        bytes_saved = 0
        docstrings_removed = 0
        dead_branches = 0
        imports_removed = 0
        locals_minified = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {executor.submit(_worker_optimize_file, f): f for f in files}
            for future in concurrent.futures.as_completed(futures):
                try: r: FileOptReport = future.result()
                except Exception:
                    files_skipped += 1
                    files_processed += 1
                    continue
                files_processed += 1
                files_optimized += 1 if r.was_changed else 0
                files_skipped += 1 if r.skipped else 0
                bytes_saved += r.bytes_saved
                docstrings_removed += r.docstrings_removed
                dead_branches += r.dead_branches
                imports_removed += r.imports_removed
                locals_minified += r.locals_minified
        smy = {'files_processed': files_processed, 'files_optimized': files_optimized, 'files_skipped': files_skipped, 'bytes_saved': bytes_saved, 'docstrings_removed': docstrings_removed, 'dead_branches': dead_branches, 'imports_removed': imports_removed, 'locals_minified': locals_minified}
        return {**smy, 'summary': smy}
    def _has_scope_accessor(self, tr: ast.AST) -> bool:
        for nd in ast.walk(tr):
            if isinstance(nd, ast.Call):
                nm = _call_name(nd)
                if nm and nm in self._SCOPE_ACCESSORS: return True
        return False
    @staticmethod
    def compact_lines_safely(code: str) -> str:
        lines = code.split('\n')
        if not lines: return ''
        out_lines = []
        cur_ln = lines[0]
        def get_indent(s): return len(s) - len(s.lstrip())
        compound_keywords = ('if ', 'for ', 'while ', 'def ', 'class ', 'try:', 'with ', 'elif ', 'else:', 'except', 'finally:', '@', 'async ', 'match ', 'case ')
        in_multiline = False
        for i in range(1, len(lines)):
            nxt = lines[i]
            if not nxt.strip(): continue
            if nxt.count('"""') % 2 != 0 or nxt.count("'''") % 2 != 0: in_multiline = not in_multiline
            curr_indent = get_indent(cur_ln)
            nxt_indent = get_indent(nxt)
            is_compound_curr = current_line.lstrip().startswith(compound_keywords)
            is_compound_nxt = nxt.lstrip().startswith(compound_keywords)
            ends_with_colon = current_line.rstrip().endswith(':')
            has_triple = '"""' in cur_ln or "'''" in cur_ln or '"""' in nxt or ("'''" in nxt)
            if curr_indent == nxt_indent and curr_indent > 0 and (not has_triple) and (not ends_with_colon) and (not is_compound_curr) and (not is_compound_nxt) and (curr_indent <= 8): cur_ln = cur_ln + '; ' + nxt.lstrip()
            else:
                out_lines.append(cur_ln)
                cur_ln = nxt
        out_lines.append(cur_ln)
        return '\n'.join(out_lines)
class DocstringRemover(ast.NodeTransformer):
    def __init__(self): self.count = 0
    def _strip(self, nd):
        if node.body and isinstance(node.body[0], ast.Expr) and isinstance(node.body[0].value, ast.Constant) and isinstance(node.body[0].value.value, str):
            node.body.pop(0)
            self.count += 1
            if not node.body: node.body.append(ast.Pass())
        return nd
    def visit_Module(self, nd):
        self.generic_visit(nd)
        return self._strip(nd)
    def visit_FunctionDef(self, nd):
        self.generic_visit(nd)
        return self._strip(nd)
    visit_AsyncFunctionDef = visit_FunctionDef
    def visit_ClassDef(self, nd):
        self.generic_visit(nd)
        return self._strip(nd)
class DeadBranchEliminator(ast.NodeTransformer):
    def __init__(self): self.count = 0
    def _always_false(self, test): return isinstance(test, ast.Constant) and (not bool(test.value)) and (test.value is not True)
    def _always_true(self, test): return isinstance(test, ast.Constant) and bool(test.value) and (not isinstance(test.value, str))
    def visit_If(self, nd):
        self.generic_visit(nd)
        if self._always_false(node.test):
            self.count += 1
            return node.orelse if node.orelse else None
        if self._always_true(node.test):
            self.count += 1
            return node.body
        return nd
    def visit_While(self, nd):
        self.generic_visit(nd)
        if self._always_false(node.test):
            self.count += 1
            return None
        return nd
class UnusedImportRemover:
    _SIDE_EFFECT_KEEP = frozenset({'__future__', 'logging', 'warnings', 'traceback', 'atexit', 'signal', 'site', 'antigravity', 'this'})
    def __init__(self): self.count = 0
    def process(self, tr):
        used = self._collect_used_names(tr)
        transformer = _ImportTransformer(used, self._SIDE_EFFECT_KEEP)
        res = transformer.visit(tr)
        self.count = transformer.count
        return res
    @staticmethod
    def _collect_used_names(tr):
        names = set()
        for nd in ast.walk(tr):
            if isinstance(nd, ast.Name): names.add(node.id)
            elif isinstance(nd, ast.Attribute): names.add(node.attr)
            elif isinstance(nd, ast.Constant) and isinstance(node.value, str) and node.value.isidentifier(): names.add(node.value)
        return names
class _ImportTransformer(ast.NodeTransformer):
    def __init__(self, used_names, side_effects):
        self._used = used_names
        self._side_effects = side_effects
        self.count = 0
    def visit_Import(self, nd):
        kept = []
        for alias in node.names:
            rt = alias.name.split('.')[0]
            if rt in self._side_effects:
                kept.append(alias)
                continue
            bnd = alias.asname if alias.asname else alias.name
            if bound.split('.')[0] in self._used: kept.append(alias)
            else: self.count += 1
        if not kept: return None
        node.names = kept
        return nd
class ImportCombiner(ast.NodeTransformer):
    def __init__(self): self.count = 0
    def _combine(self, body):
        new_body = []
        curr_import = None
        for stmt in body:
            if not isinstance(stmt, ast.AST):
                new_body.append(stmt)
                continue
            if type(stmt) is ast.Import:
                if curr_import is None:
                    curr_import = stmt
                    new_body.append(curr_import)
                else:
                    curr_import.names.extend(stmt.names)
                    self.count += 1
            else:
                curr_import = None
                new_body.append(self.visit(stmt))
        return new_body
    def generic_visit(self, nd):
        for field, old_value in ast.iter_fields(nd):
            if isinstance(old_value, list): setattr(nd, field, self._combine(old_value))
            elif isinstance(old_value, ast.AST): setattr(nd, field, self.visit(old_value))
        return nd
class LocalNameMinifier(ast.NodeTransformer):
    _PROTECTED = frozenset({'self', 'cls', 'True', 'False', 'None', 'len', 'range', 'enumerate', 'zip', 'map', 'filter', 'sorted', 'reversed', 'sum', 'min', 'max', 'abs', 'round', 'any', 'all', 'isinstance', 'issubclass', 'type', 'id', 'hash', 'repr', 'str', 'int', 'float', 'bool', 'list', 'dict', 'set', 'tuple', 'bytes', 'bytearray', 'memoryview', 'object', 'super', 'hasattr', 'getattr', 'setattr', 'delattr', 'vars', 'dir', 'open', 'print', 'input', 'format', 'bin', 'hex', 'oct', 'chr', 'ord', 'iter', 'next', 'callable', 'Exception', 'ValueError', 'TypeError', 'KeyError', 'IndexError', 'AttributeError', 'StopIteration', 'RuntimeError', 'OSError', 'IOError', 'FileNotFoundError', 'ImportError', 'NameError', 'NotImplementedError', 'OverflowError', 'ZeroDivisionError', 'BaseException', 'GeneratorExit', 'SystemExit', 'KeyboardInterrupt'})
    def __init__(self): self.count = 0
    def visit_FunctionDef(self, nd: ast.FunctionDef) -> ast.FunctionDef:
        self.generic_visit(nd)
        self._minify(nd)
        return nd
    visit_AsyncFunctionDef = visit_FunctionDef
    def _minify(self, func: ast.FunctionDef):
        for chd in ast.walk(func):
            if chd is func: continue
            if isinstance(chd, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)): return
        protected = set(self._PROTECTED)
        for arg in func.args.args + func.args.posonlyargs + func.args.kwonlyargs: protected.add(arg.arg)
        if func.args.vararg: protected.add(func.args.vararg.arg)
        if func.args.kwarg: protected.add(func.args.kwarg.arg)
        str_refs: set[str] = set()
        for chd in ast.walk(func):
            if isinstance(chd, ast.Constant) and isinstance(child.value, str): string_refs.add(child.value)
        candidates: set[str] = set()
        for chd in ast.walk(func):
            if isinstance(chd, ast.Name) and isinstance(child.ctx, ast.Store):
                nm = child.id
                if nm not in protected and (not name.startswith('_')) and (not name.startswith('__')) and (nm not in str_refs) and (len(nm) > 2): candidates.add(nm)
        if not candidates: return
        existing_names = self._all_names_in(func)
        mapping: dict[str, str] = {}
        counter = 0
        for original in sorted(candidates):
            new = self._gen_name(counter)
            while new in existing_names or new in protected:
                counter += 1
                new = self._gen_name(counter)
            mapping[original] = new
            existing_names.add(new)
            counter += 1
        if not mapping: return
        _NameRenamer(mapping).generic_visit(func)
        self.count += len(mapping)
    @staticmethod
    def _all_names_in(func: ast.FunctionDef) -> set[str]:
        names: set[str] = set()
        for chd in ast.walk(func):
            if isinstance(chd, ast.Name): names.add(child.id)
            elif isinstance(chd, ast.arg): names.add(child.arg)
        return names
    @staticmethod
    def _gen_name(n: int) -> str:
        chars = 'abcdefghijklmnopqrstuvwxyz'
        res = ''
        n += 1
        while n > 0:
            n -= 1
            res = chars[n % 26] + res
            n //= 26
        return f'_{result}'
class _NameRenamer(ast.NodeTransformer):
    def __init__(self, mapping: dict[str, str]): self._m = mapping
    def visit_Name(self, nd: ast.Name) -> ast.Name:
        if node.id in self._m: node.id = self._m[node.id]
        return nd
    def visit_arg(self, nd: ast.arg) -> ast.arg: return nd
    def visit_FunctionDef(self, nd: ast.FunctionDef) -> ast.FunctionDef: return nd
    visit_AsyncFunctionDef = visit_FunctionDef
    def visit_Lambda(self, nd: ast.Lambda) -> ast.Lambda: return nd
class GlobalImportAliaser(ast.NodeTransformer):
    def __init__(self):
        self.import_map = {}
        self.counter = 1
    def _get_alias(self):
        alias = f'Ia{self.counter}'
        self.counter += 1
        return alias
    def visit_ImportFrom(self, nd):
        if getattr(nd, '_framework_safe', False): return nd
        for alias in node.names:
            if alias.name == '*': continue
            orig = alias.asname or alias.name
            if len(orig) > 6:
                new_alias = self._get_alias()
                alias.asname = new_alias
                self.import_map[orig] = new_alias
        return nd
    def visit_Import(self, nd):
        for alias in node.names:
            orig = alias.asname or alias.name
            if len(orig) > 6:
                new_alias = self._get_alias()
                alias.asname = new_alias
                self.import_map[orig] = new_alias
        return nd
    def visit_Name(self, nd):
        if getattr(nd, '_framework_safe', False): return nd
        if node.id in self.import_map: node.id = self.import_map[node.id]
        return nd
class SafeLocalNameMinifier(ast.NodeTransformer):
    def __init__(self):
        super().__init__()
        self._name_generator = self._short_name_generator()
        self.scope_maps = []
        self.count = 0
    def _short_name_generator(self):
        chars = string.ascii_lowercase
        yield from (f'_{c}' for c in chars)
        for len in itertools.count(2):
            for p in itertools.product(chars, repeat=len): yield f"_{''.join(p)}"
    class _VarCollector(ast.NodeVisitor):
        def __init__(self, excluded_names):
            self.local_vars = set()
            self.excluded = set(excluded_names)
            self.is_unsafe = False
            self.globals_nonlocals = set()
        def visit_Call(self, nd):
            if isinstance(node.func, ast.Name) and node.func.id in {'locals', 'vars', 'eval', 'exec'}: self.is_unsafe = True
            self.generic_visit(nd)
        def visit_Global(self, nd): self.globals_nonlocals.update(node.names)
        def visit_Nonlocal(self, nd): self.globals_nonlocals.update(node.names)
        def visit_Name(self, nd):
            if isinstance(node.ctx, ast.Store) and node.id not in self.excluded: self.local_vars.add(node.id)
        def visit_Import(self, nd):
            for alias in node.names:
                if alias.name != '*':
                    nm = alias.asname or alias.name
                    if nm not in self.excluded: self.local_vars.add(nm)
        def visit_ImportFrom(self, nd):
            for alias in node.names:
                if alias.name != '*':
                    nm = alias.asname or alias.name
                    if nm not in self.excluded: self.local_vars.add(nm)
def _call_name(nd: ast.Call) -> Optional[str]:
    try:
        if isinstance(node.func, ast.Name): return node.func.id
        if isinstance(node.func, ast.Attribute): return node.func.attr
    except Exception: pass
    return None
```
### ⚡ [Dionísio] `utils/logging_utils.py`
- **Complexity:** 1 | **Status:** stable
- **Functions:** setup_logger
```python
import logging
def setup_logger(nm="diskdiag", level=logging.INFO):
    log = logging.getLogger(nm)
    if not logger.handlers:
        hnd = logging.StreamHandler()
        fmt = logging.Formatter(
            "[%(levelname)s] %(message)s"
        )
        handler.setFormatter(fmt)
        logger.addHandler(hnd)
    logger.setLevel(level)
    return log
```
### ⚡ [Anúbis] `utils/meta_finder.py`
- **Complexity:** 68 | **Status:** stable
- **Functions:** is_binary_candidate, try_load_pyd, _ensure_vulcan_dirs, _setup_logger, find_spec, validate_pyd_for_export, install, uninstall, __init__, create_module, exec_module, __init__, _get_path_hash, _find_project_binary, _resolve_py_path, _build_ram_index, find_spec, _find_hbc6, _debug_enabled, _dlog, _resolve_py_path_as_spec, _get_mtime, _is_stale, _make_spec, is_binary_valid_for_host
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations
```python
import time
import sys
import struct
import os
import logging
import importlib.util
import importlib.abc
import importlib.machinery
import hashlib
import ctypes
from pathlib import Path
from .safe_loader import SafeExtensionLoader
GENERIC_NAMES = {'core', 'common', 'base', 'helpers', 'config'}
_VULCAN_FINDER_INSTANCE = None
def is_binary_candidate(fullname: str, pyd_path: Path) -> bool:
    basename = fullname.rsplit('.', 1)[-1]
    sfe_ful = fullname.replace('.', '__')
    stm_base = pyd_path.stem.split('.')[0]
    if basename in GENERIC_NAMES: return stem_base.startswith(f'v_{basename}') or stem_base.startswith(f'v{safe_full}')
    return (stem_base.startswith(f'v{basename}') or
            stm_base == f'v{basename}' or
            stem_base.startswith(f'v_{safe_full}') or
            stm_base == f'v{safe_full}')
def try_load_pyd(self, fullname, py_pth, bin_pth):
    try:
        ldr = SafeExtensionLoader(fullname, bin_pth, py_pth)
        spec = importlib.machinery.ModuleSpec(nm=fullname, ldr=ldr, org=bin_pth, is_package=False)
        if py_pth: spec.submodule_search_locations = [os.path.dirname(py_pth)]
        return spec
    except Exception as e:
        self.logger.debug(f'[SAFE-FALLBACK] .pyd ignorado → {fullname} ({e})')
        return None
def _ensure_vulcan_dirs(prj_rt: str) -> Path:
    base = Path(prj_rt) / '.doxoade' / 'vulcan'
    logs = base / 'logs'
    base.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)
    return base
def _setup_logger(logfile: str, level: int = logging.INFO):
    log = logging.getLogger('vulcan.meta_finder')
    if logger.handlers: return log
    logger.setLevel(level)
    fmt = logging.Formatter('%(asctime)s [%(levelname)s] %(message)s')
    fh = logging.FileHandler(logfile, encoding='utf-8')
    fh.setFormatter(fmt)
    logger.addHandler(fh)
    return log
class HBC6BridgeLoader(importlib.abc.Loader):
    def __init__(self, fullname: str, hbc6_path: str, gd_pth: str):
        self.fullname = fullname
        self.hbc6_path = hbc6_path
        self.gd_path = gd_pth
    def create_module(self, spec): return None
    def exec_module(self, mod):
        module.__file__ = self.hbc6_path
        module.__loader__ = self
        try:
            from .hermes_systems.native.hermes_bridge import load_module
            code_obj = load_module(self.hbc6_path, self.gd_path)
            if code_obj is None: raise ImportError("Motor C retornou NULL (HBC6 inválido)")
            from .aegis.aegis_core import nexus_exec
            nexus_exec(code_obj, module.__dict__)
        except Exception as e: raise ImportError(f"[Vulcan Tier 0] Falha no Motor C (HBC6) para {self.fullname}: {e}")
class VulcanMetaFinder(importlib.abc.MetaPathFinder):
    BYPASS = ('doxoade.tools.vulcan', 'encodings', 'codecs', 'mercury_core', '')
    _path_hash_cache: dict[str, str] = {}
    _mtime_cache: dict[str, tuple[float, float]] = {}
    _MTIME_TTL = 2.0
    def __init__(self, prj_rt: str, log=None):
        self.project_root = Path(prj_rt).resolve()
        self.build_dir = self.project_root / '.doxoade' / 'hermes' / 'build'  
        self.logger = log or logging.getLogger(__name__)
        self.lib_bin_dir = self.project_root / '.doxoade' / 'vulcan' / 'lib_bin'
        self.bin_dir = self.project_root / '.doxoade' / 'vulcan' / 'bin'
        self._spec_cache: dict[str, object] = {}
        self._ext = '.pyd' if os.name == 'nt' else '.so'
        self._host_validity_cache: dict[str, bool] = {}
        self._build_ram_index()
        self._dlog('[VULCAN DEBUG] MetaFinder initialized with RAM Cache.')
    def _get_path_hash(self, path_str: str) -> str:
        if path_str in self._path_hash_cache: return self._path_hash_cache[path_str]
        try:
            cnt = Path(path_str).read_text(encoding='utf-8', errors='ignore').replace('\r\n', '\n')
            h = hashlib.sha256(content.encode('utf-8')).hexdigest()[:6]
        except Exception: h = "000000"
        self._path_hash_cache[path_str] = h
        return h
    def _find_project_binary(self, py_pth: str):
        if not py_pth: return None
        abs_pth = Path(py_pth).resolve()
        pth_hash = self._get_path_hash(str(abs_pth))
        stm = abs_path.stem
        hbc6_nm = f"{stem}_{path_hash}.hbc6"
        if hasattr(self, '_hbc6_files') and hbc6_nm in self._hbc6_files: return self.hbc6_dir / hbc6_nm
        if hasattr(self, '_hbc6_files') and f"{stem}.hbc6" in self._hbc6_files: return self.hbc6_dir / f"{stem}.hbc6"
        candidate_nm = f"v_{stem}_{path_hash}{self._ext}"
        if candidate_nm in self._bin_files: return self.bin_dir / candidate_nm
        for nm in self._lib_bin_files:
            if name.endswith(f"_{path_hash}{self._ext}"): return self.lib_bin_dir / nm
        return None
    def _resolve_py_path(self, fullname, pth):
        try:
            spec = importlib.machinery.PathFinder.find_spec(fullname, pth)
            if spec and spec.origin and spec.origin.endswith('.py'): return spec.origin
        except Exception: pass
        return None
    def _build_ram_index(self):
        self._bin_files = []
        if self.bin_dir.exists():
            try:
                for f in os.scandir(self.bin_dir):
                    if f.name.endswith(self._ext): self._bin_files.append(f.name)
            except Exception: pass
        self._lib_bin_files = []
        if self.lib_bin_dir.exists():
            try:
                for f in os.scandir(self.lib_bin_dir):
                    if f.name.endswith(self._ext): self._lib_bin_files.append(f.name)
            except Exception: pass
        self.hbc6_dir = self.project_root / '.doxoade' / 'hermes' / 'build'
        self._hbc6_files = []
        if self.hbc6_dir.exists():
            try:
                for f in os.scandir(self.hbc6_dir):
                    if f.name.endswith('.hbc6'): self._hbc6_files.append(f.name)
            except Exception: pass
        if os.environ.get("VULCAN_META_DEBUG") == "1":
            print(f"[VULCAN INDEX] Binários detectados: {len(self._bin_files)} em {self.bin_dir}")
            for b in self._bin_files: print(f"   -> {b}")
    def find_spec(self, fullname, pth, target=None):
        if any(fullname.startswith(p) for p in self.BYPASS if p): return None
        py_pth = self._resolve_py_path(fullname, pth)
        if not py_pth: return None
        bin_pth = self._find_project_binary(str(py_pth))
        if bin_pth and self._is_binary_valid(bin_pth, py_pth):
            from .safe_loader import SafeExtensionLoader
            ldr = SafeExtensionLoader(fullname, str(bin_pth), str(py_pth))
            return importlib.util.spec_from_file_location(
                fullname, str(bin_pth), ldr=ldr)
        return None
    def _find_hbc6(self, py_pth):
        if not py_pth or not Path(py_pth).exists(): return None
        try:
            cnt_hash = hashlib.sha256(
                Path(py_pth).read_bytes()
            ).hexdigest()[:6]
        except Exception: return None
        stm = Path(py_pth).stem
        hbc6_fl = self.build_dir / f"{stem}_{content_hash}.hbc6"
        if hbc6_file.exists(): return hbc6_fl
        candidates = list(self.build_dir.glob(f"{stem}_*.hbc6"))
        if len(candidates) == 1: return candidates[0]
        return None
    @staticmethod
    def _debug_enabled() -> bool:
        return (os.environ.get('VULCAN_META_DEBUG', '').strip() == '1' or
                os.environ.get('VULCAN_VERBOSE', '').strip() == '1')
    @classmethod
    def _dlog(cls, msg: str) -> None:
        if cls._debug_enabled(): print(str(msg), file=sys.stderr)
def find_spec(self, fullname: str, pth, target=None):
    try:
        if any((fullname.startswith(p) for p in self.BYPASS)): return None
        cached = self._spec_cache.get(fullname)
        if cached is not None: return cached if cached is not False else None
        mod_prt = fullname.split('.')[-1]
        lib_bin_enb = os.environ.get('VULCAN_DISABLE_LIB_BIN', '0').strip() != '1'
        if lib_bin_enb and self._lib_bin_files:
            prefix = f'v_{module_part}_'
            exact = f'v_{module_part}{self._ext}'
            candidate_names = [f for f in self._lib_bin_files if f.startswith(prefix) or f == exact]
            if candidate_names:
                candidates = [self.lib_bin_dir / f for f in candidate_names]
                for bin_pth in sorted(candidates, key=lambda p: self._get_mtime(str(p)), reverse=True):
                    if not is_binary_candidate(fullname, bin_pth):
                        self._dlog(f'\x1b[90m[VULCAN SKIP] {bin_path.name} ≠ {fullname}\x1b[0m')
                        continue
                    if not self.is_binary_valid_for_host(bin_pth): continue
                    original_spec = self._resolve_py_path_as_spec(fullname, pth)
                    self._dlog(f'[DEBUG] {fullname} → original_spec={original_spec}')
                    if not (original_spec and original_spec.loader): continue
                    exp_hash = self._get_path_hash(original_spec.origin)
                    act_hash = bin_path.stem.split('.')[0].rsplit('_', 1)[-1]
                    if act_hash != exp_hash:
                        self._dlog(f'[VULCAN SKIP] hash mismatch {fullname}: esperado={expected_hash}, pyd={actual_hash} ({bin_path.name})')
                        continue
                    try: org_nm = Path(str(original_spec.origin)).name
                    except Exception: org_nm = ''
                    if org_nm == '__init__.py':
                        self._dlog(f'[DEBUG] skip package root for {fullname}')
                        continue
                    native_nm = bin_path.stem.split('.')[0]
                    from .runtime import VulcanLoader
                    new_spec = importlib.machinery.ModuleSpec(
                        fullname,
                        VulcanLoader(original_spec.loader, bin_pth, native_nm),
                        org=original_spec.origin
                    )
                    if getattr(original_spec, 'submodule_search_locations', None) is not None: new_spec.submodule_search_locations = original_spec.submodule_search_locations
                    new_spec.has_location = True
                    self._spec_cache[fullname] = new_spec
                    return new_spec
        py_pth = self._resolve_py_path(fullname, pth)
        if py_pth:
            self._dlog(f"[RESOLVE] {fullname} -> {py_path}")
            bin_pth = self._find_project_binary(py_pth)
            self._dlog(f"[BINARY] {bin_path}")
            if bin_pth and str(bin_pth).endswith('.hbc6'):
                from .vulcan_safe_loader import HBC6BridgeLoader
                gd_pth = self.project_root / '.doxoade' / 'hermes' / 'master.bin'
                ldr = HBC6BridgeLoader(fullname, str(bin_pth), str(gd_pth))
                spec = importlib.machinery.ModuleSpec(
                    nm=fullname, ldr=ldr, org=str(bin_pth), is_package=False
                )
                spec.has_location = True
                self._spec_cache[fullname] = spec
                return spec
            if (bin_pth and
                self.is_binary_valid_for_host(bin_pth) and
                not self._is_stale(py_pth, str(bin_pth))):
                original_spec = self._resolve_py_path_as_spec(fullname, pth)
                if original_spec and original_spec.loader:
                    self.logger.info(
                        f"VULCAN HIT: Mapping project file "
                        f"'{fullname}' -> '{bin_path}'"
                    )
                    spec = self._make_spec(fullname, original_spec, Path(bin_pth))
                    if spec:
                        self._spec_cache[fullname] = spec
                        return spec
        if py_pth:
            try:
                from .opt_cache import find_opt_py, find_project_root_for
                org_pth = Path(py_pth)
                opt_rt = find_project_root_for(org_pth) or self.project_root
                opt_pth = find_opt_py(opt_rt, org_pth)
                if opt_pth and opt_path.exists():
                    original_spec = self._resolve_py_path_as_spec(fullname, pth)
                    if original_spec and original_spec.loader:
                        from .runtime import VulcanLoader
                        ldr = VulcanLoader(original_spec.loader, None, '', opt_pth)
                        t2_spec = importlib.machinery.ModuleSpec(
                            fullname, ldr, org=original_spec.origin
                        )
                        t2_spec.has_location = True
                        self._spec_cache[fullname] = t2_spec
                        return t2_spec
            except Exception: pass
        try:
            from .hermes_systems.hermes_hook import try_load_from_hermes
            hermes_spec = try_load_from_hermes(fullname, str(self.project_root))
            if hermes_spec:
                self._dlog(f'[HERMES HIT] {fullname} → {hermes_spec.origin}')
                self._spec_cache[fullname] = hermes_spec
                return hermes_spec
        except Exception: pass
        if fullname.startswith('doxoade.'): self._spec_cache[fullname] = False
        return None
    except Exception:
        self.logger.error(f"VulcanMetaFinder.find_spec failure on '{fullname}'", exc_info=True)
        return None
    def _resolve_py_path_as_spec(self, fullname: str, pth):
        for fnd in sys.meta_path:
            if fnd is self: continue
            if not hasattr(fnd, 'find_spec'): continue
            try:
                spec = finder.find_spec(fullname, pth, None)
                if spec and spec.origin and (spec.origin not in ('built-in', 'frozen')): return spec
            except Exception: continue
        return None
    @classmethod
    def _get_mtime(cls, pth: str) -> float:
        now = time.monotonic()
        if pth in cls._mtime_cache:
            ts, mtime = cls._mtime_cache[pth]
            if now - ts < cls._MTIME_TTL: return mtime
        try:
            mtime = Path(pth).stat().st_mtime
            cls._mtime_cache[pth] = (now, mtime)
            return mtime
        except OSError: return 0.0
    def _is_stale(self, py_pth: str, bin_pth: str) -> bool:
        if not py_pth: return False
        py_mtime = self._get_mtime(py_pth)
        bin_mtime = self._get_mtime(bin_pth)
        is_stale = py_mtime > bin_mtime
        if is_stale: self.logger.warning(f"STALE: '{Path(bin_path).name}' is older than '{Path(py_path).name}'.")
        return is_stale
    def _make_spec(self, fullname: str, original_spec, bin_pth: Path):
        try:
            native_nm = bin_path.stem.split('.')[0]
            from .runtime import VulcanLoader
            opt_pth = None
            try:
                from .opt_cache import find_opt_py, find_project_root_for
                org_pth = Path(original_spec.origin)
                opt_rt = find_project_root_for(org_pth) or self.project_root
                opt_pth = find_opt_py(opt_rt, org_pth)
            except Exception: pass
            ldr = VulcanLoader(original_spec.loader, bin_pth, native_nm, opt_pth)
            spec = importlib.machinery.ModuleSpec(fullname, ldr, org=original_spec.origin)
            spec.has_location = True
            return spec
        except Exception:
            self.logger.error(f"Failed to create SAFE spec for '{fullname}' at '{bin_path}'", exc_info=True)
            return None
    def is_binary_valid_for_host(self, bin_pth: Path) -> bool:
        bin_str = str(bin_pth)
        if bin_str in self._host_validity_cache: return self._host_validity_cache[bin_str]
        try:
            if not bin_path.exists() or bin_path.stat().st_size < 1024:
                self._host_validity_cache[bin_str] = False
                return False
            if os.name == 'nt':
                with bin_path.open('rb') as f:
                    if f.read(2) != b'MZ':
                        self._host_validity_cache[bin_str] = False
                        return False
                    f.seek(60)
                    pe_ofs = struct.unpack('<I', f.read(4))[0]
                    f.seek(pe_ofs + 4)
                    machine = struct.unpack('<H', f.read(2))[0]
                host_bits = struct.calcsize('P') * 8
                if host_bits == 64 and machine != 34404:
                    self._host_validity_cache[bin_str] = False
                    return False
                if host_bits == 32 and machine != 332:
                    self._host_validity_cache[bin_str] = False
                    return False
            self._host_validity_cache[bin_str] = True
            return True
        except Exception:
            self._host_validity_cache[bin_str] = False
            return False
def validate_pyd_for_export(bin_pth: str, expected_init_name: str | None = None) -> bool:
    try:
        p = Path(bin_pth)
        if not p.exists() or p.stat().st_size < 1024: return False
        lib = ctypes.CDLL(str(p))
        if expected_init_name: return getattr(lib, f'PyInit_{expected_init_name}', None) is not None
        return True
    except (OSError, Exception): return False
def install(prj_rt: str):
    global _VULCAN_FINDER_INSTANCE
    sys.meta_path = [f for f in sys.meta_path if "VulcanMetaFinder" not in str(f)]
    _ensure_vulcan_dirs(prj_rt)
    logfile = str(Path(prj_rt) / '.doxoade' / 'vulcan' / 'logs' / 'meta_finder.log')
    log = _setup_logger(logfile)
    _VULCAN_FINDER_INSTANCE = VulcanMetaFinder(prj_rt, log)
    sys.meta_path.insert(0, _VULCAN_FINDER_INSTANCE)
def uninstall():
    global _VULCAN_FINDER_INSTANCE
    original_len = len(sys.meta_path)
    sys.meta_path[:] = [f for f in sys.meta_path if not isinstance(f, VulcanMetaFinder)]
    if len(sys.meta_path) < original_len and _VULCAN_FINDER_INSTANCE: _VULCAN_FINDER_INSTANCE.logger.info('VulcanMetaFinder desinstalado.')
    _VULCAN_FINDER_INSTANCE = None
```
### ⚡ [Atena] `utils/nexus.py`
- **Complexity:** 1 | **Status:** stable
- **Functions:** monitor, ignite, wrapper
```python
# -*- coding: utf-8 -*-
import sys
import os
import functools
# --- DETECÇÃO DE CONTEXTO ---
# Se 'doxoade' está no pth, estamos no modo CORE. 
# Caso contrário, estamos no modo EMBEDDED.
try:
    from . import doxcolors as colors
# [DOX-UNUSED]     from . import error_info
    from .telemetry_tools import log
    IS_CORE = True
except ImportError:
    # Fallback para o modo Silo (Arquivos na mesma pasta utils/)
    from . import doxcolors as colors
# [DOX-UNUSED]     import error_info
    from . import telemetry as log
    IS_CORE = False
def monitor(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        prj_nm = os.path.basename(os.getcwd())
        # Inicia rastro de telemetria
        with logger.ExecutionLogger(prj_nm, os.getcwd(), sys.argv) as log:
            try:
                return func(*args, **kwargs)
            except Exception:
                # Dispara interface forense em caso de erro
                import traceback
                err_txt = traceback.format_exc()
                if IS_CORE:
                    from .rescue import activate_protocol
                    activate_protocol(err_txt)
                else:
                    from . import rescue
                    rescue.activate_protocol(err_txt)
                sys.exit(1)
    return wrapper
def ignite():
    colors.init()
    return colors.Fore, colors.Style
```
### ⚡ [Hades] `utils/nexus_db.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** connect, __getattr__, __init__, execute, __getattr__, __iter__, __init__, row_factory, row_factory, commit, rollback, cursor, __enter__, __exit__, __getattr__
```python
# -*- coding: utf-8 -*-
import sqlite3 as real_sqlite3  
import logging
Error = real_sqlite3.Error
OperationalError = real_sqlite3.OperationalError
IntegrityError = real_sqlite3.IntegrityError
DatabaseError = real_sqlite3.DatabaseError
ProgrammingError = real_sqlite3.ProgrammingError
Row = real_sqlite3.Row
class AegisCursor:
    def __init__(self, cursor): self._cursor = cursor
    def execute(self, sql, parameters=()):
        forbidden = ['DROP TABLE', 'TRUNCATE', 'ATTACH DATABASE', 'DETACH DATABASE']
        sql_upr = sql.upper()
        for cmd in forbidden:
            if cmd in sql_upr:
                logging.error(f"Aegis DB Block: Tentativa de executar comando proibido: {cmd}")
                raise PermissionError(f"Aegis DB Firewall: O comando '{cmd}' foi bloqueado por política de segurança.")
        return self._cursor.execute(sql, parameters)
    def __getattr__(self, nm): return getattr(self._cursor, nm)
    def __iter__(self): return iter(self._cursor)
class AegisConnection:
    def __init__(self, conn): self._conn = conn
    @property
    def row_factory(self): return self._conn.row_factory
    @row_factory.setter
    def row_factory(self, value): self._conn.row_factory = value
    def commit(self): self._conn.commit()
    def rollback(self): self._conn.rollback()
    def cursor(self): return AegisCursor(self._conn.cursor())
    def __enter__(self): return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type: self._conn.rollback()
        else: self._conn.commit()
    def __getattr__(self, nm): return getattr(self._conn, nm)
def connect(*args, **kwargs):
    if 'check_same_thread' not in kwargs: kwargs['check_same_thread'] = False
    conn = real_sqlite3.connect(*args, **kwargs)
    return AegisConnection(conn)
def __getattr__(nm): return getattr(real_sqlite3, nm)
```
### ⚡ [Hades] `utils/opt_cache.py`
- **Complexity:** 9 | **Status:** stable
- **Functions:** opt_dir, opt_module_name, is_opt_stale, find_opt_py, find_project_root_for, generate_opt_py, generate_opt_py_batch
```python
from __future__ import annotations
import hashlib
import shutil
import tempfile
from pathlib import Path
from typing import Optional
_OPT_SUBDIR = 'opt_py'
def opt_dir(prj_rt: Path) -> Path:
    d = Path(prj_rt) / '.doxoade' / 'vulcan' / _OPT_SUBDIR
    d.mkdir(parents=True, exist_ok=True)
    return d
def opt_module_name(src_pth: Path) -> str:
    abs_hash = hashlib.sha256(str(source_path.resolve()).encode()).hexdigest()[:6]
    return f'opt_{source_path.stem}_{abs_hash}'
def is_opt_stale(opt_pth: Path, src_pth: Path) -> bool:
    try: return source_path.stat().st_mtime > opt_path.stat().st_mtime
    except OSError: return True
def find_opt_py(prj_rt: Path, src_pth: Path) -> Optional[Path]:
    d = Path(prj_rt) / '.doxoade' / 'vulcan' / _OPT_SUBDIR
    if not d.exists(): return None
    candidate = d / f'{opt_module_name(source_path)}.py'
    if not candidate.exists(): return None
    if is_opt_stale(candidate, src_pth): return None
    return candidate
def find_project_root_for(src_pth: Path) -> Optional[Path]:
    cur = Path(src_pth).resolve().parent
    while True:
        if (cur / '.doxoade' / 'vulcan').exists(): return cur
        par = cur.parent
        if par == cur: return None
        cur = par
def generate_opt_py(prj_rt: Path, src_pth: Path) -> Optional[Path]:
    try:
        from .vulcan.lib_optimizer import LibOptimizer
        src = Path(src_pth).resolve()
        if not src.exists(): return None
        d = opt_dir(Path(prj_rt))
        nm = f'{opt_module_name(src)}.py'
        dest = d / nm
        if dest.exists() and (not is_opt_stale(dest, src)): return dest
        with tempfile.TemporaryDirectory(prefix='vulcan_opt_') as tmp:
            tmp_fl = Path(tmp) / src.name
            shutil.copy2(str(src), str(tmp_fl))
            opt = LibOptimizer()
            optimizer.optimize_file(tmp_fl)
            shutil.copy(str(tmp_fl), str(dest))
        return dest
    except Exception: return None
def generate_opt_py_batch(prj_rt: Path, source_paths: list[Path]) -> dict[str, Optional[Path]]:
    results: dict[str, Optional[Path]] = {}
    for src in source_paths: results[str(src)] = generate_opt_py(prj_rt, src)
    return results
```
### ⚡ [Dionísio] `utils/path_utils.py`
- **Complexity:** 7 | **Status:** stable
- **Functions:** is_ignored_folder, is_ignored_extension, should_exclude_path, normalize_path, get_extension
```python
import os
FOLDERS_EXCLUDE = {
    'NODE_MODULES', 'VENV', '.VENV', 'THIRDPARTY', '__PYCACHE__',
    'BUILD', 'DIST', 'BIN', 'OBJ', '.GIT', '.DOXOADE', '.DOXOADE_CACHE',
    '.VSCODE', '.IDEA', '$RECYCLE.BIN', 'SYSTEM VOLUME INFORMATION', 
    'TEMP', 'TMP', '.PYTEST_CACHE', 'EGG-INFO', 'VERS',
    'DATA', 'BACKUP_EXTRACTED',  
}
EXT_EXCLUDE = {
    '.TMP', '.TEMP', '.BAK', '.OLD', '.LOG', '.DMP', '.CRDOWNLOAD',
    '.PYC', '.PYD', '.PYO', '.EXE', '.DLL', '.OBJ', '.DOX', 
    '.GGUF', '.ZIM', '.ISO', '.DB', '.BKP', '.INI', '.BIN',
    '.XML', '.DOCX', '.PYD',
}
def is_ignored_folder(dir_name: str) -> bool:
    nm_up = dir_name.strip().upper()
    if nm_up in FOLDERS_EXCLUDE: return True
    if name_up.startswith('.') and nm_up not in {'.DOCUMENTS', '.PHOTOS', '.CONFIG'}: return True
    return False
def is_ignored_extension(ext: str) -> bool:
    if not ext: return False
    cln_ext = ext.strip().upper()
    if not clean_ext.startswith('.'): cln_ext = f".{clean_ext}"
    return cln_ext in EXT_EXCLUDE
def should_exclude_path(full_path: str) -> bool:
    pth_up = os.path.abspath(full_path).upper()
    _, ext = os.path.splitext(pth_up)
    if is_ignored_extension(ext): return True
    parts = path_up.replace("/", "\\").split("\\")
    for prt in parts:
        if prt in FOLDERS_EXCLUDE: return True
    return False
def normalize_path(pth: str) -> str: return os.path.abspath(os.path.expanduser(pth))
def get_extension(pth: str) -> str:
    _, ext = os.path.splitext(pth)
    return ext.lower()
```
### ⚡ [Hades] `utils/rescue.py`
- **Complexity:** 88 | **Status:** stable
- **Functions:** _collect_fixes_for_crime, _fix_workflow, _extract_contract, _direct_report, _correct_crime_scene, _correct_crime_scene, _read_trace, _mine_traceback, _get_snippet, _open_npp, _view_align, _find_production_source, get_code_context, _find_remedy_in_lexicon, analyze_crash, _interactive_inspection, _render_io_analysis, _render_tactical_dossier, activate_protocol, show_keys, __getattr__
- **⚠️ Technical Debt:** 0 tags, 2 ProDeNov violations
```python
# -*- coding: utf-8 -*-
# doxoade/doxoade/rescue.py
import os
import subprocess
import re
import sys
import hashlib
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional
try:
    from .doxcolors import Fore, Style, Back
except Exception:
    class _NoColor:
        def __getattr__(self, _): return ''
    Fore = _NoColor(); Style = _NoColor()
from .aegis.aegis_utils import restricted_safe_exec
# --- CONSTANTES TÁTICAS (Chief-Gold Standard) ---
C, M, Y, R, W, G, RST = (Fore.CYAN+Style.BRIGHT, Fore.MAGENTA+Style.BRIGHT, 
                         Fore.YELLOW+Style.BRIGHT, Fore.RED+Style.BRIGHT, 
                         Fore.WHITE+Style.BRIGHT, Fore.GREEN+Style.BRIGHT, Style.RESET_ALL)
WIN_SIGNALS = {
  3221225477: ("AccessViolation (0xc0000005)", "Tentativa ilegal de violar a RAM física."),
  3221225481: ("DivideByZero", "Erro aritmético de hardware."),
  3221225621: ("StackOverflow", "A pilha de recursão explodiu."),
  3221226505: ("StackBufferOverrun (0xc0000409)", "A integridade da pilha foi destruída (Stack Smashing).")
}
_CONTRACT_ERRORS = {'KeyError', 'AttributeError', 'IndexError'}
_LAUDOS = {
  'ModuleNotFoundError':('Falha de Suprimentos', 'Módulo inexistente no ambiente.'),
  'FileNotFoundError':  ('Recurso Ausente',      'Arquivo/diretório não localizado.'),
  'IndentationError':   ('Violação de Gramática','Recuo de blocos inconsistente.'),
  'PermissionError':    ('Bloqueio de Aegis',    'Permissão negada pelo sistema.'),
  'AttributeError': ('Falha de Contrato',    'Atributo inexistente no objeto.'),
  'SyntaxError':    ('Violação de Gramática','Código possui erro de sintaxe'),
  'ImportError':    ('Falha de Suprimentos', 'Módulo/símbolo não pôde ser importado.'),
  'IndexError':     ('Falha de Contrato',    'Índice fora dos limites garantidos.'),
  'KeyError':       ('Falha de Contrato',    'Chave inexistente em estrutura de dados.'),
}
# ──────────────────────────── AUXILIARES ───────────────────────────
def _collect_fixes_for_crime(inf):
    try:
        import contextlib, io as _io
        from doxoade.commands.check_systems.check_io import CheckIO
        from doxoade.commands.check_systems.check_state import CheckState
        from doxoade.commands.check_systems.check_engine import run_audit_engine
        io_ = CheckIO(inf['file'])
        ste = CheckState(rt=io_.project_root, target_path=io_.target_abs, is_full_power=True)
        buf = _io.StringIO()
        with contextlib.redirect_stdout(buf):  # mantém o Lázaro limpo
            run_audit_engine(ste, io_, full_power=True)
        return [f for f in state.findings
                if f.get('line') == info.get('line') and f.get('suggestion_action')]
    except Exception:
        return []
def _fix_workflow(inf):
    fixes = _collect_fixes_for_crime(inf)
    with open(inf['file'], 'r', encoding='utf-8', errors='replace') as fh:
        lines = fh.readlines()
    # Candidato extra: correção de contrato (chave errada → chave real)
    ct = info.get('contract') or {}
    if ct.get('hint') and info.get('line'):
        idx = inf['line'] - 1
        if idx < len(lines):
            fixes = list(fixes) + [{
                'line': inf['line'],
                'suggestion_action': 'FIX_CONTRACT_KEY',
                'suggestion_content': lines[idx].strip().replace(ct['assumed'], ct['hint']),
            }]
    if not fixes:
        print(f"  {Y}⚠ Nenhuma correção automática mapeada para a linha do crime.{RST}")
        return
    for f in fixes:  # --- DRY-RUN ---
        idx = f['line'] - 1
        orig = lines[idx].rstrip('\n') if idx < len(lines) else ''
        indent = orig[:len(orig) - len(orig.lstrip())]          # ← preserva o recuo
        print(f"\n  {C}■ DRY-RUN [{f['suggestion_action']}] {os.path.basename(info['file'])}:{f['line']}{RST}")
        print(f"    {R}- {orig}{RST}")
        print(f"    {G}+ {indent}{f['suggestion_content'].strip()}{RST}")   # ← prévia fiel
    if input(f"\n  {W}Aplicar correções? [y/N]: {RST}").strip().lower() != 'y':
        print(f"  {Y}✔ Dry-run encerrado sem alterações.{RST}")
        return
    for f in fixes:  # --- APLICAÇÃO ---
        idx = f['line'] - 1
        if idx >= len(lines):
            continue
        indent = lines[idx][:len(lines[idx]) - len(lines[idx].lstrip())]
        lines[idx] = indent + f['suggestion_content'].strip() + '\n'
    new_src = ''.join(lines)
    try:
        compile(new_src, inf['file'], 'exec')  # Ma'at: nunca salvar código quebrado
    except SyntaxError as e:
        print(f"  {R}✘ Correção abortada: geraria SyntaxError ({e}).{RST}")
        return
    with open(info['file'], 'w', encoding='utf-8') as fh:
        fh.write(new_src)
    print(f"  {G}✔ Correção aplicada em {os.path.basename(info['file'])}. Ma'at restaurada.{RST}")
def _extract_contract(crime):
    if not crime:
        return None
    m = re.search(r"([\w\.]+)\[['\"](.+?)['\"]\]", crime.get('code', ''))
    if not m:
        return None
    target, assumed = m.group(1), m.group(2)
    contract = {'target': target, 'assumed': assumed, 'keys': [], 'hint': None}
    try:
        import ast, difflib
        with open(crime['file'], 'r', encoding='utf-8', errors='ignore') as f:
            tr = ast.parse(f.read())
        for nd in ast.walk(tr):
            if isinstance(nd, (ast.FunctionDef, ast.AsyncFunctionDef)) \
               and node.lineno <= crime['line'] <= (node.end_lineno or node.lineno):
                if target.endswith('params'):  # contrato Click: args da função
                    contract['keys'] = [a.arg for a in node.args.args if a.arg not in ('self', 'cls', 'ctx')]
                else:                          # contrato de dict: literal atribuído ao alvo
                    var_nm = target.split('.')[-1]
                    for sub in ast.walk(nd):
                        if isinstance(sub, ast.Assign) and isinstance(sub.value, ast.Dict):
                            if any(isinstance(t, ast.Name) and t.id == var_nm for t in sub.targets):
                                contract['keys'] = [str(k.value) for k in sub.value.keys if isinstance(k, ast.Constant)]
                break
    except Exception:
        pass
    if contract['keys']:
        close = difflib.get_close_matches(assumed, contract['keys'], n=1, cutoff=0.4)
        contract['hint'] = close[0] if close else None
    return contract
def _direct_report(trace, mined):
    mined = mined or {}
    crime = mined.get('crime')
    sep = '_' * 110
    evento = hashlib.md5(trace.encode('utf-8', 'ignore')).hexdigest()[:8].upper()
    laudo, _desc = _LAUDOS.get(mined.get('error_type', ''), ('Falha Desconhecida', ''))
    out = sys.stderr
    out.write(f"\n{C}{sep}{RST}\n")
    out.write(f"  {W}🆔 ID EVENTO : {RST}{Y}{evento:<12}{RST} {W}🚪 EXIT CODE : {RST}{Y}1{RST}\n")
    out.write(f"  {C}■ CAUSA RAIZ : {RST}{R}{laudo}{RST} {W}({mined.get('error_type', '?')}: {mined.get('error_msg', '')}){RST}\n")
    if crime:
        out.write(f"  {C}■ CENA DO CRIME : {RST}{Y}{os.path.basename(crime['file'])}{RST} | {Y}COORDENADA: {crime['file']}:{crime['line']}{RST}\n")
        snip = _get_snippet(crime['file'], crime['line'], ctx=1)  # snippet enxuto (3 linhas)
        if snip:
            out.write(snip + '\n')
    ct = _extract_contract(crime)
    if ct and ct.get('hint'):
        sys.stderr.write(f"{G}   ✔ contrato real oferece '{ct['hint']}' (não '{ct['assumed']}'){RST}\n")
    out.write(f"{sep}\n")
    out.write(f"{R}--- [LOG BRUTO] ---{RST}\n{trace}\n{R}-------------------{RST}\n")
    sys.exit(1)
def _correct_crime_scene(inf: dict, trace: str) -> dict:
    mined = _mine_traceback(trace)
    crime = (mined or {}).get('crime')                   # ← defensivo
    if not crime:
        return inf
    inf['file'] = crime['file']
    inf['line'] = crime['line']
    inf['chain'] = [(fr['ctx'], f"{fr['file']}:{fr['line']}") for fr in mined.get('frames', [])]
    return inf
def _correct_crime_scene(inf: dict, trace: str) -> dict:
    mined = _mine_traceback(trace)
    crime = (mined or {}).get('crime')
    if not crime:
        return inf
    inf['file'] = crime['file']
    inf['line'] = crime['line']
    inf['chain'] = [(fr['ctx'], f"{fr['file']}:{fr['line']}") for fr in mined.get('frames', [])]
    # ⚖️ ESCLARECIMENTO DE CONTRATO (Ma'at)
    if mined.get('error_type') in _CONTRACT_ERRORS:
        info['technical_error'] = 'FALHA_DE_CONTRATO'
        info['explanation'] = (
            f"{mined['error_type']}: o código assumiu uma garantia que o contrato não oferece "
            f"(chave/atributo/índice inexistente). {mined['error_msg']}"
        )
        info['contract'] = _extract_contract(crime)   # ← HERA
    return info
def _read_trace(trace):
    if trace and os.path.exists(str(trace)):
        with open(trace, 'r', encoding='utf-8', errors='replace') as f:
            return f.read()
    return trace or ''
def _mine_traceback(trace):
    if not trace:
        return None
    frames = [{
        'file': m.group('file'), 'line': int(m.group('line')),
        'ctx': (m.group('ctx') or '<compile>').strip(),
        'code': m.group('code').strip(),
    } for m in re.finditer(
        r'File "(?P<file>.+?)", ln (?P<ln>\d+)(?:, in (?P<ctx>.+?))?\s*\n\s*(?P<code>.+)',
        trace)]
    err = re.search(r'\n([A-Za-z_]+(?:Error|Exception)): (.+)', trace)
    if not err:
        err = re.search(r'\n([A-Za-z_]+): (.+)', trace)
    if not err:
        return None
    crime = frames[-1] if frames else None
    out = {
        'frames': frames,
        'crime': crime,                                   # ← forma nova
        'error_type': err.group(1),
        'error_msg': err.group(2).strip(),
        'message': err.group(2).strip(),
    }
    # Chaves legadas (compatibilidade com consumers antigos)
    if crime:
        out.update({'file': crime['file'], 'line': crime['line'],
                    'context': crime['ctx'], 'code': crime['code']})
    else:
        out.update({'file': None, 'line': None, 'context': None, 'code': None})
    return out
def _get_snippet(file_path, line, ctx=2):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            lines = f.readlines()
        out = []
        for i in range(max(0, line - ctx - 1), min(len(lines), line + ctx)):
            marker = '>>' if i == line - 1 else '  '
            out.append(f'     {marker} {i + 1:>4} | {lines[i].rstrip()}')
        return '\n'.join(out)
    except Exception:
        return '     (snippet indisponível)'
def _open_npp(file_path, line):
    for cmd in (['notepad++', f'-n{ln}', file_path], ['npp', f'-n{ln}', file_path]):
        try:
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except Exception:
            continue
    try:
        os.startfile(file_path)
        return True
    except Exception:
        return False
def _view_align(text, width):
    import re
    # Regex que remove os códigos ANSI para contar o tamanho real visível
    ansi_escape = re.compile(r'\x1b\[[0-9;]*m')
    clean_text = ansi_escape.sub('', text)
    padding = width - len(clean_text)
    return text + (" " * max(0, padding))
def _find_production_source(filename: str) -> Optional[Path]:
    if not filename or len(filename) < 3 or filename in ["N/A", "NATIVO"]: return None
    p = Path(filename)
    if p.exists(): return p
    try:
        candidates = [c for c in Path('.').rglob(p.name) if not any(x in str(c).lower() for x in ['.doxoade', 'venv', 'build', 'shadow'])]
        return candidates[0] if candidates else None
    except Exception as e:
        import sys as _dox_sys, os as _dox_os
        from traceback import print_tb as exc_trace
        exc_obj, exc_tb = _dox_sys.exc_info()
        f_name = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        line_n = exc_tb.tb_lineno
        exc_trace(exc_tb)
        print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: _find_production_source\033[0m")
        print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
def get_code_context(filepath: str, linenum: int, context_lines: int = 2) -> Optional[str]:
    path = _find_production_source(filepath)
    if not path or linenum <= 0: return None
    try:
        lines = path.read_text(encoding='utf-8', errors='ignore').splitlines()
        start = max(0, linenum - context_lines - 1)
        end = min(len(lines), linenum + context_lines)
        ctx = ""
        for i in range(start, end):
            is_target = (i == linenum - 1)
            marker = " >> " if is_target else "    "
            color = R if is_target else Style.DIM
            ctx += f"    {color}{marker}{i+1:4} | {lines[i].strip()}{RST}\n"
        return ctx.rstrip()
    except Exception as e:
        import sys as _dox_sys, os as _dox_os
        from traceback import print_tb as exc_trace
        exc_obj, exc_tb = _dox_sys.exc_info()
        f_name = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        line_n = exc_tb.tb_lineno
        exc_trace(exc_tb)
        print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: get_code_context\033[0m")
        print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
# ─────────────────────────── CORE ENGINE ───────────────────────────
def _find_remedy_in_lexicon(error_msg):
    try:
        from doxoade.core_database import get_db_connection
        conn = get_db_connection()
        # Busca semântica simples: o erro atual contém o padrão do acervo?
        query = "SELECT snippet_fixed FROM knowledge_lexicon WHERE ? LIKE '%' || message || '%'"
        res = conn.execute(query, (error_msg,)).fetchone()
        conn.close()
        return res[0] if res else None
    except Exception as e:
        import sys as _dox_sys, os as _dox_os
        from traceback import print_tb as exc_trace
        exc_type, exc_obj, exc_tb = _dox_sys.exc_info()
        f_name = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
        line_n = exc_tb.tb_lineno
        exc_trace(exc_tb)
        print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: _find_remedy_in_lexicon\033[0m")
        print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
def analyze_crash(traceback_text: str, exit_code: int = None) -> Dict[str, Any]:
    from .tools.vulcan.diagnostic.soteria.analyze_crash import CrashProcessor
    if "Errno 2" in traceback_text and " " in os.getcwd():
        info['explanation'] += (
            "\n\n\x1b[43;1m ⚠ ALERTA DE ROOT PLAGUE \x1b[0m\n"
            "Detectado espaço no caminho do projeto e falha de localização de arquivo.\n"
            "Sugestão: Use aspas duplas ou verifique o mapeamento de volumes no Warden." )
    processor = CrashProcessor(project_root=".")
    return processor.process(traceback_text, exit_code)
def _interactive_inspection(d: dict):
    from .doxcolors import Fore, Style
    print("\n\x1b[42;1m 💻 CONSOLE INTERATIVO LAZARUS v2.0 \x1b[0m")
    print(f"{Style.DIM}Snapshot 'info' ativo. Dica: Use ':' no final para blocos multilinhas.")
    print(f"Use 'exit' para voltar.{Style.RESET_ALL}")
    context = {
        'info': d, 'vars': d.get('variables', {}), 'chain': d.get('chain', []),
        'io': d.get('io_history', []), 'print': print, 'hex': hex, 'len': len
    }
    def show_keys():
        print(f"Chaves em 'info': {list(d.keys())}")
    context['keys'] = show_keys
    while True:
        try:
            line = input(f"{Fore.GREEN}inspect>{Style.RESET_ALL} ").strip()
            if line.lower() in ['exit', 'quit', '0']: break
            if not line: continue
            # --- [ MODO MULTILINHAS ] ---
            if line.endswith(':'):
                lines = [line]
                while True:
                    next_line = input(f"{Fore.BLUE}...{Style.RESET_ALL} ")
                    if not next_line: break # Linha vazia finaliza o bloco
                    lines.append(next_line)
                user_code = "\n".join(lines)
            else:
                user_code = line
            # Execução do bloco ou linha única
            restricted_safe_exec(user_code, context, allow_imports=True)
#            restricted_safe_exec(user_code, {"__builtins__": __builtins__}, context)
        except Exception as e:
            print(f"{Fore.RED}Erro no comando: {e}{Style.RESET_ALL}")
def _render_io_analysis(d: dict):
    C, M, Y, R, W, G, RST = (Fore.CYAN+Style.BRIGHT, Fore.MAGENTA+Style.BRIGHT,
                             Fore.YELLOW+Style.BRIGHT, Fore.RED+Style.BRIGHT,
                             Fore.WHITE+Style.BRIGHT, Fore.GREEN+Style.BRIGHT, Style.RESET_ALL)
    print('\n' + Fore.MAGENTA + Style.BRIGHT + '_' * 110 + RST)
    print(f"{M}■ ANÁLISE DE ESTADO E I/O (Soteria-Link):{RST}")
    # 1. Variáveis Python (Snapshot do momento do erro)
    if d.get('variables'):
        print(f"\n    {C}Variable Table (Snapshot Python):{RST}")
        for k, v in d['variables'].items():
            val_str = str(v)
            if len(val_str) > 60: val_str = val_str[:57] + "..."
            print(f"      {Fore.BLUE}{k:<18} {W}│ {Style.DIM}{val_str}")
    # 2. Histórico de I/O Nativo (C/C++)
    if d.get('io_history'):
        print(f"\n    {Y}Native IO Trace (Fluxo de Dados):{RST}")
        for ev in d['io_history']:
            print(f"      {W}➔ {ev}")
    # 3. Inventário de Memória (Hades Arena)
    if d.get('inventory'):
        print(f"\n    {G}Memory Inventory (Alocações Ativas):{RST}")
        for obj, size in d['inventory']:
            print(f"      {W}● {obj:<25} {M}{size:>8} bytes")
    if not any([d.get('variables'), d.get('io_history'), d.get('inventory')]):
        print(f"\n    {Style.DIM}(Nenhum dado de estado ou I/O capturado para este incidente){RST}")
def _render_tactical_dossier(d: dict):
    w = 110
    C, M, Y, R, W, G, RST = (Fore.CYAN+Style.BRIGHT, Fore.MAGENTA+Style.BRIGHT, 
                             Fore.YELLOW+Style.BRIGHT, Fore.RED+Style.BRIGHT, 
                             Fore.WHITE+Style.BRIGHT, Fore.GREEN+Style.BRIGHT, Style.RESET_ALL)
    DIM = Style.DIM
    # --- [CÁLCULO DE FORMATAÇÃO DO EXIT CODE] ---
    exit_raw = d.get('exit_code')
    is_nt_error = exit_raw is not None and (exit_raw > 255 or exit_raw < -1)
    if is_nt_error:
        # Se for erro de hardware, brilha em Vermelho
        exit_display = f"{Fore.RED}0x{exit_raw & 0xFFFFFFFF:08X}{RST}"
    else:
        exit_display = f"{Fore.YELLOW}{exit_raw}{RST}"
    print('\n' + Fore.CYAN + Style.BRIGHT + '_' * 110 + RST)
    print(Fore.CYAN + Style.BRIGHT + '[RELATÓRIO SOB ERRO]'.center(110) + RST + '\n')
    # Linha 1 do Header
    print(f"  {W}🆔 ID EVENTO   : {RST}{Fore.YELLOW}{d.get('id', 'N/A'):<20} {W}📅 HORÁRIO : {RST}{Fore.YELLOW}{d.get('timestamp', 'N/A')}")
    # Linha 2 do Header (Invocação + Exit Code)
    print(f"  {W}🚀 INVOCAÇÃO   : {RST}{Fore.YELLOW}{d.get('invocation', 'doxoade'):<20} {W}🚪 EXIT CODE : {RST}{Fore.YELLOW}{exit_display}{RST}")
    # --- SEÇÃO 2: DIAGNÓSTICO TÉCNICO ---
    print(f"\n  {C}■ CAUSA RAIZ (Necropsia de Sistema):{RST}")
    print(f"    {W}STATUS : {R}{d.get('technical_error', 'SYSTEM_FAULT')}{RST}")
    print(f"    {W}LAUDO  : {W}{d.get('explanation', 'Sem detalhes técnicos disponíveis.')}{RST}")
    # Análise Especial do Chief para NULL Pointers ou Corrupções
    sot = d.get('soteria', {})
    if sot.get('REG_RAX'):
        print(f"\n  {M}■ EVIDÊNCIAS DE HARDWARE (CPU Snapshot):{RST}")
        # Exibe os 4 registradores principais
        print(f"    RAX: {Y}{sot.get('REG_RAX', 'N/A')}{RST} | RBX: {Y}{sot.get('REG_RBX', 'N/A')}{RST}")
        print(f"    RCX: {Y}{sot.get('REG_RCX', 'N/A')}{RST} | RDX: {Y}{sot.get('REG_RDX', 'N/A')}{RST}")
    # --- SEÇÃO 3: EVIDÊNCIAS DE HARDWARE ---
    if sot.get('RIP'):
        print(f"\n  {M}■ EVIDÊNCIAS DE HARDWARE (CPU Snapshot):{RST}")
        # Formatação em grid para leitura rápida
        print(f"    RIP: {Y}{sot.get('RIP'):<18}{RST} | RSP: {Y}{sot.get('RSP', 'N/A')}{RST}")
        print(f"    RAX: {Y}{sot.get('RAX', '0x0'):<18}{RST} | RBX: {Y}{sot.get('RBX', '0x0')}{RST}")
        print(f"    RCX: {Y}{sot.get('RCX', '0x0'):<18}{RST} | RDX: {Y}{sot.get('RDX', '0x0')}{RST}")
    if sot.get('REG_RIP'):
        print(f"\n  {M}■ EVIDÊNCIAS DE HARDWARE (CPU Snapshot):{RST}")
        print(f"    {W}RAX (Acumulador) : {Y}{sot.get('REG_REG_RAX', 'N/A')}{RST}")
        print(f"    {W}RIP (Instrução) : {Y}{sot.get('REG_RIP', 'N/A')}{RST} | {W}RAX (Acumulador) : {Y}{sot.get('REG_RAX', 'N/A')}")
        print(f"    {W}RSP (Pilha)       : {Y}{sot.get('REG_RSP', 'N/A')}{RST}")
    # --- SEÇÃO 4: INVENTÁRIO DE ARENA (A Mesa do Crime) ---
    if d.get('inventory'):
        print(f"\n  {C}■ INVENTÁRIO DE OBJETOS (Uso da Memória Arena):{RST}")
        from collections import Counter
        counts = Counter([obj[0] for obj in d['inventory']])
        for tipo, qty in counts.items():
            # Barra visual de impacto proporcional (limitada a 20 chars)
            bar_size = min(qty, 20)
            bar = f"{C}{'█' * bar_size}{DIM}{'░' * (20 - bar_size)}"
            print(f"    {W}• {tipo:<20} {bar} {RST}{qty:>3} instâncias")
    if d.get('inventory_raw'):
        print(f"\n  {C}■ INVENTÁRIO DE ARENA (Objetos na RAM):{RST}")
        for item in d['inventory_raw']:
            # Formata: "memory_block | 1024 bytes"
            print(f"    {W}• {item}{RST}")
    # --- SEÇÃO 5: CENA DO CRIME (Lazarus Protocol) ---
    print(f"\n  {C}■ CENA DO CRIME (Triangulação de Código):{RST}")
    file_path = d.get('file', 'NATIVO')
    line_num = d.get('line', 0)
    print(f"    {W}ALVO FONTE  : {RST}{Fore.YELLOW}{os.path.basename(file_path)}{RST} | {W}COORDENADA: {RST}{Fore.YELLOW}{file_path}:{line_num}{RST}")
    context = get_code_context(file_path, line_num)
    if context: 
        print(context)
    else:
        print(f"    {DIM}(O código-fonte original não pôde ser resgatado para este frame){RST}")
    # --- SEÇÃO 5.5: CONTRATO DA FRONTEIRA (Hera) ---
    ct = d.get('contract')
    if ct:
        print(f"\n  {M}■ CONTRATO DA FRONTEIRA (o que a interface realmente oferece):{RST}")
        print(f"    {W}ALVO            : {RST}{Y}{ct['target']}{RST}")
        if ct['keys']:
            print(f"    {W}CHAVES VÁLIDAS ({len(ct['keys']):>2}) : {RST}{G}{', '.join(ct['keys'])}{RST}")
        print(f"    {R}✘ ASSUMIDO       : '{ct['assumed']}'{RST}")
        if ct.get('hint'):
            print(f"    {G}✔ VOCÊ QUIS DIZER : '{ct['hint']}'{RST}")
    # --- SEÇÃO 6: CADEIA DE ENVOLVIMENTO ---
    if d.get('chain'):
        print(f"\n  {C}■ CADEIA DE ENVOLVIMENTO (Anatomia da Queda):{RST}")
        for idx, (func_name, loc) in enumerate(d['chain']):
            f_p, l_n = loc.rsplit(':', 1)
            is_py = ".py" in f_p.lower()
            label = "[PY]" if is_py else "[C]"
            color_f = Fore.YELLOW if is_py else G
            print(f"    {DIM}[{idx}]{RST} {M}{label}{RST} ↳ {color_f}{func_name:<25}{RST} ({os.path.basename(f_p)}:{l_n})")
            # [UPGRADE] Solicita 2 linhas de contexto para gerar o snippet de 5 linhas
            snip = get_code_context(f_p, int(l_n), context_lines=2)
            if snip:
                print(f"{snip}")
    # --- SEÇÃO 7: IO_DEBUG ---
    if d.get('io_history'):
        print(f"\n  {C}■ RASTRO DE OPERAÇÕES (Enriquecido com IO_Content):{RST}")
        for ev in d['io_history'][-10:]:
            # Exemplo de saída: ➔ Operation: printf | Data: "Corrompendo a Zona..."
            print(f"    {W}➔ {ev}{RST}")
    error_raw = d.get('explanation', '')
    remedy = _find_remedy_in_lexicon(error_raw)
    if remedy:
        print(f"\n  {G}💡 [ACERVO] SOLUÇÃO SUGERIDA:{RST}")
        print(f"    {W}Baseado em correções anteriores, tente:{RST}")
        print(f"    {Y}{remedy}{RST}")
        print(f"    {Style.DIM}" + "─" * 40 + RST)
def activate_protocol(error_text: str, exit_code: int = None, trace=None, **kwargs): # <-- ADICIONADO **kwargs
    from .tools.telemetry_tools.logger import chief_heartbeat
    import sys as _sys
    import os as _os
    import re
    # Agora kwargs existe no escopo e esta linha não vai mais dar NameError
    context_vars = kwargs.get('context', {})
    trace_text = _read_trace(trace) or error_text or ''
    if not error_text: 
        return
    # 🏹 0. DIRECT MODE: falha rápida antes de qualquer necropsia pesada
    if _os.environ.get('DOXOADE_MODE') == 'direct':
        _direct_report(trace_text, _mine_traceback(trace_text))  # nunca retorna
    # --- 1. RESOLUÇÃO DE CÓDIGO TÉCNICO ---
    # Se o exit_code não foi passado pelo SO, tentamos extrair do log bruto da Sotéria
    if exit_code is None:
        match = re.search(r"TAG_MOTIVO:\s*(0x[0-9a-fA-F]+|\d+)", error_text)
        if match:
            val = match.group(1)
            exit_code = int(val, 16) if val.startswith('0x') else int(val)
        else:
            exit_code = 1 # Fallback para erro genérico Python
    # --- 2. NECROPSIA (Análise Única) ---
    from .tools.vulcan.diagnostic.soteria.analyze_crash import CrashProcessor
    processor = CrashProcessor(project_root=".")
    # Processamos o erro uma única vez para obter todos os metadados
    info = processor.process(error_text, exit_code)
    # Filtro de Aborto: Se for um encerramento normal, não fazemos nada
    if info.get('technical_error') == "NORMAL_EXIT": 
        return
    info = _correct_crime_scene(info, trace_text)
    # --- 3. TELEMETRIA ENRIQUECIDA (Hades Engine) ---
    # Agora o log registra o VEREDITO real (ex: Memory Corruption) em vez de apenas "Process Crash"
    chief_heartbeat("CHIEF", "RESCUE_ACTIVATED", {
        "verdict": info.get('technical_error', 'Process Crash'),
        "target": _os.path.basename(info.get('file', 'NATIVO')),
        "file": info.get('file', 'NATIVO'),        # ← âncora p/ Hórus
        "f": "activate_protocol",                  # ← nome p/ timeline
        "motivo": info.get('technical_error', 'Process Crash'),
        "exit_code": exit_code
    })
    # --- 4. INTERFACE VISUAL ---
    print('\n' + Back.RED + '[SYSTEM CRASH DETECTED]'.center(110) + Style.RESET_ALL)
    # Renderiza o dossiê tático (Aquele com as coordenadas do crime)
    _render_tactical_dossier(info)
    # 3. Loop de Intervenção
    try:
#        from .tools.vulcan.diagnostic.soteria.analyze_crash import CrashProcessor
#        processor = CrashProcessor(project_root=".")
#        info = processor.process(error_text, exit_code)
        while True:
            print('\n' + Fore.CYAN + Style.BRIGHT + '_' * 110 + RST)
            print(Fore.CYAN + Style.BRIGHT + '[OPÇÕES DE INTERVENÇÃO]'.center(110) + RST + '\n\n')
            file_label   = _os.path.basename(info["file"])
            opt1                            = f"{Back.RED}1.{RST} {Fore.GREEN} [GIT]  Reverter {Y}{file_label}{RST}"
            if file_label == "NATIVO": opt1 = f"{Style.DIM}[1] [GIT]  (Indisponível p/ falha nativa){RST}"
            opt2 = f"{Back.RED}2.{RST} {Fore.CYAN} [EDIT] Abrir Notepad++ Linha {Y}{info['line']}{RST}"
            opt3 = f"{Back.RED}3.{RST} {Fore.RED} [INFO] Ver logs brutos{RST}"
            opt4 = f"{Back.RED}4.{RST} {RST}{Fore.YELLOW} [DEBUG] Diagnóstico Pipeline{RST}"
            opt5 = f"{Back.RED}5.{RST} {Fore.MAGENTA} [IO]    Analisar Dados e Memória{RST}"
            opt6 = f"{Back.RED}6.{RST} {Fore.GREEN} [CODE]  Console Interativo{RST}"
            opt7 = f"{Back.RED}7.{RST} {Fore.CYAN} [HORUS] Ver Timeline NSR (Shadow){RST}" 
            opt8 = f"{Back.RED}8.{RST} {Fore.YELLOW} [FIX]  Dry-Run da Correção (Anúbis){RST}"
            opt0 = f"{Back.RED}0.{RST} {Fore.LIGHTMAGENTA_EX} [EXIT] Encerrar sessão{RST}"
            # Renderização em Grade 2x2 usando o alinhador inteligente
            # Largura de 55 para caber bem em telas padrão de 110/120 colunas
            print(f"  {_view_align(opt1, 55)} {opt2}")
            print(f"  {_view_align(opt3, 55)} {opt4}")
            print(f"  {_view_align(opt5, 55)} {opt6}")
            print(f"  {_view_align(opt7, 55)} {opt0}")
            print(f"  {opt8}")
#            print(f"  {_view_align(opt0, 55)}")
#            choices = input("\n  Sua decisão (ex: 34): ").strip()
#            if '0' in choices: break
            raw = input("\n  Sua decisão (ex: 34): ").strip()
            # 🛡️ Ignora caracteres que não são opções (evita executar letra por letra)
            choices = [c for c in raw if c in '0123456789fF']
            if not choices:
                continue  # texto sem opção válida → volta ao menu
            if '0' in choices: break
            try:
                for choice in choices:
                    if len(choices) > 1:
                        print(f"\n  {Style.DIM}▶ executando ação [{choice}]...{RST}")
                    if choice == '1' and file_label != "NATIVO":
                        subprocess.run(['git', 'checkout', '--', info['file']], capture_output=True)
                        print(f'  {Fore.GREEN}✔ Sucesso: {fl_lbl} restaurado.{Style.RESET_ALL}')
                    elif choice == '2':
                        # Localização Industrial do Notepad++ (Evita 'file not found' no Windows)
                        import shutil
                        npp_candidates = [
                            r"C:\Program Files\Notepad++\notepad++.exe",
                            r"C:\Program Files (x86)\Notepad++\notepad++.exe",
                            "notepad++.exe"
                        ]
                        npp_bin = next((p for p in npp_candidates if _os.path.exists(p) or shutil.which(p)), 'notepad.exe')
                        print(f'  {C}[*] Invocando editor...{RST}')
                        # Flag -n pula direto para a linha do erro no Notepad++
                        target_abs = _os.path.abspath(info['file'])
                        subprocess.Popen([npp_bin, f"-n{info['line']}", "-nosession", target_abs], shell=False)
                        print(f'  {G}✔ Editor aberto em {fl_lbl} L{inf["line"]}.{RST}')
                    elif choice == '3':
                        print('\n' + Fore.RED+Style.BRIGHT + '_' * 110 + RST)
                        print(f"\n  {Fore.RED+Style.BRIGHT}■ [BRUTE LOG] Soteria Engine:{RST}\n")
                        # Exibição do log sem as tags Sotéria para limpeza visual
                        clean_log = error_text.replace("@SOTERIA_BEGIN@", "").replace("@SOTERIA_END@", "")
                        print(f'\n{R}--- [ INÍCIO DO LOG BRUTO ] ---{RST}')
                        print(f"{Style.DIM}{clean_log}{RST}")
                        print(f'{R}--- [ FIM DO LOG ] ---{RST}')
            #            input(f'\n{Style.DIM}Pressione Enter para prosseguir para a saída...{RST}')
                    elif choice == '4':
                        print('\n' + Fore.RED+Style.BRIGHT + '_' * 110 + RST)
                        print(f"\n  {Fore.RED+Style.BRIGHT}■ [PIPELINE PROBE] Hades Engine:{RST}\n")
                        try:
                            from doxoade.core_database import get_db_connection
                            import json
                            conn = get_db_connection()
                            rows = conn.execute('SELECT timestamp, subsystem, action, dat FROM operational_logs ORDER BY id DESC LIMIT 12').fetchall()
                            for r in reversed(rows):
                                # FIX: Corrigido de 's11' para '[11:19]'
                                ts = r['timestamp'][11:19] 
                                sys_label = f"{r['subsystem']:<10}"
                                act_label = f"{r['action']:<22}"
                                try:
                                    d_obj = json.loads(r['data'])
                                    # Limpa a visualização do JSON para o terminal
                                    d_str = ", ".join([f'"{k}": {v}' for k, v in d_obj.items()])
                                except Exception as e:
                                    import sys as _dox_sys, os as _dox_os
                                    from traceback import print_tb as exc_trace
                                    exc_obj, exc_tb = _dox_sys.exc_info()
                                    f_name = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                                    line_n = exc_tb.tb_lineno
                                    exc_trace(exc_tb)
                                    print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_name} | L: {line_n} | Func: activate_protocol\033[0m")
                                    print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
                                    d_str = r['data']
                                print(f"  {Style.DIM}[{ts}]{RST} {Fore.YELLOW}{sys_label}{RST} │ {C}{act_label}{RST} >> {W}{d_str}{RST}")
                            conn.close()
                        except Exception as e:
                            print(f"  {R}✘ Falha ao consultar Hades: {e}{RST}")
                    elif choice == '5':                      # ← era: '5' in choices
                        _render_io_analysis(info)
                    elif choice == '6':                      # ← era: '6' in choices
                        _interactive_inspection(info)
                    elif choice == '7':                      # ← era: '7' in choices
                        print('\n' + Fore.CYAN + Style.BRIGHT + '─' * 110 + RST)
                        print(f"\n  {Fore.CYAN + Style.BRIGHT}👁️  INQUÉRITO HÓRUS: Rastro Próximo ao Incidente{RST}\n")
                        try:
                            from .commands.horus_cmd import run_horus_view_logic
                            f_name = _os.path.basename(info.get('file', ''))
                            if f_name == "<string>": f_name = None
                            run_horus_view_logic(limit=50, full=True, focus=f_name)
                        except Exception as e:
                            print(f"  {Fore.RED}✘ Falha ao recuperar rastro tático: {e}{RST}")
                    elif choice in ('8', 'f', 'F'):          # ← agora alcançável
                        _fix_workflow(info)
                break
            except Exception as e:
                from .error_info import handle_error
                handle_error(e, context="activate_protocol", debug=True)
    except Exception as e:
        # --- [ MODO DE EMERGÊNCIA: SOTÉRIA OFFLINE ] ---
        print("\n\x1b[41m[ CRITICAL ] O Motor de Diagnóstico Sotéria falhou!\x1b[0m")
        print(f"\x1b[33mCausa: {e}\x1b[0m")
        # Criamos um dossiê mínimo para não quebrar a UI
        info = {
            'technical_error': "DIAGNOSTIC_ENGINE_FAILURE",
            'explanation': "Ocorreu um erro interno no Doxoade ao analisar esta falha.",
            'file': "DESCONHECIDO", 'line': 0, 'exit_code': exit_code, 'chain': []
        }
#        from .error_info import handle_error
 #       handle_error(e, context="activate_protocol", debug=True)
    # --- FOOTER ---
    print('\n' + Fore.CYAN + Style.BRIGHT + '_' * 110 + RST)
    # --- O SELO FINAL ---
    # os._exit garante que o Lazarus não tente se auto-diagnosticar ao fechar
# [DOX-UNUSED]     import os
#    _os._exit(1) # obs: vejo que é melhor sys._exit.
    _sys.exit(exit_code if exit_code is not None else 1)
if __name__ == '__main__':
    activate_protocol(sys.argv[1] if len(sys.argv) > 1 else None)
```
### ⚡ [Anúbis] `utils/runtime.py`
- **Complexity:** 81 | **Status:** stable
- **Functions:** _vlog, _load_isolated_module, _binary_ext, _is_binary_valid_for_host, _is_binary_stale, _find_pyd_for_source, _safe_call, install_meta_finder, uninstall_meta_finder, find_vulcan_project_root, load_vulcan_binary, _resolve_opt_path, _load_opt_module, _inject_opt_callables, _activate_tier2, _activate_tier1, _probe_resolve_root, _probe_dir_count, activate_vulcan, _probe_vulcan_dirs, _probe_finder_stats, _probe_dir_entry, probe_embedded, wrapper, __init__, create_module, exec_module, _overlay_opt_py, _inject_pyd, __init__, _resolve_original_spec, find_spec, _find_or_generate_opt, _required_params
```python
from __future__ import annotations
import hashlib
import importlib.abc
import importlib.machinery
import importlib.util
import inspect
import os
import struct
import sys
from pathlib import Path
from types import ModuleType
from typing import MutableMapping, Optional
_OPTIMIZED_SUFFIX = '_vulcan_optimized'
_BINARY_EXT = '.pyd' if os.name == 'nt' else '.so'
_VERBOSE = os.environ.get('VULCAN_VERBOSE', '').strip() == '1'
def _vlog(msg: str) -> None:
    if _VERBOSE: sys.stderr.write(f'[VULCAN:REDIRECT] {msg}\n')
def _load_isolated_module(pth: Path, native_nm: str, package_name: str = "") -> Optional[ModuleType]:
    if not path.exists(): return None
    try:
        ful_mod_nm = f"{package_name}.{native_name}" if package_name else native_nm
        if ful_mod_nm in sys.modules: return sys.modules[ful_mod_nm]
        spec = importlib.util.spec_from_file_location(ful_mod_nm, str(pth))
        if not spec or not spec.loader: return None
        mod = importlib.util.module_from_spec(spec)
        mod.__package__ = package_name
        sys.modules[ful_mod_nm] = mod
        try: spec.loader.exec_module(mod)
        except ImportError as e:
            sys.modules.pop(ful_mod_nm, None)
            raise RuntimeError(f"Constraint de import relativo do Cython: {e}")
        return mod
    except Exception as e:
        sys.modules.pop(ful_mod_nm, None)
        raise e
def _binary_ext() -> str: return _BINARY_EXT
def _is_binary_valid_for_host(bin_pth: Path) -> bool:
    try:
        if not bin_path.exists() or bin_path.stat().st_size < 4096: return False
        with bin_path.open('rb') as f: head = f.read(64)
        if os.name == 'nt':
            if not head.startswith(b'MZ'): return False
            with bin_path.open('rb') as f:
                f.seek(60)
                e_lfanew = struct.unpack('<I', f.read(4))[0]
                f.seek(e_lfanew + 4)
                machine = struct.unpack('<H', f.read(2))[0]
            host_bits = struct.calcsize('P') * 8
            if host_bits == 64 and machine != 34404: return False
            if host_bits == 32 and machine != 332: return False
        elif not head.startswith(b'ELF'): return False
        return True
    except Exception: return False
def _is_binary_stale(bin_pth: Path, src_pth: Optional[Path]) -> bool:
    if not src_pth or not source_path.exists(): return False
    try: return source_path.stat().st_mtime > bin_path.stat().st_mtime
    except OSError: return False
def _find_pyd_for_source(bin_dir: Path, src_pth: Path) -> Optional[Path]:
    stm = source_path.stem
    ext = _binary_ext()
    try:
        cnt = source_path.read_text(encoding='utf-8', errors='ignore').replace('\r\n', '\n')
        abs_hash = hashlib.sha256(content.encode('utf-8')).hexdigest()[:6]
    except: abs_hash = "000000"
    _vlog(f'LOOKUP {stem} hash={abs_hash} in {bin_dir}')
    candidate = bin_dir / f'v_{stem}_{abs_hash}{ext}'
    if candidate.exists(): return candidate
    matches = sorted(bin_dir.glob(f'v_{stem}_*{ext}'), key=lambda p: p.stat().st_mtime, reverse=True)
    if matches: return matches[0]
    legacy = bin_dir / f'v_{stem}{ext}'
    if legacy.exists(): return legacy
    return None
def _safe_call(py_fn, native_fn):
    def wrapper(*args, **kwargs):
        try: return native_fn(*args, **kwargs)
        except TypeError: return py_fn(*args, **kwargs)
        except Exception: return py_fn(*args, **kwargs)
    wrapper.__name__ = getattr(py_fn, '__name__', '')
    wrapper.__doc__ = getattr(py_fn, '__doc__', '')
    return wrapper
class VulcanLoader(importlib.abc.Loader):
    def __init__(self, original_loader, bin_pth, native_module_name, opt_py_path=None):
        self._original_loader = original_loader
        self._bin_path = bin_pth
        self._native_name = native_module_name
        self._opt_py_path = opt_py_path
    def create_module(self, spec) -> Optional[ModuleType]:
        if hasattr(self._original_loader, 'create_module'): return self._original_loader.create_module(spec)
        return None
    def exec_module(self, mod: ModuleType) -> None:
        if not getattr(mod, '__file__', None):
            org = getattr(module.__spec__, 'origin', None)
            if org: module.__file__ = str(org)
        if not getattr(mod, '__loader__', None): module.__loader__ = self._original_loader
        try: self._original_loader.exec_module(mod)
        except Exception as e:
            _vlog(f"FATAL: Falha na base Tier 3 para {module.__name__} - {e}")
            raise
        if self._opt_py_path and Path(self._opt_py_path).exists(): self._overlay_opt_py(mod)
        if self._bin_path and Path(self._bin_path).exists(): self._inject_pyd(mod)
    def _overlay_opt_py(self, mod: ModuleType) -> None:
        try:
            pkg = getattr(mod, '__package__', '')
            opt_stm = Path(self._opt_py_path).stem
            opt_mod = _load_isolated_module(Path(self._opt_py_path), opt_stm, package_name=pkg)
            if not opt_mod: return
            replaced = 0
            for attr in dir(opt_mod):
                if attr.startswith('__'): continue
                opt_obj = getattr(opt_mod, attr, None)
                orig_obj = getattr(mod, attr, None)
                if opt_obj is None or orig_obj is None: continue
                if not (callable(opt_obj) and callable(orig_obj)): continue
                try:
                    if inspect.isfunction(opt_obj) and inspect.isfunction(orig_obj):
                        def _required_params(fn):
                            return {
                                n for n, p in inspect.signature(fn).parameters.items()
                                if p.default is inspect.Parameter.empty
                                   and p.kind not in (p.VAR_POSITIONAL, p.VAR_KEYWORD)
                            }
                        if _required_params(orig_obj) != _required_params(opt_obj): continue
                except (ValueError, TypeError): pass
                setattr(mod, attr, opt_obj)
                replaced += 1
            _vlog(f'OPT  {module.__name__} ← {Path(self._opt_py_path).name} ({replaced} funcs)')
        except Exception as exc: _vlog(f'OPT-FAIL {module.__name__} — {exc}')
    def _inject_pyd(self, mod: ModuleType) -> None:
        try:
            pkg = getattr(mod, '__package__', '')
            native_mod = _load_isolated_module(Path(self._bin_path), self._native_name, package_name=pkg)
            if not native_mod:
                _vlog(f'SKIP {module.__name__} — não foi possível isolar.')
                return
            injected = []
            for attr in dir(native_mod):
                if not attr.endswith(_OPTIMIZED_SUFFIX): continue
                orig_nm = attr[:-len(_OPTIMIZED_SUFFIX)]
                if not hasattr(mod, orig_nm): continue
                py_fn = getattr(mod, orig_nm)
                native_fn = getattr(native_mod, attr)
                try:
                    inspect.signature(py_fn)
                    inspect.signature(native_fn)
                    setattr(mod, orig_nm, native_fn)
                except (ValueError, TypeError): setattr(mod, orig_nm, _safe_call(py_fn, native_fn))
                injected.append(orig_nm)
            if not injected:
                for attr in dir(native_mod):
                    if not attr.startswith('_') and hasattr(mod, attr):
                        native_func = getattr(native_mod, attr)
                        if callable(native_func):
                            setattr(mod, attr, native_func)
                            injected.append(attr)
            if injected:
                _vlog(f"HIT DIRECT {module.__name__} ← {Path(self._bin_path).name} ({len(injected)} funções)")
                module.__file__ = str(self._bin_path)
            else: _vlog(f'LOAD {module.__name__} ← {Path(self._bin_path).name} (sem funções integradas)')
        except Exception as exc: _vlog(f'FAIL {module.__name__} ← {Path(self._bin_path).name} — {exc}')
class VulcanBinaryFinder(importlib.abc.MetaPathFinder):
    _BYPASS_PREFIXES = (
        'doxoade.tools.', 'doxoade.database.', 'doxoade.rescue',
        'encodings.', 'codecs.', '_', 'builtins',
        'importlib', 'sys', 'os', 'pathlib', 'abc',
    )
    _VULCAN_FINDER_MARKER = True
    def __init__(self, prj_rt: str | Path):
        self.project_root = Path(prj_rt).resolve()
        self.bin_dir = self.project_root / '.doxoade' / 'vulcan' / 'bin'
        self._cache: dict[str, tuple | None] = {}
    def _resolve_original_spec(self, fullname: str, pth):
        for fnd in sys.meta_path:
            if fnd is self or getattr(fnd, '_VULCAN_FINDER_MARKER', False) or "Shadow" in str(fnd): continue
            if hasattr(fnd, 'find_spec'):
                try:
                    spec = finder.find_spec(fullname, pth, None)
                    if spec and spec.origin and (spec.origin not in ('built-in', 'frozen')):
                        if str(spec.origin).endswith('.py'): return spec
                except Exception: continue
        return None
    def find_spec(self, fullname: str, pth, target=None):
        if any(fullname.startswith(p) for p in self._BYPASS_PREFIXES): return None
        original_spec = self._resolve_original_spec(fullname, pth)
        if not original_spec or not original_spec.loader: return None
        src = Path(original_spec.origin)
        bin_pth = _find_pyd_for_source(self.bin_dir, src) if self.bin_dir.exists() else None
        opt_pth = self._find_or_generate_opt(src)
        if not bin_pth and not opt_pth: return None
        if bin_pth:
            if not _is_binary_valid_for_host(bin_pth) or _is_binary_stale(bin_pth, src): bin_pth = None
        native_nm = bin_path.stem.split('.')[0] if bin_pth else ""
        _vlog(f'INTERCEPT {fullname} → ' + (bin_path.name if bin_pth else 'None') + (' + OPT' if opt_pth else ''))
        ldr = VulcanLoader(
            original_loader=original_spec.loader,
            bin_pth=bin_pth,
            native_module_name=native_nm,
            opt_py_path=opt_pth,
        )
        new_spec = importlib.machinery.ModuleSpec(fullname, ldr, org=original_spec.origin)
        new_spec.has_location = True
        return new_spec
    def _find_or_generate_opt(self, src_pth: Path) -> Optional[Path]:
        try:
            from .opt_cache import find_opt_py, generate_opt_py, find_project_root_for
            rt = find_project_root_for(src_pth) or self.project_root
            return find_opt_py(rt, src_pth) or generate_opt_py(rt, src_pth)
        except Exception: return None
_installed_finders: dict[str, VulcanBinaryFinder] = {}
def install_meta_finder(prj_rt: str | Path) -> VulcanBinaryFinder:
    rt_str = str(Path(prj_rt).resolve())
    for existing in sys.meta_path:
        if isinstance(existing, VulcanBinaryFinder) or getattr(existing, '_VULCAN_FINDER_MARKER', False):
            if str(getattr(existing, 'project_root', '')) == rt_str: return existing
    fnd = VulcanBinaryFinder(rt_str)
    sys.meta_path.insert(0, fnd)
    _installed_finders[rt_str] = fnd
    return fnd
def uninstall_meta_finder(prj_rt: str | Path | None = None) -> None:
    rt_str = str(Path(prj_rt).resolve()) if prj_rt else None
    sys.meta_path[:] = [
        f for f in sys.meta_path
        if not (
            isinstance(f, VulcanBinaryFinder)
            and (rt_str is None or str(f.project_root) == rt_str)
        )
    ]
    if rt_str: _installed_finders.pop(rt_str, None)
    else: _installed_finders.clear()
def find_vulcan_project_root(str: str | Path) -> Optional[Path]:
    cur = Path(str).resolve()
    if current.is_file(): cur = current.parent
    for nd in [cur, *current.parents]:
        if (nd / '.doxoade' / 'vulcan' / 'bin').exists(): return nd
    return None
def load_vulcan_binary(module_name: str, prj_rt: str | Path) -> Optional[ModuleType]:
    rt = Path(prj_rt).resolve()
    bin_dir = rt / '.doxoade' / 'vulcan' / 'bin'
    ext = _binary_ext()
    bin_pth = bin_dir / f'{module_name}{ext}'
    if not bin_path.exists():
        matches = sorted(
            bin_dir.glob(f'{module_name}*{ext}'),
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        if not matches: return None
        bin_pth = matches[0]
    if not _is_binary_valid_for_host(bin_pth): return None
    old_pth = sys.path.copy()
    try:
        rt_str = str(rt)
        if rt_str not in sys.path: sys.path.insert(0, rt_str)
        venv = rt / 'venv'
        if venv.exists():
            if os.name == 'nt': sp = venv / 'Lib' / 'site-packages'
            else:
                pyver = f'python{sys.version_info.major}.{sys.version_info.minor}'
                sp = venv / 'lib' / pyver / 'site-packages'
            if sp.exists():
                sp_str = str(sp)
                if sp_str not in sys.path: sys.path.insert(1, sp_str)
        spec = importlib.util.spec_from_file_location(module_name, str(bin_pth))
        if not spec or not spec.loader: return None
        mod = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = mod
        spec.loader.exec_module(mod)
        return mod
    except Exception: return None
    finally: sys.path = old_pth
def _resolve_opt_path(src_pth: Path, rt: Path) -> Optional[Path]:
    try:
        lcl_oc = _load_local_module(
            rt / '.doxoade' / 'vulcan' / 'opt_cache.py',
            '_vulcan_local_opt_cache',
        )
        if lcl_oc:
            find = getattr(lcl_oc, 'find_opt_py', None)
            gen = getattr(lcl_oc, 'generate_opt_py', None)
            fpr = getattr(lcl_oc, 'find_project_root_for', None)
            opt_rt = (fpr(src_pth) if fpr else None) or rt
            cached = find(opt_rt, src_pth) if find else None
            if cached: return cached
            return gen(opt_rt, src_pth) if gen else None
    except Exception: pass
    try:
        from .opt_cache import find_opt_py, find_project_root_for, generate_opt_py
        opt_rt = find_project_root_for(src_pth) or rt
        return find_opt_py(opt_rt, src_pth) or generate_opt_py(opt_rt, src_pth)
    except Exception: return None
def _load_opt_module(opt_pth: Path, src_pth: Path, globs: MutableMapping) -> Optional[ModuleType]:
    spec = importlib.util.spec_from_file_location(f'_vulcan_opt_{source_path.stem}', str(opt_pth))
    if not spec or not spec.loader: return None
    opt_mod = importlib.util.module_from_spec(spec)
    for k, v in globs.items():
        try: setattr(opt_mod, k, v)
        except (AttributeError, TypeError): pass
    spec.loader.exec_module(opt_mod)
    return opt_mod
def _inject_opt_callables(opt_mod: ModuleType, globs: MutableMapping) -> int:
    replaced = 0
    for attr in dir(opt_mod):
        if attr.startswith('__'): continue
        opt_obj = getattr(opt_mod, attr, None)
        orig_obj = globs.get(attr)
        if opt_obj and orig_obj and callable(opt_obj) and callable(orig_obj):
            globs[attr] = opt_obj
            replaced += 1
    return replaced
def _activate_tier2(globs: MutableMapping[str, object], src_pth: Path, rt: Path) -> int:
    try:
        opt_pth = _resolve_opt_path(src_pth, rt)
        if not opt_pth or not opt_path.exists(): return 0
        opt_mod = _load_opt_module(opt_pth, src_pth, globs)
        if not opt_mod: return 0
        return _inject_opt_callables(opt_mod, globs)
    except Exception: return 0
def _activate_tier1(
    globs: MutableMapping[str, object],
    src_pth: Path,
    rt: Path,
    optimized_suffix: str,
) -> int:
    bin_dir = rt / '.doxoade' / 'vulcan' / 'bin'
    bin_pth = _find_pyd_for_source(bin_dir, src_pth)
    if not bin_pth: return 0
    if not _is_binary_valid_for_host(bin_pth): return 0
    if _is_binary_stale(bin_pth, src_pth): return 0
    native_nm = bin_path.stem.split('.')[0]
    mod = load_vulcan_binary(native_nm, rt)
    if not mod: return 0
    injected = 0
    for attr in dir(mod):
        if not attr.endswith(optimized_suffix): continue
        orig_nm = attr[:-len(optimized_suffix)]
        globs[orig_nm] = getattr(mod, attr)
        injected += 1
    return injected
def _probe_resolve_root(prj_rt: Optional[str | Path]) -> Optional[Path]:
    if prj_rt: return Path(prj_rt).resolve()
    main = sys.modules.get('__main__')
    main_fl = getattr(main, '__file__', None)
    return find_vulcan_project_root(main_fl) if main_fl else None
def _probe_dir_count(directory: Optional[Path], pattern: str) -> int:
    if directory and directory.exists(): return len(list(directory.glob(pattern)))
    return 0
def activate_vulcan(
    globs: MutableMapping[str, object],
    source_file: str,
    *,
    prj_rt: str | Path | None = None,
    optimized_suffix: str = _OPTIMIZED_SUFFIX,
) -> bool:
    rt = Path(prj_rt).resolve() if prj_rt else find_vulcan_project_root(source_file)
    if not rt: return False
    install_meta_finder(rt)
    src_pth = Path(source_file)
    injected = _activate_tier2(globs, src_pth, rt)
    injected += _activate_tier1(globs, src_pth, rt, optimized_suffix)
    return injected > 0
def _probe_vulcan_dirs(rt: Optional[Path]) -> tuple:
    if not rt: return (None, None, None)
    return (
        rt / '.doxoade' / 'vulcan' / 'bin',
        rt / '.doxoade' / 'vulcan' / 'lib_bin',
        rt / '.doxoade' / 'vulcan' / 'opt_py',
    )
def _probe_finder_stats() -> dict:
    finders = [f for f in sys.meta_path if getattr(f, '_VULCAN_FINDER_MARKER', False)]
    return {
        'finder_installed': bool(finders),
        'finder_count': len(finders),
        'meta_path': [type(f).__name__ for f in sys.meta_path],
    }
def _probe_dir_entry(directory: Optional[Path], pattern: str, lbl: str) -> dict:
    return {
        f'{label}_dir': str(directory) if directory else None,
        f'{label}_exists': bool(directory and directory.exists()),
        f'{label}_count': _probe_dir_count(directory, pattern),
    }
def probe_embedded(prj_rt: str | Path | None = None) -> dict:
    rt = _probe_resolve_root(prj_rt)
    ext = _binary_ext()
    bin_dir, lib_dir, opt_dir = _probe_vulcan_dirs(rt)
    res = {'project_root': str(rt) if rt else None}
    result.update(_probe_finder_stats())
    result.update(_probe_dir_entry(bin_dir, f'*{ext}', 'bin'))
    result.update(_probe_dir_entry(lib_dir, f'*{ext}', 'lib_bin'))
    result.update(_probe_dir_entry(opt_dir, 'opt_*.py', 'opt_py'))
    return res
```
### ⚡ [Dionísio] `utils/safe_loader.py`
- **Complexity:** 6 | **Status:** stable
- **Functions:** __init__, exec_module, _iter_python_tiers, _find_opt_py, __init__, create_module, exec_module
```python
from __future__ import annotations
import importlib.machinery
import importlib.util
import os
import sys
import importlib.abc
from pathlib import Path
from typing import Optional
class SafeExtensionLoader(importlib.machinery.ExtensionFileLoader):
    def __init__(self, fullname: str, pth: str, py_fallback: Optional[str]=None):
        super().__init__(fullname, pth)
        self._py_fallback = py_fallback
    def exec_module(self, mod) -> None:
        _t1: Optional[Exception] = None
        try: return super().exec_module(mod)
        except Exception as _e:
            _t1 = _e
            sys.modules.pop(module.__name__, None)
        if not self._py_fallback or not os.path.exists(self._py_fallback): raise ImportError(f"[Vulcan] Tier 1 falhou e sem fallback .py para '{module.__name__}'. Erro original: {_t1}") from _t1
        for _, py_pth in self._iter_python_tiers():
            if not py_pth or not os.path.exists(py_pth): continue
            try:
                spec = importlib.util.spec_from_file_location(module.__name__, py_pth)
                if not spec or not spec.loader: continue
                py_mod = importlib.util.module_from_spec(spec)
                sys.modules[module.__name__] = py_mod
                spec.loader.exec_module(py_mod)
                module.__dict__.update(py_mod.__dict__)
                return
            except Exception:
                sys.modules.pop(module.__name__, None)
                continue
        raise ImportError(f"[Vulcan] Todos os 3 tiers falharam para '{module.__name__}'. Verifique o módulo ou execute 'doxoade vulcan doctor'.") from _t1
    def _iter_python_tiers(self):
        opt = self._find_opt_py(self._py_fallback)
        yield ('tier2:opt', opt)
        yield ('tier3:pure', self._py_fallback)
    @staticmethod
    def _find_opt_py(py_fallback: str) -> Optional[str]:
        try:
            from .opt_cache import find_opt_py, find_project_root_for
            src = Path(py_fallback)
            rt = find_project_root_for(src)
            if not rt: return None
            res = find_opt_py(rt, src)
            return str(res) if res else None
        except Exception: return None
class HBC6BridgeLoader(importlib.abc.Loader):
    def __init__(self, fullname: str, hbc6_path: str, gd_pth: str):
        self.fullname = fullname
        self.hbc6_path = hbc6_path
        self.gd_path = gd_pth
    def create_module(self, spec): return None
    def exec_module(self, mod):
        module.__file__ = self.hbc6_path
        module.__loader__ = self
        try:
            from .hermes_systems.native.hermes_bridge import load_module
            code_obj = load_module(self.hbc6_path, self.gd_path)
            if code_obj is None: raise ImportError("Motor C retornou NULL (HBC6 inválido)")
            from .aegis.aegis_core import nexus_exec
            nexus_exec(code_obj, module.__dict__)
        except Exception as e: raise ImportError(f"[Vulcan Tier 0] Falha no Motor C (HBC6) para {self.fullname}: {e}")
```
### ⚡ [Zeus] `utils/telemetry.py`
- **Complexity:** 20 | **Status:** stable
- **Functions:** _patched_json_dumps, chief_heartbeat, default, __init__, add_finding, __enter__, __exit__
```python
# -*- coding: utf-8 -*-
import os
import ast
import sys
import json
import time
import click
import hashlib
import inspect
from threading import RLock
from datetime import datetime
from .alexandria.engine import alexandria_write
_CHIEF_CONN = None
_HEARTBEAT_LOCK = RLock()
_HEARTBEAT_CACHE = {}
_LOG_BUFFER = []
_LAST_FLUSH_TIME = time.monotonic()
BUFFER_SIZE_LIMIT = 100   
BUFFER_TIME_LIMIT = 5.0  
THROTTLE_INTERVAL = 2.0
class ASTEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, ast.AST): return ast.dump(obj)
        if isinstance(obj, type): return obj.__name__
        if hasattr(obj, '__dict__'): return str(obj)
        return super().default(obj)
_original_json_dumps = json.dumps
def _patched_json_dumps(obj, *args, **kwargs):
    if 'cls' not in kwargs: kwargs['cls'] = ASTEncoder
    return _original_json_dumps(obj, *args, **kwargs)
json.dumps = _patched_json_dumps
def chief_heartbeat(subsystem: str, action: str, details: dict):
    try:
        now_time = time.monotonic()
        subsystem_upr = subsystem.upper()
        action_upr = action.upper()
        cch_key = f"{subsystem_upper}:{action_upper}"
        if (subsystem_upr in ["VULCAN", "SHADOW"]) and ("IN" in action_upr or "ENTER" in action_upr):
            frm = inspect.currentframe()
            try:
                clr = frame.f_back.f_back.f_back
                if clr:
                    details['caller_context'] = {
                        'func': caller.f_code.co_name,
                        'file': os.path.basename(caller.f_code.co_filename),
                        'line': caller.f_lineno
                    }
            except Exception: pass
            finally: del frm 
        details_str = str(details.get('caller_context', '')) + str(details.get('category', ''))
        cur_hash = hashlib.md5(details_str.encode('utf-8', 'ignore')).hexdigest()
        with _HEARTBEAT_LOCK:
            if cch_key in _HEARTBEAT_CACHE:
                last_logged, last_details_hash = _HEARTBEAT_CACHE[cch_key]
                if (now_time - last_logged) < THROTTLE_INTERVAL:
                    if cur_hash == last_details_hash: return
            _HEARTBEAT_CACHE[cch_key] = (now_time, cur_hash)
        from .alexandria.engine import alexandria_write
        alexandria_write(
            'INSERT INTO operational_logs (timestamp, subsystem, action, data, pid) VALUES (?, ?, ?, ?, ?)',
            (datetime.now().isoformat(), subsystem_upr, action_upr,
             json.dumps(details, ensure_ascii=False, cls=ASTEncoder),  
             os.getpid())
        )
        if os.getpid() % 100 == 0:
            alexandria_write(
                'DELETE FROM operational_logs WHERE id NOT IN (SELECT id FROM operational_logs ORDER BY id DESC LIMIT 2000)'
            )
    except Exception as e:
        if os.environ.get('VULCAN_VERBOSE') == '1':
            print(f"\x1b[33m [LOG-FAIL] {subsystem}:{action} -> {e}\x1b[0m")
class ExecutionLogger:
    def __init__(self, command_name, pth, arguments):
        self.command_name = command_name
        self.path = pth
        self.arguments = arguments
        self.start_time = time.monotonic()
        self.results = {'summary': {'critical': 0, 'errors': 0, 'warnings': 0, 'info': 0}, 'findings': []}
        self.is_json_output = '--format=json' in sys.argv or (isinstance(arguments, dict) and arguments.get('output_format') == 'json')
        self.start_dt = datetime.now().strftime('%H:%M:%S')
        if not self.is_json_output:
            from .doxcolors import Fore, Style
            click.echo(f"{Fore.CYAN}{Style.DIM}[{self.start_dt}] Executando {command_name}...{Style.RESET_ALL}")
    def add_finding(self, severity, msg, category='UNCATEGORIZED', file=None, ln=None, **kwargs):
        severity = severity.upper()
        category = category.upper()
        f_pth = os.path.relpath(file, self.path) if file and os.path.isabs(file) else file
        finding_hash = None
        if f_pth and ln and msg:
            unq_str = f"{f_path}:{line}:{message}"
            finding_hash = hashlib.sha256(unique_str.encode('utf-8', 'ignore')).hexdigest()
        finding = {
            'severity': severity, 'category': category, 'message': msg,
            'hash': finding_hash, 'file': f_pth, 'line': ln
        }
        finding.update(kwargs)
        self.results['findings'].append(finding)
        sev_key = severity.lower() if severity.lower() in self.results['summary'] else 'info'
        self.results['summary'][sev_key] = self.results['summary'].get(sev_key, 0) + 1
    def __enter__(self): return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        import json
        import zlib
        import click
        import traceback
        from .rescue import activate_protocol
        execution_time_ms = (time.monotonic() - self.start_time) * 1000
        exit_code = 0
        if exc_type is not None:
            if issubclass(exc_type, SystemExit): exit_code = exc_val.code if isinstance(exc_val.code, int) else (1 if exc_val.code else 0)
            elif not issubclass(exc_type, KeyboardInterrupt): exit_code = 1 
        if os.environ.get('DOXOADE_RESCUE') == '0': return 
        if exc_type is not None and (not issubclass(exc_type, (SystemExit, KeyboardInterrupt))):
            if not issubclass(exc_type, (click.exceptions.Exit, click.exceptions.Abort)):
                err = ''.join(traceback.format_exception(exc_type, exc_val, exc_tb))
                from .rescue import activate_protocol
                activate_protocol(err, exit_code=exit_code)
        compressed_pyl = None
        try:
            pyl = {
                "input": {"args": self.arguments},
                "output": {
                    "summary": self.results['summary'],
                    "findings": self.results['findings'][:100] 
                }
            }
            raw_pyl = json.dumps(pyl, ensure_ascii=False).encode('utf-8')
            compressed_pyl = zlib.compress(raw_pyl)
        except Exception: pass
        try:
            from .db_utils import _log_execution, stop_persistence_worker
            _log_execution(
                self.command_name, self.path, self.results,
                self.arguments, execution_time_ms,
                exit_code=exit_code, payload=compressed_pyl
            )
            stop_persistence_worker()
        except Exception: pass
        if not self.is_json_output:
            from .doxcolors import Fore, Style
            duration = (time.monotonic() - self.start_time)
            clr = Fore.GREEN if exit_code == 0 else Fore.RED
            lbl = "✔ Sucesso" if exit_code == 0 else "✘ Falha"
            click.echo(f'{color}{Style.DIM}[{self.command_name}] {label} em {duration:.3f}s{Style.RESET_ALL}')
```
### ⚡ [Dionísio] `utils/time_utils.py`
- **Complexity:** 0 | **Status:** stable
### ⚡ [Dionísio] `utils/vulcan_build.py`
- **Complexity:** 7 | **Status:** stable
- **Functions:** ensure_native_engine
```python
import subprocess
import os
from pathlib import Path
def ensure_native_engine(dll_name):
    prj_rt = Path(__file__).parents[1]
    bin_pth = prj_rt / "bin" / dll_name
    legacy_pth = prj_rt / "engine" / "native" / dll_name
    if bin_path.exists() or legacy_path.exists(): return True
    print(f"[VULCAN:AUTO-BUILD] Motor {dll_name} ausente em bin/. Acionando Metalcraft...")
    try:
        res = subprocess.run(
            ["doxoade", "metal", "build", "--target", dll_name.replace('.dll', '').replace('.exe', '')],
            cwd=str(prj_rt),
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.returncode == 0:
            print(f"[VULCAN:AUTO-BUILD] {dll_name} forjado com sucesso via Metalcraft.")
            return True
        else: print(f"[VULCAN:ERROR] Metalcraft falhou: {result.stderr[:200]}")
    except Exception as e: print(f"[VULCAN:ERROR] Falha ao invocar Metalcraft: {e}")
    src_nm = dll_name.replace('.dll', '.c').replace('.exe', '.c')
    src_pth = prj_rt / "src" / "native" / src_nm
    if src_path.exists():
        print(f"[VULCAN:FALLBACK] Compilando {src_name} diretamente...")
        try:
            bin_path.parent.mkdir(parents=True, exist_ok=True)
            cmd = ["gcc", "-O3", "-s"]
            if dll_name.endswith('.dll'): cmd += ["-shared"]
            cmd += ["-o", str(bin_pth), str(src_pth)]
            if "cleaner" in dll_name or "dox" in dll_name: cmd.append("-lkernel32")
            elif "ram" in dll_name: cmd.append("-lpsapi")
            subprocess.run(cmd, check=True, capture_output=True)
            if bin_path.exists():
                print(f"[VULCAN:FALLBACK] {dll_name} compilado com sucesso.")
                return True
        except Exception as e: print(f"[VULCAN:ERROR] Falha na compilação manual: {e}")
    return False
```
### ⚡ [Zeus] `utils/warden.py`
- **Complexity:** 8 | **Status:** stable
- **Functions:** parse_size, apply_resource_limits
```python
import click
try:
    import resource
    HAS_RESOURCE = True
except ImportError: HAS_RESOURCE = False
def parse_size(size_str):
    if not size_str: return None
    size_str = str(size_str).lower()
    units = {'kb': 1024, 'mb': 1024**2, 'gb': 1024**3}
    for unit, multiplier in units.items():
        if size_str.endswith(unit):
            try: return int(size_str.replace(unit, '').strip()) * multiplier
            except Exception as e:
                import logging as _dox_log
                _dox_log.error(f"[INFRA] parse_size: {e}")
                return None
    try: return int(size_str)
    except Exception as e:
        import logging as _dox_log
        _dox_log.error(f"[INFRA] parse_size: {e}")
        return None
def apply_resource_limits(limits: dict):
    if not HAS_RESOURCE:
        if limits and any(v is not None for v in limits.values()): click.secho("⚠️  [WARDEN] Limites de recursos (-pl, -rl, -dl) ignorados: módulo 'resource' indisponível no Windows.", fg='yellow')
        return
    ram_bytes = parse_size(limits.get('ram'))
    if ram_bytes: resource.setrlimit(resource.RLIMIT_AS, (ram_bytes, ram_bytes))
    disk_bytes = parse_size(limits.get('disk'))
    if disk_bytes: resource.setrlimit(resource.RLIMIT_FSIZE, (disk_bytes, disk_bytes))
    cpu_lmt = limits.get('cpu')
    if cpu_lmt:
        soft, hard = resource.getrlimit(resource.RLIMIT_CPU)
        resource.setrlimit(resource.RLIMIT_CPU, (60, hard))
```
````

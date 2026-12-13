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

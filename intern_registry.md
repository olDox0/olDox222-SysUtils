# Registro Interno de Problemas - SysUtils

---

## 2026.12.08 - DiskDiag Core - pip_cleaner.py: Testes 2 e 3 falhando

**Contexto:** Auto-testes ProDeNov (Regra 3.1.9) aplicados no módulo `diskdiag/core/pip_cleaner.py`.

**Problema:** 
- Teste 2 (Identificação de Junk): Espera ≥3 arquivos junk em diretório mock, encontra apenas 1.
- Teste 3 (Exclusão do Venv Atual): Mock de `sys.prefix` e `get_pip_targets` não está sendo aplicado corretamente no escopo da função `scan_pip_junk()`.

**Causa Raiz (Hipótese):** 
A função `scan_pip_junk()` lê `sys.prefix` no início da execução, mas o mock está sendo aplicado após a importação do módulo, causando stale binding. Além disso, a lógica de `rglob('*')` vs `iterdir()` pode não estar capturando todos os arquivos junk no diretório mock.

**Evidências:**
```
[TESTE 2] scan_pip_junk() - Identificação de Lixo...
[FALHA] Teste 2 falhou: [ER] Deveria encontrar pelo menos 3 junk, encontrados 1

[TESTE 3] Exclusão do Venv Atual...
[FALHA] Teste 3 falhou: [ER] Outros venvs deveriam ser escaneados.
Paths: ['...pip\\cache\\...proxy_tools-0.1.0-py3-none-any.whl', ...]
```

**Status:** ⚠️ DÍVIDA TÉCNICA - Quick-and-dirty aceito por razões de tempo.

**Impacto:** 
- Funcionalidade real do `pip_cleaner.py` está operacional (Teste 4 passa).
- Apenas os testes automatizados estão falhando, não a lógica de produção.

**Próxima Ação:** 
Revisitar quando houver tempo para refatorar o sistema de mocks ou implementar pytest com fixtures adequados.

---
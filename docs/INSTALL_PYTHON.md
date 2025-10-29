# 🐍 Guia de Instalação do Python no Windows

## Passo 1: Verificar se Python já está instalado

Abra o PowerShell e execute:

```powershell
python --version
```

ou

```powershell
py --version
```

Se aparecer uma versão (ex: Python 3.12.0), o Python já está instalado! Pule para o **Passo 4**.

---

## Passo 2: Baixar o Python

### Opção A: Via Microsoft Store (Recomendado - Mais Fácil) ⭐

1. Pressione `Win + S` e digite "Microsoft Store"
2. Busque por "Python 3.12" (ou versão mais recente)
3. Clique em **"Obter"** ou **"Instalar"**
4. Aguarde a instalação automática

**Vantagens:**
- ✅ Instalação automática
- ✅ PATH configurado automaticamente
- ✅ Atualizações automáticas
- ✅ Não precisa de permissões de admin

### Opção B: Via python.org (Instalador Tradicional)

1. Acesse: https://www.python.org/downloads/
2. Clique no botão **"Download Python 3.12.x"** (versão mais recente)
3. Execute o arquivo baixado (ex: `python-3.12.0-amd64.exe`)

**⚠️ IMPORTANTE na instalação:**
- ✅ **Marque a opção:** "Add Python to PATH" (ESSENCIAL!)
- ✅ Escolha "Install Now" ou "Customize Installation"

![Python Installation](https://docs.python.org/3/_images/win_installer.png)

---

## Passo 3: Verificar a Instalação

Feche e reabra o PowerShell (importante para recarregar o PATH), então execute:

```powershell
python --version
```

Deve aparecer algo como:
```
Python 3.12.0
```

Também verifique o pip:
```powershell
pip --version
```

ou

```powershell
python -m pip --version
```

---

## Passo 4: Configurar o Projeto Document Converter

### 4.1 Navegar até o projeto

```powershell
cd C:\document-converter
```

### 4.2 Criar ambiente virtual (Recomendado)

```powershell
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
.\venv\Scripts\Activate.ps1
```

**Se der erro de execução de scripts:**
```powershell
# Execute como Administrador e depois execute novamente
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Quando o ambiente virtual estiver ativo, você verá `(venv)` no início da linha do prompt.

### 4.3 Instalar dependências do projeto

```powershell
# Com ambiente virtual ativado:
pip install --upgrade pip
pip install -r requirements.txt
```

Ou instalar apenas as dependências principais:
```powershell
pip install docling python-docx
```

### 4.4 Verificar instalação

```powershell
python verify_project.py
```

---

## Passo 5: Testar a Aplicação

### Teste 1: Executar exemplos

```powershell
# Exemplo básico
python examples/basic_usage.py

# Exemplo profissional
python examples/professional_usage.py
```

### Teste 2: Converter um arquivo via CLI

```powershell
# Ver ajuda
python -m src.cli --help

# Criar um arquivo de teste (opcional)
# Você precisará de um arquivo .docx real para testar
python -m src.cli seu_arquivo.docx
```

### Teste 3: Executar testes unitários

```powershell
# Instalar pytest primeiro
pip install pytest

# Executar testes
pytest tests/test_professional.py -v
```

### Teste 4: Usar como biblioteca Python

Crie um arquivo `test_converter.py`:

```python
from pathlib import Path
from src.converter import DocxToMarkdownConverter
from src.config import ConverterConfig

# Configurar
config = ConverterConfig(
    output_dir=Path("output_test")
)

# Criar conversor
converter = DocxToMarkdownConverter(config=config)

print("✓ Conversor inicializado com sucesso!")
print(f"  Configuração: {converter.config}")
print(f"  Output dir: {converter.config.output_dir}")
```

Execute:
```powershell
python test_converter.py
```

---

## Comandos Úteis

### Ambiente Virtual

```powershell
# Ativar
.\venv\Scripts\Activate.ps1

# Desativar
deactivate
```

### Gerenciamento de Pacotes

```powershell
# Listar pacotes instalados
pip list

# Atualizar pip
python -m pip install --upgrade pip

# Instalar pacote específico
pip install nome-do-pacote

# Desinstalar pacote
pip uninstall nome-do-pacote
```

### Verificações

```powershell
# Versão do Python
python --version

# Versão do pip
pip --version

# Onde está o Python
where python

# Informações do Python
python -c "import sys; print(sys.executable)"
```

---

## Solução de Problemas Comuns

### ❌ Erro: "python não é reconhecido"

**Solução:**
1. Reinstale o Python marcando "Add Python to PATH"
2. Ou adicione manualmente ao PATH:
   - Pressione `Win + X` → "Sistema"
   - "Configurações avançadas do sistema"
   - "Variáveis de Ambiente"
   - Adicione à variável PATH: `C:\Users\SeuUsuario\AppData\Local\Programs\Python\Python312`

### ❌ Erro ao ativar ambiente virtual

**Solução:**
```powershell
# Execute como administrador
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Depois tente novamente
.\venv\Scripts\Activate.ps1
```

### ❌ Erro ao instalar docling

**Solução:**
```powershell
# Atualizar pip primeiro
python -m pip install --upgrade pip

# Instalar com verbose para ver o erro
pip install docling -v

# Se der erro de compilação, instale o build tools:
# Baixe de: https://visualstudio.microsoft.com/visual-cpp-build-tools/
```

### ❌ "Sem permissão para instalar"

**Solução 1 (Melhor):**
Use ambiente virtual (venv) - não precisa de permissões

**Solução 2:**
```powershell
pip install --user nome-do-pacote
```

---

## Fluxo Completo de Instalação

```powershell
# 1. Verificar Python
python --version

# 2. Se não tiver, instalar via Microsoft Store ou python.org

# 3. Navegar para o projeto
cd C:\document-converter

# 4. Criar ambiente virtual
python -m venv venv

# 5. Ativar ambiente virtual
.\venv\Scripts\Activate.ps1

# 6. Atualizar pip
pip install --upgrade pip

# 7. Instalar dependências
pip install -r requirements.txt

# 8. Verificar instalação
python verify_project.py

# 9. Testar exemplos
python examples/professional_usage.py

# 10. Pronto! 🎉
```

---

## Recursos Adicionais

- 📚 **Documentação Oficial:** https://docs.python.org/3/
- 🎓 **Tutorial Python:** https://docs.python.org/3/tutorial/
- 📦 **PyPI (Repositório de Pacotes):** https://pypi.org/
- 💡 **Python no Windows:** https://docs.python.org/3/using/windows.html

---

## Próximos Passos Após Instalação

1. ✅ **Leia o QUICKSTART.md** para exemplos rápidos
2. ✅ **Execute os exemplos** em `examples/`
3. ✅ **Explore a documentação** em `ARCHITECTURE.md`
4. ✅ **Teste com seus arquivos DOCX**
5. ✅ **Contribua com o projeto!**

---

**Boa sorte! Se tiver dúvidas, consulte este guia ou abra uma issue! 🚀**

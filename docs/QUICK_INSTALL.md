# 🚀 Início Rápido - 3 Minutos

## ⚡ Setup Express (Windows)

### 1️⃣ Instalar Python

**Opção mais fácil:** Microsoft Store

1. Pressione `Win + S`
2. Digite "Microsoft Store"
3. Busque "Python 3.12"
4. Clique "Instalar"
5. Pronto! ✅

### 2️⃣ Instalar o Projeto

Abra o PowerShell no diretório do projeto e execute:

```powershell
.\setup.ps1
```

**Ou use o Batch:**

```cmd
setup.bat
```

### 3️⃣ Testar

```powershell
# Ativar ambiente
.\venv\Scripts\Activate.ps1

# Executar exemplo
python examples\professional_usage.py
```

---

## 📝 Uso Básico

### Converter um arquivo

```python
from src.converter import DocxToMarkdownConverter

converter = DocxToMarkdownConverter()
result = converter.convert_file("documento.docx")

if result.is_success:
    print(f"✓ Convertido: {result.output_path}")
```

### Via linha de comando

```bash
python -m src.cli documento.docx
```

---

## 🆘 Problemas?

### Python não encontrado

1. Instale via Microsoft Store ou [python.org](https://python.org)
2. Feche e reabra o terminal
3. Tente novamente

### Erro ao executar script

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Erro ao instalar pacotes

```bash
python -m pip install --upgrade pip
pip install docling python-docx
```

---

## 📚 Próximos Passos

1. ✅ Leia [QUICKSTART.md](QUICKSTART.md) - Guia completo
2. ✅ Veja [ARCHITECTURE.md](ARCHITECTURE.md) - Entenda a arquitetura
3. ✅ Execute `examples/` - Explore os exemplos
4. ✅ Teste com seus arquivos DOCX!

---

**Tudo pronto! Divirta-se convertendo! 🎉**

# 📄 Docum## ✨ Características Principais

### 🎯 **Interface Interativa de Seleção** (v3.1.0) 🆕
- 🖱️ **Interface Gráfica (GUI)**: Seleção visual com tkinter
- ⌨️ **Interface CLI**: Fallback automático para linha de comando
- 🎯 **Auto-seleção**: Seleção automática para arquivo único
- 📁 **Detecção Inteligente**: Busca recursiva com eliminação de duplicatas
- 🚫 **Filtragem Automática**: Remove templates e arquivos temporários
- 🔄 **Fallback Robusto**: GUI → CLI → Error handling completo

### 🎯 Múltiplos Tipos de Conversão
- 📝 **Markdown Básico**: Conversão simples e rápida
- 🎨 **Markdown Avançado**: Com extração de imagens e formatação aprimorada
- 🏆 **Markdown Premium**: Galerias organizadas e índices de figuras
- 🎯 **Markdown Ultra-Fiel**: Preservação máxima do posicionamento original
- 📄 **PDF**: Conversão para formato PDF com múltiplas estratégias
- 🔄 **Universal**: Conversão para múltiplos formatos simultaneamenterter - DOCX to Markdown & PDF

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Docling](https://img.shields.io/badge/Powered%20by-Docling-orange.svg)](https://github.com/DS4SD/docling)
[![Multi-Format](https://img.shields.io/badge/Output-Markdown%20%7C%20PDF-brightgreen.svg)]()
[![Image Support](https://img.shields.io/badge/Images-Extraction%20%7C%20Positioning-blue.svg)]()

Um conversor **profissional e enterprise-ready** de arquivos DOCX para múltiplos formatos (Markdown, PDF), desenvolvido seguindo **Clean Code**, **SOLID principles** e **Design Patterns**. Esta ferramenta oferece **5 níveis diferentes de conversão** com preservação avançada de formatação, extração inteligente de imagens e posicionamento fiel ao documento original.

## ✨ Características Principais

### 🎯 Múltiplos Tipos de Conversão
- � **Markdown Básico**: Conversão simples e rápida
- 🎨 **Markdown Avançado**: Com extração de imagens e formatação aprimorada
- 🏆 **Markdown Premium**: Galerias organizadas e índices de figuras
- 🎯 **Markdown Ultra-Fiel**: Preservação máxima do posicionamento original
- 📄 **PDF**: Conversão para formato PDF com múltiplas estratégias
- 🔄 **Universal**: Conversão para múltiplos formatos simultaneamente

### 🖼️ Processamento Avançado de Imagens
- 🔍 **Extração Inteligente**: 31+ imagens extraídas com qualidade preservada
- � **Posicionamento Fiel**: Imagens posicionadas exatamente como no original
- 🎨 **Galerias Organizadas**: Índices e galerias profissionais
- 📱 **Nomeação Inteligente**: Figuras numeradas e organizadas
- 🔗 **Referências Funcionais**: Links e numeração preservados

### ⚡ Performance e Flexibilidade
- 🚀 **Conversão de Alta Performance**: Utiliza Docling e python-docx
- 📦 **Conversão em Lote**: ProcessingPoolExecutor para máxima eficiência
- 🔄 **Busca Recursiva**: Processa diretórios e subdiretórios
- 🎯 **Fallback Inteligente**: Múltiplas estratégias de conversão
- 📊 **Progress Reporting**: Acompanhamento em tempo real detalhado
- 📈 **Estatísticas Avançadas**: Análise completa com relatórios HTML

### 🏗️ Arquitetura Profissional
- ✅ **SOLID Principles**: Código manutenível e extensível
- ✅ **Design Patterns**: Strategy, Chain of Responsibility, Factory, Dependency Injection
- ✅ **Clean Code**: Nomes significativos, funções focadas, código auto-documentado
- ✅ **Type Safety**: Type hints completos e validação em runtime
- ✅ **Immutability**: Configurações e resultados imutáveis
- ✅ **Testability**: 100% testável com dependency injection
- ✅ **Extensibility**: Fácil adicionar novos conversores e validadores
- ✅ **Error Handling**: Tratamento robusto com resultados tipados

## 📋 Requisitos

- **Python 3.9 ou superior** → [Guia de Instalação](INSTALL_PYTHON.md) 🐍
- Windows, Linux ou macOS
- pip (gerenciador de pacotes Python)

## 🔧 Instalação Rápida

### Opção 1: Setup Automático (Windows) ⭐ Recomendado

```powershell
# Execute o script de setup
.\setup.ps1

# Ou use o batch
.\setup.bat
```

O script irá:
- ✅ Verificar Python
- ✅ Criar ambiente virtual
- ✅ Instalar dependências
- ✅ Verificar instalação

### Opção 2: Instalação Manual

#### Passo 1: Verificar Python

```bash
python --version
# Deve mostrar Python 3.9 ou superior
```

**Não tem Python?** → Veja [docs/INSTALL_PYTHON.md](docs/INSTALL_PYTHON.md)

#### Passo 2: Criar ambiente virtual (recomendado)

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar (Windows)
.\venv\Scripts\Activate.ps1
# ou
venv\Scripts\activate.bat

# Ativar (Linux/Mac)
source venv/bin/activate
```

#### Passo 3: Instalar dependências

```bash
# Atualizar pip
pip install --upgrade pip

# Instalar dependências principais
pip install docling python-docx

# Ou instalar tudo do requirements.txt
pip install -r requirements.txt
```

#### Passo 4: Verificar instalação

```bash
python scripts/verify_project.py
```

### Opção 3: Instalação como pacote

```bash
pip install -e .
```

## 🎯 Tipos de Conversão Disponíveis

### 📝 Conversão Básica (Fallback)
**Script**: `convert_fallback.py`

Conversão simples e confiável usando python-docx:
- ✅ Texto e formatação básica
- ✅ Tabelas simples
- ✅ Estrutura de parágrafos
- ⚠️ Imagens no final do documento

```python
# Uso básico
python converters/convert_fallback.py
```

### 🎨 Conversão Avançada com Imagens
**Script**: `advanced_markdown_converter.py`

Conversão aprimorada com extração de imagens:
- ✅ Extração automática de 31+ imagens
- ✅ Formatação avançada de texto
- ✅ Preservação de estrutura
- ✅ Imagens organizadas por seção

```python
# Conversão avançada
python converters/advanced_markdown_converter.py
```

### 🏆 Conversão Premium com Galerias
**Script**: `premium_markdown_converter.py`

Conversão de alta qualidade com recursos premium:
- ✅ Galerias de imagens organizadas
- ✅ Índice automático de figuras
- ✅ Metadados e estatísticas
- ✅ Nomenclatura inteligente (fig_01.png, fig_02.png...)
- ✅ Relatórios de conversão

```python
# Conversão premium
python converters/premium_markdown_converter.py
```

### 🎯 Conversão Ultra-Fiel (Recomendada)
**Script**: `ultra_faithful_markdown_converter.py`

Máxima fidelidade ao documento original:
- 🎯 **Posicionamento exato** das figuras como no original
- 🎯 **Contexto preservado** - imagens aparecem junto ao texto relacionado
- 🎯 **Referências funcionais** - numeração e links corretos
- 🎯 **95%+ de fidelidade** ao layout original
- 🎯 **Mapeamento completo** de relacionamentos XML

```python
# Conversão ultra-fiel (RECOMENDADA)
python converters/ultra_faithful_markdown_converter.py
```

### 📄 Conversão para PDF
**Scripts**: `convert_to_pdf.py`, `convert_to_pdf_batch.py`

Conversão para formato PDF com múltiplas estratégias:
- 📄 Conversão direta DOCX → PDF
- 📄 Fallback via python-docx + reportlab
- 📄 Suporte a conversão em lote
- 📄 Preservação de formatação

```python
# PDF simples
python converters/convert_to_pdf.py

# PDF em lote
python converters/convert_to_pdf_batch.py
```

### 🔄 Conversão Universal
**Script**: `universal_converter.py`

Conversor unificado para múltiplos formatos:
- 🔄 Markdown, PDF ou ambos simultaneamente
- 🔄 Interface CLI intuitiva
- 🔄 Relatórios consolidados
- 🔄 Configuração flexível

```python
# Conversão universal
python converters/universal_converter.py
```

## 🚀 Uso

### 1. Interface de Linha de Comando (CLI)

#### Converter um único arquivo

```bash
python -m src.cli exemplo.docx
```

#### Converter com caminho de saída customizado

```bash
python -m src.cli exemplo.docx -o saida/arquivo.md
```

#### Conversão em lote

```bash
python -m src.cli --batch ./documentos --output-dir ./markdown
```

#### Conversão recursiva

```bash
python -m src.cli --batch ./documentos -r --output-dir ./markdown
```

#### Usando o comando instalado

Se você instalou o pacote, pode usar o comando `docx2md`:

```bash
docx2md exemplo.docx
docx2md --batch ./documentos -r
```

### 2. Uso Programático (Python API)

#### Exemplo Básico

```python
from src.converter import DocxToMarkdownConverter

# Inicializar o conversor
converter = DocxToMarkdownConverter()

# Converter um arquivo
output_path = converter.convert_file("exemplo.docx")
print(f"Arquivo convertido: {output_path}")
```

#### Exemplo com Diretório de Saída

```python
from src.converter import DocxToMarkdownConverter

# Inicializar com diretório de saída
converter = DocxToMarkdownConverter(output_dir="markdown_files")

# Converter arquivo
output_path = converter.convert_file("exemplo.docx")
```

#### Conversão em Lote

```python
from src.converter import DocxToMarkdownConverter

converter = DocxToMarkdownConverter(output_dir="convertidos")

# Converter todos os arquivos .docx em um diretório
arquivos_convertidos = converter.convert_batch(
    input_dir="documentos",
    pattern="*.docx",
    recursive=True
)

print(f"Convertidos {len(arquivos_convertidos)} arquivos")
```

#### Tratamento de Erros

```python
from src.converter import DocxToMarkdownConverter
from src.exceptions import ConversionError, FileNotFoundError

converter = DocxToMarkdownConverter()

try:
    output = converter.convert_file("exemplo.docx")
    print(f"Sucesso: {output}")
except FileNotFoundError as e:
    print(f"Arquivo não encontrado: {e}")
except ConversionError as e:
    print(f"Erro na conversão: {e}")
```

## 📁 Estrutura do Projeto

```
document-converter/
├── src/
│   ├── __init__.py          # Inicialização do pacote
│   ├── converter.py         # Lógica principal de conversão
│   ├── cli.py               # Interface de linha de comando
│   ├── logger.py            # Configuração de logging
│   └── exceptions.py        # Exceções customizadas
├── examples/
│   ├── basic_usage.py       # Exemplos básicos
│   └── advanced_usage.py    # Exemplos avançados
├── tests/
│   └── test_converter.py    # Testes unitários
├── requirements.txt         # Dependências do projeto
├── setup.py                 # Configuração de instalação
├── .gitignore              # Arquivos ignorados pelo Git
├── LICENSE                 # Licença MIT
└── README.md               # Esta documentação
```

## 🧪 Testes

Execute os testes unitários:

```bash
python -m pytest tests/
```

Ou usando unittest:

```bash
python -m unittest discover tests
```

## 📖 Exemplos Adicionais

Veja os arquivos na pasta `examples/` para mais exemplos de uso:

- `basic_usage.py`: Exemplos de uso básico
- `advanced_usage.py`: Exemplos avançados com tratamento de erros e workflows complexos

Execute os exemplos:

```bash
python examples/basic_usage.py
python examples/advanced_usage.py
```

## 🎯 Opções da CLI

```
usage: cli.py [-h] [-o OUTPUT] [--output-dir OUTPUT_DIR] [--batch] 
              [-r] [--pattern PATTERN] [-v] [--version] input

Argumentos:
  input                 Arquivo DOCX de entrada ou diretório (com --batch)

Opções:
  -h, --help           Mostra esta mensagem de ajuda
  -o, --output         Caminho do arquivo Markdown de saída
  --output-dir         Diretório de saída para arquivos convertidos
  --batch              Conversão em lote de todos os arquivos DOCX
  -r, --recursive      Busca recursiva em subdiretórios
  --pattern            Padrão de arquivo para conversão em lote (padrão: *.docx)
  -v, --verbose        Habilita saída detalhada
  --version            Mostra a versão do programa
```

## 🐛 Tratamento de Erros

O conversor inclui exceções customizadas para melhor tratamento de erros:

- `DocumentConverterError`: Exceção base
- `ConversionError`: Falha na conversão
- `FileNotFoundError`: Arquivo ou diretório não encontrado
- `InvalidFormatError`: Formato de arquivo não suportado
- `ConfigurationError`: Configuração inválida

## 📝 Logging

O sistema de logging pode ser configurado:

```python
from src.logger import get_logger
import logging

# Logger customizado
logger = get_logger(
    __name__,
    level=logging.DEBUG,
    log_file="logs/converter.log"
)
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/NovaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/NovaFeature`)
5. Abrir um Pull Request

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🙏 Agradecimentos

- [Docling](https://github.com/DS4SD/docling) - Biblioteca de conversão de documentos
- Comunidade Python pela excelente documentação e ferramentas

## 📧 Contato

Para questões, sugestões ou problemas, abra uma [issue](https://github.com/yourusername/document-converter/issues) no GitHub.

---

**Desenvolvido com ❤️ usando Python e Docling**
- ✅ Processamento em lote de múltiplos arquivos
- ✅ Logging detalhado
- ✅ Tratamento robusto de erros

## 📋 Requisitos

- Python 3.8+
- Docling

## 🔧 Instalação

```bash
pip install -r requirements.txt
```

## 📖 Uso

### Converter um único arquivo

```bash
python src/main.py input.docx -o output.md
```

### Converter múltiplos arquivos

```bash
python src/main.py file1.docx file2.docx file3.docx -o output_dir/
```

### Converter todos os arquivos DOCX em um diretório

```bash
python src/main.py input_dir/ -o output_dir/
```

## 🏗️ Arquitetura

```
document-converter/
├── src/
│   ├── __init__.py
│   ├── main.py              # Ponto de entrada CLI
│   ├── converter.py         # Lógica principal de conversão
│   ├── config.py            # Configurações
│   └── utils/
│       ├── __init__.py
│       ├── file_handler.py  # Manipulação de arquivos
│       └── logger.py        # Sistema de logging
├── tests/
│   ├── __init__.py
│   └── test_converter.py
├── examples/
│   └── sample.docx
├── requirements.txt
└── README.md
```

## 🧪 Testes

```bash
python -m pytest tests/
```

## 📝 Licença

MIT License

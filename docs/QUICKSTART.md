# Quick Start Guide - v3.0

## 🚀 Primeiros Passos em 5 Minutos

### 1. Instalação Rápida

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/document-converter.git
cd document-converter

# Instale as dependências
pip install docling python-docx docx2pdf reportlab

# Ou instale tudo de uma vez
pip install -r requirements.txt
```

### 2. Escolha seu Tipo de Conversão

#### 🎯 Conversão Ultra-Fiel (Recomendada)
Para máxima fidelidade ao documento original:

```python
# Execute o conversor ultra-fiel
python ultra_faithful_markdown_converter.py
```

**Resultado**: 95%+ de fidelidade, imagens posicionadas exatamente como no original

#### 🏆 Conversão Premium
Para galerias organizadas e relatórios profissionais:

```python
# Execute o conversor premium
python premium_markdown_converter.py
```

**Resultado**: Galerias de imagens, índices automáticos, relatórios detalhados

#### 🎨 Conversão Avançada
Para extração inteligente de imagens:

```python
# Execute o conversor avançado
python advanced_markdown_converter.py
```

**Resultado**: 31+ imagens extraídas, formatação aprimorada

#### 📄 Conversão para PDF
Para formato PDF:

```python
# PDF único
python convert_to_pdf.py

# PDF em lote
python convert_to_pdf_batch.py
```

#### 🔄 Conversão Universal
Para múltiplos formatos simultaneamente:

```python
# Execute o conversor universal
python universal_converter.py
```

### 3. Conversão Rápida com API Original

#### Via Python:

```python
from pathlib import Path
from src.converter import DocxToMarkdownConverter

# Crie o conversor
converter = DocxToMarkdownConverter()

# Converta um arquivo
result = converter.convert_file("meu_documento.docx")

# Verifique o resultado
if result.is_success:
    print(f"✓ Sucesso! Arquivo salvo em: {result.output_path}")
    print(f"  Tempo de processamento: {result.processing_time:.2f}s")
else:
    print(f"✗ Erro: {result.error_message}")
```

#### Via CLI:

```bash
# Converter um arquivo
python -m src.cli meu_documento.docx

# Converter com saída customizada
python -m src.cli input.docx -o output/resultado.md

# Converter diretório inteiro
python -m src.cli --batch ./documentos --output-dir ./markdown
```

### 3. Exemplos Comuns

#### Converter com Configuração Personalizada

```python
from src.config import ConverterConfig
from src.converter import DocxToMarkdownConverter

# Configure como você precisa
config = ConverterConfig(
    output_dir=Path("meus_markdowns"),
    max_workers=8,  # Processamento paralelo
    overwrite_existing=True
)

# Use a configuração
converter = DocxToMarkdownConverter(config=config)
result = converter.convert_file("documento.docx")
```

#### Conversão em Lote com Estatísticas

```python
from src.converter import DocxToMarkdownConverter

converter = DocxToMarkdownConverter()

# Converta múltiplos arquivos
batch_result = converter.convert_batch(
    input_dir="documentos/",
    pattern="*.docx",
    recursive=True,
    parallel=True  # Mais rápido!
)

# Veja as estatísticas
print(f"📊 Resultados:")
print(f"  Total: {batch_result.total_files}")
print(f"  Sucesso: {batch_result.successful_conversions}")
print(f"  Falhas: {batch_result.failed_conversions}")
print(f"  Taxa de sucesso: {batch_result.success_rate:.1f}%")
```

#### Tratamento de Erros

```python
converter = DocxToMarkdownConverter()

# Processar múltiplos arquivos com tratamento de erros
files = ["doc1.docx", "doc2.docx", "doc3.docx"]

for file in files:
    result = converter.convert_file(file)
    
    if result.is_success:
        print(f"✓ {file} convertido com sucesso")
    else:
        print(f"✗ {file} falhou: {result.error_message}")
```

### 4. Exemplos Avançados

#### Modo Silencioso (Sem Output)

```python
from src.progress import SilentProgressReporter

converter = DocxToMarkdownConverter(
    progress_reporter=SilentProgressReporter()
)

# Conversão sem output no console
batch_result = converter.convert_batch("documentos/")
```

#### Obter Estatísticas Detalhadas

```python
converter = DocxToMarkdownConverter()
batch_result = converter.convert_batch("documentos/")

# Estatísticas completas
stats = converter.get_statistics(batch_result)

print(f"Tempo médio por arquivo: {stats['average_time_per_file_seconds']:.2f}s")
print(f"Tamanho total de saída: {stats['total_output_size_formatted']}")
```

#### Filtrar Resultados

```python
batch_result = converter.convert_batch("documentos/")

# Apenas sucessos
for result in batch_result.successful_results:
    print(f"✓ {result.input_path.name} -> {result.output_path.name}")

# Apenas falhas
for result in batch_result.failed_results:
    print(f"✗ {result.input_path.name}: {result.error_message}")
```

## 📚 Próximos Passos

### Ler a Documentação Completa

- **[README.md](README.md)** - Documentação completa
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Entenda a arquitetura
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Como contribuir

### Explorar Exemplos

```bash
# Exemplos básicos
python examples/basic_usage.py

# Exemplos avançados
python examples/advanced_usage.py

# Exemplos profissionais
python examples/professional_usage.py
```

### Executar Testes

```bash
# Todos os testes
pytest

# Com cobertura
pytest --cov=src --cov-report=html

# Testes profissionais
pytest tests/test_professional.py -v
```

## 🎯 Casos de Uso Comuns

### 1. Converter Documentação de Projeto

```python
converter = DocxToMarkdownConverter(
    config=ConverterConfig(output_dir=Path("docs/markdown"))
)

batch_result = converter.convert_batch(
    "project_docs/",
    recursive=True
)
```

### 2. Pipeline de Processamento

```python
from pathlib import Path

def process_documents(input_dir: Path, output_dir: Path):
    """Pipeline completo de processamento"""
    
    config = ConverterConfig(
        output_dir=output_dir,
        max_workers=8,
        overwrite_existing=False
    )
    
    converter = DocxToMarkdownConverter(config=config)
    
    batch_result = converter.convert_batch(
        input_dir=input_dir,
        recursive=True,
        parallel=True
    )
    
    # Gerar relatório
    stats = converter.get_statistics(batch_result)
    
    report = f"""
    # Relatório de Conversão
    
    - Total de arquivos: {stats['total_files']}
    - Conversões bem-sucedidas: {stats['successful']}
    - Falhas: {stats['failed']}
    - Taxa de sucesso: {stats['success_rate_percent']:.1f}%
    - Tempo total: {stats['total_processing_time_seconds']:.2f}s
    """
    
    (output_dir / "report.md").write_text(report)
    
    return batch_result

# Usar o pipeline
result = process_documents(
    input_dir=Path("input_docs"),
    output_dir=Path("output_markdown")
)
```

### 3. Integração com Outras Ferramentas

```python
import logging
from src.logger import get_logger
from src.config import ConverterConfig, LogLevel

# Configurar logging customizado
logger = get_logger(
    __name__,
    level=logging.INFO,
    log_file="conversion.log"
)

# Converter com logging
config = ConverterConfig(
    log_level=LogLevel.DEBUG,
    log_file=Path("logs/detailed.log")
)

converter = DocxToMarkdownConverter(config=config)
result = converter.convert_file("document.docx")
```

## 💡 Dicas e Truques

### Performance

- Use `parallel=True` para conversões em lote
- Ajuste `max_workers` baseado nos cores da CPU
- Para muitos arquivos pequenos, aumente `batch_size`

### Debugging

- Use `LogLevel.DEBUG` para ver detalhes
- Habilite `log_file` para persistir logs
- Use `SilentProgressReporter` em ambientes automatizados

### Boas Práticas

- Sempre verifique `result.is_success`
- Use `BatchConversionResult` para estatísticas
- Mantenha configurações em objetos `ConverterConfig`

## 🆘 Problemas Comuns

### Arquivo não encontrado

```python
result = converter.convert_file("arquivo.docx")
if result.is_failure:
    print(result.error_message)  # "File does not exist: arquivo.docx"
```

### Permissão negada

```python
# Use configuração que não sobrescreve
config = ConverterConfig(overwrite_existing=False)
converter = DocxToMarkdownConverter(config=config)
```

### Performance lenta

```python
# Use processamento paralelo
config = ConverterConfig(max_workers=8)
converter = DocxToMarkdownConverter(config=config)

batch_result = converter.convert_batch(
    "large_directory/",
    parallel=True  # Importante!
)
```

---

**Pronto para começar! 🎉**

Se tiver dúvidas, consulte [README.md](README.md) ou abra uma issue!

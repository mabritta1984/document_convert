# Contributing Guide

## 🤝 Como Contribuir

Obrigado pelo interesse em contribuir! Este guia vai ajudá-lo a começar.

## 🛠️ Configuração do Ambiente

### 1. Fork e Clone

```bash
git clone https://github.com/seu-usuario/document-converter.git
cd document-converter
```

### 2. Criar Ambiente Virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
pip install -e .  # Instalar em modo desenvolvimento
```

## 📝 Padrões de Código

### Style Guide

- Seguimos **PEP 8** e **PEP 257**
- Use **type hints** em todas as funções
- Docstrings em formato Google
- Máximo 100 caracteres por linha

### Formatação

```bash
# Formatar código com Black
black src/ tests/ examples/

# Verificar com flake8
flake8 src/ tests/

# Type checking com mypy
mypy src/
```

## 🧪 Testes

### Executar Testes

```bash
# Todos os testes
pytest

# Com cobertura
pytest --cov=src --cov-report=html

# Testes específicos
pytest tests/test_converter.py -v
```

### Escrever Novos Testes

- Adicione testes em `tests/`
- Use naming: `test_<functionality>`
- Mínimo 80% de cobertura

## 🏗️ Arquitetura

Antes de contribuir, leia [ARCHITECTURE.md](ARCHITECTURE.md) para entender:

- Princípios SOLID aplicados
- Design Patterns utilizados
- Estrutura modular

## ✨ Tipos de Contribuição

### 1. Reportar Bugs

Abra uma issue com:
- Descrição clara do bug
- Passos para reproduzir
- Comportamento esperado vs atual
- Versão do Python e SO

### 2. Sugerir Features

Issues com:
- Descrição da funcionalidade
- Casos de uso
- Proposta de implementação

### 3. Pull Requests

#### Checklist antes do PR:

- [ ] Código formatado com Black
- [ ] Testes passando
- [ ] Novos testes adicionados
- [ ] Docstrings atualizadas
- [ ] CHANGELOG.md atualizado
- [ ] Type hints completos

#### Processo:

1. Criar branch: `git checkout -b feature/nome-feature`
2. Fazer commits descritivos
3. Push: `git push origin feature/nome-feature`
4. Abrir Pull Request

## 📖 Documentação

### Docstrings

```python
def convert_file(self, input_path: Path) -> ConversionResult:
    """
    Convert a single DOCX file to Markdown.
    
    This method validates the input, converts using the configured
    strategy, and writes the output.
    
    Args:
        input_path: Path to the DOCX file to convert
        
    Returns:
        ConversionResult with conversion details
        
    Raises:
        ConversionError: If conversion fails
        
    Example:
        >>> result = converter.convert_file("doc.docx")
        >>> print(result.is_success)
        True
    """
```

## 🎯 Boas Práticas

### 1. Adicionar Nova Estratégia de Conversão

```python
# src/strategies.py

class MyNewStrategy(IConversionStrategy):
    """My new conversion strategy"""
    
    def convert(self, input_path: Path) -> str:
        # Implementação
        pass
    
    def get_supported_extensions(self) -> list[str]:
        return ['.docx', '.doc']

# Registrar no factory
# ConversionStrategyFactory.register('mynew', MyNewStrategy)
```

### 2. Adicionar Novo Validador

```python
# src/validators.py

class MyCustomValidator(BaseFileValidator):
    """Custom file validator"""
    
    def _validate_impl(self, file_path: Path) -> tuple[bool, str]:
        # Lógica de validação
        if some_condition:
            return False, "Validation failed"
        return True, ""
```

### 3. Seguir SOLID

- **SRP**: Uma classe, uma responsabilidade
- **OCP**: Aberto para extensão, fechado para modificação
- **LSP**: Subtipos substituem tipos base
- **ISP**: Interfaces pequenas e focadas
- **DIP**: Dependa de abstrações

## 🐛 Debugging

### Ativar Debug Logging

```python
from src.config import ConverterConfig, LogLevel

config = ConverterConfig(
    log_level=LogLevel.DEBUG,
    log_file=Path("debug.log")
)
```

## 📊 Performance

### Profiling

```bash
python -m cProfile -o profile.stats examples/basic_usage.py
python -m pstats profile.stats
```

## 🔍 Code Review

Revisores vão verificar:

- [ ] Arquitetura e design
- [ ] Testes e cobertura
- [ ] Documentação
- [ ] Performance
- [ ] Compatibilidade

## 📜 Licença

Ao contribuir, você concorda que suas contribuições serão licenciadas sob a licença MIT.

## 💬 Dúvidas?

Abra uma issue com a tag `question` ou entre em contato!

---

**Obrigado por contribuir! 🎉**

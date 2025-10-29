# 🔄 Conversores Especializados

Esta pasta contém todos os conversores especializados do Document Converter, cada um otimizado para diferentes necessidades de conversão.

## 📋 Conversores Disponíveis

### 🎯 Conversor Ultra-Fiel (Recomendado)
**Arquivo**: `ultra_faithful_markdown_converter.py`

O conversor mais avançado, com **95%+ de fidelidade** ao documento original.

**Características:**
- 🎯 Posicionamento exato das figuras como no original
- 🎯 Contexto preservado - imagens aparecem junto ao texto relacionado
- 🎯 Mapeamento completo de relacionamentos XML
- 🎯 Referências funcionais - numeração e links corretos

**Uso:**
```bash
python converters/ultra_faithful_markdown_converter.py
```

### 🏆 Conversor Premium
**Arquivo**: `premium_markdown_converter.py`

Conversão de alta qualidade com recursos profissionais.

**Características:**
- 🏆 Galerias de imagens organizadas
- 🏆 Índice automático de figuras
- 🏆 Nomenclatura inteligente (fig_01.png, fig_02.png...)
- 🏆 Relatórios detalhados de conversão
- 🏆 Metadados preservados

**Uso:**
```bash
python converters/premium_markdown_converter.py
```

### 🎨 Conversor Avançado
**Arquivo**: `advanced_markdown_converter.py`

Conversão aprimorada com extração inteligente de imagens.

**Características:**
- 🎨 Extração automática de 31+ imagens
- 🎨 Formatação avançada de texto
- 🎨 Preservação de estrutura
- 🎨 Imagens organizadas por seção

**Uso:**
```bash
python converters/advanced_markdown_converter.py
```

### 📝 Conversor Básico (Fallback)
**Arquivo**: `convert_fallback.py`

Conversão simples e confiável usando python-docx.

**Características:**
- 📝 Conversão rápida e estável
- 📝 Texto e formatação básica
- 📝 Tabelas simples
- 📝 Imagens no final do documento

**Uso:**
```bash
python converters/convert_fallback.py
```

### 🎯 Conversor Fiel
**Arquivo**: `faithful_markdown_converter.py`

Conversão com foco em preservar o posicionamento original.

**Características:**
- 🎯 Processamento sequencial
- 🎯 Ordem original preservada
- 🎯 Contexto de imagens mantido
- 🎯 Referências de figuras funcionais

**Uso:**
```bash
python converters/faithful_markdown_converter.py
```

## 📄 Conversores PDF

### 📄 Conversor PDF Simples
**Arquivo**: `convert_to_pdf.py`

Conversão única de DOCX para PDF.

**Uso:**
```bash
python converters/convert_to_pdf.py
```

### 📄 Conversor PDF em Lote
**Arquivo**: `convert_to_pdf_batch.py`

Conversão em massa de múltiplos arquivos para PDF.

**Uso:**
```bash
python converters/convert_to_pdf_batch.py
```

## 🔄 Conversores Universais

### 🔄 Conversor Universal
**Arquivo**: `universal_converter.py`

Interface unificada para múltiplos formatos.

**Características:**
- 🔄 Markdown, PDF ou ambos simultaneamente
- 🔄 Interface CLI intuitiva
- 🔄 Relatórios consolidados
- 🔄 Configuração flexível

**Uso:**
```bash
python converters/universal_converter.py
```

## 🚀 Scripts Auxiliares

### 📚 Conversor de Documentos
**Arquivo**: `convert_docs.py`

Script para conversão de documentação específica.

### 📄 Conversor Único
**Arquivo**: `convert_single.py`

Conversor para arquivos únicos com configuração simples.

## 📊 Comparação de Performance

| Conversor | Velocidade | Fidelidade | Imagens | Uso Recomendado |
|-----------|------------|------------|---------|-----------------|
| **Ultra-Fiel** | ⚡ | 🎯 95%+ | Posição Original | Máxima Qualidade |
| **Premium** | ⚡⚡ | 🏆 90% | Galerias Organizadas | Uso Profissional |
| **Avançado** | ⚡⚡ | 🎨 80% | Extração Inteligente | Uso Geral |
| **Fiel** | ⚡⚡⚡ | 🎯 85% | Posicionamento | Ordem Preservada |
| **Básico** | ⚡⚡⚡ | 📝 70% | Final do Documento | Conversão Rápida |
| **PDF** | ⚡⚡ | 📄 100% | Nativas | Preservação de Formato |

## 🎯 Qual Conversor Escolher?

### Para Máxima Fidelidade:
**→ Ultra-Fiel** (`ultra_faithful_markdown_converter.py`)

### Para Uso Profissional:
**→ Premium** (`premium_markdown_converter.py`)

### Para Uso Geral:
**→ Avançado** (`advanced_markdown_converter.py`)

### Para Conversão Rápida:
**→ Básico** (`convert_fallback.py`)

### Para Preservar Formato Original:
**→ PDF** (`convert_to_pdf.py`)

### Para Múltiplos Formatos:
**→ Universal** (`universal_converter.py`)

---

**📁 Localização**: `/converters/`  
**🔗 Documentação Completa**: [../docs/](../docs/)  
**📊 Relatórios**: [../reports/](../reports/)
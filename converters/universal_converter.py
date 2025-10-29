#!/usr/bin/env python3
"""
Conversor Universal de Documentos - DOCX para Markdown e PDF
Extensão da aplicação Document Converter com suporte a múltiplos formatos de saída
"""

import sys
from pathlib import Path
import time
import argparse
from typing import Optional, List, Tuple
from enum import Enum

# Adicionar o diretório raiz ao path para imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import ConverterConfig, ConversionResult, BatchConversionResult
from src.logger import get_logger

logger = get_logger(__name__)

class OutputFormat(Enum):
    """Formatos de saída suportados"""
    MARKDOWN = "markdown"
    PDF = "pdf"
    BOTH = "both"

class UniversalDocumentConverter:
    """
    Conversor universal que suporta múltiplos formatos de saída
    """
    
    def __init__(self, config: Optional[ConverterConfig] = None):
        """Inicializar o conversor universal"""
        self.config = config or ConverterConfig()
        logger.info("UniversalDocumentConverter initialized")
    
    def convert_file(self, input_path: Path, output_format: OutputFormat, 
                    output_path: Optional[Path] = None) -> List[ConversionResult]:
        """Converter um arquivo para o(s) formato(s) especificado(s)"""
        
        results = []
        
        if output_format in [OutputFormat.MARKDOWN, OutputFormat.BOTH]:
            result = self._convert_to_markdown(input_path, output_path)
            results.append(result)
        
        if output_format in [OutputFormat.PDF, OutputFormat.BOTH]:
            result = self._convert_to_pdf(input_path, output_path)
            results.append(result)
        
        return results
    
    def convert_batch(self, input_dir: Path, output_format: OutputFormat, 
                     pattern: str = "*.docx") -> BatchConversionResult:
        """Converter múltiplos arquivos para o(s) formato(s) especificado(s)"""
        
        input_dir = Path(input_dir)
        docx_files = list(input_dir.glob(pattern))
        
        if not docx_files:
            logger.warning(f"No DOCX files found in {input_dir}")
            return BatchConversionResult()
        
        logger.info(f"Found {len(docx_files)} DOCX files to convert")
        
        all_results = []
        start_time = time.time()
        
        for i, file_path in enumerate(docx_files, 1):
            print(f"🔄 Convertendo ({i}/{len(docx_files)}): {file_path.name}")
            
            file_results = self.convert_file(file_path, output_format)
            all_results.extend(file_results)
            
            # Mostrar resultados para este arquivo
            for result in file_results:
                if result.is_success:
                    format_name = "MD" if result.output_path.suffix == ".md" else "PDF"
                    print(f"   ✅ {format_name}: {result.output_path.name}")
                else:
                    format_name = "MD" if ".md" in str(result.error_message) else "PDF"
                    print(f"   ❌ {format_name}: {result.error_message}")
        
        total_time = time.time() - start_time
        
        return BatchConversionResult(
            results=all_results,
            total_processing_time=total_time
        )
    
    def _convert_to_markdown(self, input_path: Path, output_path: Optional[Path] = None) -> ConversionResult:
        """Converter para Markdown usando python-docx"""
        
        start_time = time.time()
        input_path = Path(input_path)
        
        # Determinar caminho de saída
        if output_path is None:
            if self.config.output_dir:
                output_path = self.config.output_dir / f"{input_path.stem}.md"
            else:
                output_path = input_path.parent / f"{input_path.stem}.md"
        else:
            output_path = Path(output_path).with_suffix('.md')
        
        # Criar diretório de saída
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            from docx import Document
            import re
            
            # Carregar documento
            doc = Document(input_path)
            markdown_content = []
            
            # Processar parágrafos
            for paragraph in doc.paragraphs:
                text = paragraph.text.strip()
                if not text:
                    markdown_content.append("")
                    continue
                
                # Detectar nível de cabeçalho baseado no estilo
                style_name = paragraph.style.name.lower()
                
                if 'heading 1' in style_name or 'título 1' in style_name:
                    markdown_content.append(f"# {text}")
                elif 'heading 2' in style_name or 'título 2' in style_name:
                    markdown_content.append(f"## {text}")
                elif 'heading 3' in style_name or 'título 3' in style_name:
                    markdown_content.append(f"### {text}")
                elif 'heading 4' in style_name or 'título 4' in style_name:
                    markdown_content.append(f"#### {text}")
                elif 'heading 5' in style_name or 'título 5' in style_name:
                    markdown_content.append(f"##### {text}")
                elif 'heading 6' in style_name or 'título 6' in style_name:
                    markdown_content.append(f"###### {text}")
                else:
                    markdown_content.append(text)
                
                markdown_content.append("")
            
            # Processar tabelas
            for table in doc.tables:
                markdown_content.append("")
                
                if len(table.rows) > 0:
                    header_row = table.rows[0]
                    header_cells = [cell.text.strip() for cell in header_row.cells]
                    markdown_content.append("| " + " | ".join(header_cells) + " |")
                    markdown_content.append("| " + " | ".join(["---"] * len(header_cells)) + " |")
                    
                    for row in table.rows[1:]:
                        data_cells = [cell.text.strip() for cell in row.cells]
                        markdown_content.append("| " + " | ".join(data_cells) + " |")
                
                markdown_content.append("")
            
            # Salvar arquivo
            markdown_text = "\n".join(markdown_content)
            markdown_text = re.sub(r'\n{3,}', '\n\n', markdown_text)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(markdown_text)
            
            processing_time = time.time() - start_time
            file_size = output_path.stat().st_size
            
            return ConversionResult(
                input_path=input_path,
                output_path=output_path,
                success=True,
                processing_time=processing_time,
                file_size=file_size
            )
            
        except Exception as e:
            processing_time = time.time() - start_time
            error_msg = f"Markdown conversion failed: {str(e)}"
            
            return ConversionResult(
                input_path=input_path,
                success=False,
                error_message=error_msg,
                processing_time=processing_time
            )
    
    def _convert_to_pdf(self, input_path: Path, output_path: Optional[Path] = None) -> ConversionResult:
        """Converter para PDF usando docx2pdf ou reportlab"""
        
        start_time = time.time()
        input_path = Path(input_path)
        
        # Determinar caminho de saída
        if output_path is None:
            if self.config.output_dir:
                output_path = self.config.output_dir / f"{input_path.stem}.pdf"
            else:
                output_path = input_path.parent / f"{input_path.stem}.pdf"
        else:
            output_path = Path(output_path).with_suffix('.pdf')
        
        # Criar diretório de saída
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            # Tentar docx2pdf primeiro
            from docx2pdf import convert
            convert(str(input_path), str(output_path))
            
            processing_time = time.time() - start_time
            file_size = output_path.stat().st_size if output_path.exists() else 0
            
            return ConversionResult(
                input_path=input_path,
                output_path=output_path,
                success=True,
                processing_time=processing_time,
                file_size=file_size
            )
            
        except Exception as e:
            processing_time = time.time() - start_time
            error_msg = f"PDF conversion failed: {str(e)}"
            
            return ConversionResult(
                input_path=input_path,
                success=False,
                error_message=error_msg,
                processing_time=processing_time
            )

def main():
    """Função principal com interface de linha de comando"""
    
    parser = argparse.ArgumentParser(
        description='Conversor Universal de Documentos - DOCX para Markdown e/ou PDF'
    )
    
    parser.add_argument(
        'input_dir',
        type=str,
        nargs='?',
        default=None,
        help='Diretório contendo arquivos DOCX (se não especificado, usa seleção interativa)'
    )
    
    parser.add_argument(
        '--format',
        type=str,
        choices=['markdown', 'pdf', 'both'],
        default='both',
        help='Formato de saída: markdown, pdf ou both (padrão: both)'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default='docs/converted',
        help='Diretório de saída (padrão: docs/converted)'
    )
    
    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Usar seleção interativa de arquivo individual'
    )
    
    args = parser.parse_args()
    
    output_dir = Path(args.output)
    output_format = OutputFormat(args.format)
    
    # Modo interativo - seleção de arquivo único
    if args.interactive or not args.input_dir:
        # Importar seletor de arquivos
        sys.path.append(str(Path(__file__).parent.parent / "src"))
        try:
            from file_selector import get_input_file
        except ImportError:
            print("❌ Erro: Não foi possível importar o seletor de arquivos.")
            return 1
        
        # Seleção interativa de arquivo
        input_file = get_input_file()
        if not input_file:
            print("❌ Nenhum arquivo selecionado.")
            return 1
        
        # Processar arquivo único
        return _process_single_file(input_file, output_dir, output_format)
    
    # Modo tradicional - processar diretório
    input_dir = Path(args.input_dir)
    return _process_directory(input_dir, output_dir, output_format)


def _process_single_file(input_file: Path, output_dir: Path, output_format: OutputFormat) -> int:
    """Processa um único arquivo selecionado interativamente"""
    print("=" * 70)
    print("📄 Conversor Universal de Documentos - Arquivo Individual")
    print("=" * 70)
    print(f"📄 Arquivo: {input_file.name}")
    print(f"📁 Saída: {output_dir}")
    print(f"📄 Formato: {output_format.value.upper()}")
    print()
    
    # Configurar e executar conversor
    config = ConverterConfig(output_dir=output_dir)
    converter = UniversalDocumentConverter(config=config)
    
    print("🚀 Iniciando conversão...")
    print("-" * 70)
    
    # Converter arquivo único usando o método correto
    results = converter.convert_file(input_file, output_format)
    
    # Mostrar resultados
    successful = [r for r in results if r.is_success]
    failed = [r for r in results if not r.is_success]
    
    print("-" * 70)
    print("✅ Conversão concluída!")
    print("📊 Estatísticas:")
    print(f"   - Total de conversões: {len(results)}")
    print(f"   - Sucessos: {len(successful)}")
    print(f"   - Falhas: {len(failed)}")
    
    if successful:
        print("\n📄 Arquivos criados:")
        for result in successful:
            format_name = "MD" if result.output_path.suffix == ".md" else "PDF"
            size_mb = result.file_size / 1024 / 1024
            print(f"   ✓ {format_name}: {result.output_path.name} ({size_mb:.2f} MB)")
    
    if failed:
        print("\n❌ Conversões com falha:")
        for result in failed:
            print(f"   ✗ {result.input_path.name}: {result.error_message}")
    
    return 0 if len(failed) == 0 else 1


def _process_directory(input_dir: Path, output_dir: Path, output_format: OutputFormat) -> int:
    """Processa todos os arquivos de um diretório (modo tradicional)"""
    
    print("=" * 70)
    print("📄 Conversor Universal de Documentos")
    print("=" * 70)
    print(f"📁 Entrada: {input_dir}")
    print(f"📁 Saída: {output_dir}")
    print(f"📄 Formato: {output_format.value.upper()}")
    print()
    
    # Verificar arquivos DOCX
    docx_files = list(input_dir.glob("*.docx"))
    
    if not docx_files:
        print(f"⚠️  Nenhum arquivo DOCX encontrado em {input_dir}")
        return 0
    
    print(f"📋 Encontrados {len(docx_files)} arquivo(s) DOCX:")
    for file in docx_files:
        print(f"   - {file.name}")
    print()
    
    # Configurar e executar conversor
    config = ConverterConfig(output_dir=output_dir)
    converter = UniversalDocumentConverter(config=config)
    
    print("🚀 Iniciando conversão...")
    print("-" * 70)
    
    results = converter.convert_batch(input_dir, output_format)
    
    print("-" * 70)
    print("✅ Conversão concluída!")
    print("📊 Estatísticas:")
    print(f"   - Total de conversões: {results.total_files}")
    print(f"   - Sucessos: {results.successful_conversions}")
    print(f"   - Falhas: {results.failed_conversions}")
    print(f"   - Taxa de sucesso: {results.success_rate:.1%}")
    print(f"   - Tempo total: {results.total_processing_time:.2f}s")
    
    if results.successful_results:
        print("\n📄 Arquivos criados:")
        for result in results.successful_results:
            format_name = "MD" if result.output_path.suffix == ".md" else "PDF"
            size_mb = result.file_size / 1024 / 1024
            print(f"   ✓ {format_name}: {result.output_path.name} ({size_mb:.2f} MB)")
    
    if results.failed_results:
        print("\n❌ Conversões com falha:")
        for result in results.failed_results:
            print(f"   ✗ {result.input_path.name}: {result.error_message}")
    
    return 0 if results.failed_conversions == 0 else 1

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n⏹️  Conversão interrompida pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        sys.exit(1)
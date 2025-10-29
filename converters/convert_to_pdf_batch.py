#!/usr/bin/env python3
"""
Extensão do Document Converter para suporte a conversão DOCX para PDF
"""

import sys
from pathlib import Path
import time
from typing import Optional, Tuple

# Adicionar o diretório src ao path para imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.config import ConverterConfig, ConversionResult, BatchConversionResult
from src.logger import get_logger

logger = get_logger(__name__)

class DocxToPdfConverter:
    """
    Conversor de DOCX para PDF seguindo a arquitetura da aplicação
    """
    
    def __init__(self, config: Optional[ConverterConfig] = None):
        """Inicializar o conversor PDF"""
        self.config = config or ConverterConfig()
        logger.info("DocxToPdfConverter initialized")
    
    def convert_file(self, input_path: Path, output_path: Optional[Path] = None) -> ConversionResult:
        """Converter um arquivo DOCX individual para PDF"""
        
        start_time = time.time()
        input_path = Path(input_path)
        
        # Determinar caminho de saída
        if output_path is None:
            if self.config.output_dir:
                output_path = self.config.output_dir / f"{input_path.stem}.pdf"
            else:
                output_path = input_path.parent / f"{input_path.stem}.pdf"
        else:
            output_path = Path(output_path)
        
        # Criar diretório de saída se necessário
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Starting PDF conversion: {input_path}")
        
        try:
            # Tentar conversão com docx2pdf
            success, error = self._convert_with_docx2pdf(input_path, output_path)
            
            if not success:
                # Fallback para reportlab
                success, error = self._convert_with_reportlab(input_path, output_path)
            
            processing_time = time.time() - start_time
            
            if success:
                file_size = output_path.stat().st_size if output_path.exists() else 0
                logger.info(f"Successfully converted {input_path.name} to PDF")
                
                return ConversionResult(
                    input_path=input_path,
                    output_path=output_path,
                    success=True,
                    processing_time=processing_time,
                    file_size=file_size
                )
            else:
                logger.error(f"Failed to convert {input_path.name} to PDF: {error}")
                
                return ConversionResult(
                    input_path=input_path,
                    success=False,
                    error_message=error,
                    processing_time=processing_time
                )
                
        except Exception as e:
            processing_time = time.time() - start_time
            error_msg = f"Unexpected error converting {input_path.name}: {str(e)}"
            logger.error(error_msg)
            
            return ConversionResult(
                input_path=input_path,
                success=False,
                error_message=error_msg,
                processing_time=processing_time
            )
    
    def convert_batch(self, input_dir: Path, pattern: str = "*.docx") -> BatchConversionResult:
        """Converter múltiplos arquivos DOCX para PDF"""
        
        input_dir = Path(input_dir)
        docx_files = list(input_dir.glob(pattern))
        
        if not docx_files:
            logger.warning(f"No DOCX files found in {input_dir}")
            return BatchConversionResult()
        
        logger.info(f"Found {len(docx_files)} DOCX files to convert to PDF")
        
        results = []
        start_time = time.time()
        
        for i, file_path in enumerate(docx_files, 1):
            print(f"🔄 Convertendo ({i}/{len(docx_files)}): {file_path.name}")
            
            result = self.convert_file(file_path)
            results.append(result)
            
            if result.is_success:
                print(f"✅ Sucesso: {result.output_path.name}")
            else:
                print(f"❌ Falha: {result.error_message}")
        
        total_time = time.time() - start_time
        
        return BatchConversionResult(
            results=results,
            total_processing_time=total_time
        )
    
    def _convert_with_docx2pdf(self, input_file: Path, output_file: Path) -> Tuple[bool, Optional[str]]:
        """Converter usando docx2pdf (Microsoft Word)"""
        try:
            from docx2pdf import convert
            
            convert(str(input_file), str(output_file))
            return True, None
            
        except ImportError:
            return False, "docx2pdf library not available"
        except Exception as e:
            return False, f"docx2pdf conversion failed: {str(e)}"
    
    def _convert_with_reportlab(self, input_file: Path, output_file: Path) -> Tuple[bool, Optional[str]]:
        """Converter usando python-docx + reportlab"""
        try:
            from docx import Document
            from reportlab.lib.pagesizes import A4
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
            
            # Carregar documento
            doc = Document(input_file)
            
            # Criar PDF
            pdf_doc = SimpleDocTemplate(
                str(output_file),
                pagesize=A4,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=18
            )
            
            styles = getSampleStyleSheet()
            story = []
            
            # Processar conteúdo
            for paragraph in doc.paragraphs:
                text = paragraph.text.strip()
                if text:
                    # Escapar caracteres especiais
                    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                    story.append(Paragraph(text, styles['Normal']))
                    story.append(Spacer(1, 6))
            
            pdf_doc.build(story)
            return True, None
            
        except ImportError:
            return False, "reportlab library not available"
        except Exception as e:
            return False, f"reportlab conversion failed: {str(e)}"

def main():
    """Função principal para conversão em lote de PDF"""
    
    input_dir = Path("Docs")
    output_dir = Path("Docs/converted")
    
    print("=" * 60)
    print("📄 Document Converter - DOCX to PDF")
    print("=" * 60)
    
    # Verificar se há arquivos DOCX
    docx_files = list(input_dir.glob("*.docx"))
    
    if not docx_files:
        print(f"⚠️  Nenhum arquivo DOCX encontrado em {input_dir}")
        return 0
    
    print(f"📁 Encontrados {len(docx_files)} arquivo(s) DOCX:")
    for file in docx_files:
        print(f"   - {file.name}")
    
    # Configurar conversor
    config = ConverterConfig(output_dir=output_dir)
    converter = DocxToPdfConverter(config=config)
    
    print(f"\n🔄 Iniciando conversão para {output_dir}...")
    print("-" * 60)
    
    # Executar conversão em lote
    results = converter.convert_batch(input_dir)
    
    print("-" * 60)
    print("✅ Conversão PDF concluída!")
    print("📊 Estatísticas:")
    print(f"   - Total de arquivos processados: {results.total_files}")
    print(f"   - Sucessos: {results.successful_conversions}")
    print(f"   - Falhas: {results.failed_conversions}")
    print(f"   - Taxa de sucesso: {results.success_rate:.1%}")
    print(f"   - Tempo total: {results.total_processing_time:.2f}s")
    
    if results.successful_results:
        print("\n📄 Arquivos PDF criados:")
        for result in results.successful_results:
            print(f"   ✓ {result.input_path.name} -> {result.output_path.name}")
            print(f"     📏 Tamanho: {result.file_size:,} bytes ({result.file_size/1024/1024:.2f} MB)")
    
    if results.failed_results:
        print("\n❌ Arquivos com falha:")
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
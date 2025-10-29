#!/usr/bin/env python3
"""
Script para converter todos os arquivos DOCX da pasta Docs usando o Document Converter
"""

import sys
from pathlib import Path
import logging

# Adicionar o diretório src ao path para imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.converter import DocxToMarkdownConverter
from src.config import ConverterConfig
from src.logger import get_logger

def main():
    """Função principal para converter arquivos da pasta Docs"""
    
    # Configurar logging
    logger = get_logger(__name__)
    logger.info("Iniciando conversão dos arquivos da pasta Docs")
    
    # Diretórios
    input_dir = Path("Docs")
    output_dir = Path("Docs/converted")
    
    # Verificar se o diretório de entrada existe
    if not input_dir.exists():
        print(f"❌ Erro: Diretório {input_dir} não encontrado!")
        return 1
    
    # Criar diretório de saída se não existir
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Configurar o conversor
    config = ConverterConfig(
        output_dir=output_dir,
        max_workers=4,
        preserve_formatting=True,
        preserve_images=True,
        preserve_tables=True
    )
    
    try:
        # Inicializar o conversor
        converter = DocxToMarkdownConverter(config=config)
        
        # Verificar arquivos DOCX na pasta
        docx_files = list(input_dir.glob("*.docx"))
        
        if not docx_files:
            print(f"⚠️  Nenhum arquivo DOCX encontrado em {input_dir}")
            return 0
            
        print(f"📁 Encontrados {len(docx_files)} arquivo(s) DOCX:")
        for file in docx_files:
            print(f"   - {file.name}")
        
        print(f"\n🔄 Iniciando conversão para {output_dir}...")
        print("=" * 60)
        
        # Converter arquivos em lote
        results = converter.convert_batch(
            input_dir=input_dir,
            pattern="*.docx",
            recursive=False
        )
        
        print("=" * 60)
        print("✅ Conversão concluída!")
        print("📊 Estatísticas:")
        print(f"   - Total de arquivos processados: {results.total_files}")
        print(f"   - Sucessos: {results.successful_conversions}")
        print(f"   - Falhas: {results.failed_conversions}")
        print(f"   - Taxa de sucesso: {results.success_rate:.1%}")
        print(f"   - Tempo total: {results.total_processing_time:.2f}s")
        
        if results.successful_results:
            print("\n📄 Arquivos convertidos:")
            for result in results.successful_results:
                print(f"   ✓ {result.input_path.name} -> {result.output_path}")
        
        if results.failed_results:
            print("\n❌ Arquivos com falha:")
            for result in results.failed_results:
                print(f"   ✗ {result.input_path.name}: {result.error_message}")
                
        return 0 if results.failed_conversions == 0 else 1
        
    except Exception as e:
        logger.error(f"Erro durante a conversão: {e}")
        print(f"❌ Erro: {e}")
        return 1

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
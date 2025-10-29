#!/usr/bin/env python3
"""
Script simples para converter um arquivo DOCX específico e diagnosticar problemas
"""

import sys
from pathlib import Path

# Adicionar o diretório src ao path para imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.converter import DocxToMarkdownConverter
from src.config import ConverterConfig

def main():
    """Função principal para converter um arquivo específico"""
    
    # Arquivos
    input_file = Path("docs/source-files/FSD_POA_DEV.docx")
    output_dir = Path("Docs/converted")
    
    # Verificar se o arquivo existe
    if not input_file.exists():
        print(f"❌ Erro: Arquivo {input_file} não encontrado!")
        return 1
    
    # Criar diretório de saída
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"📄 Convertendo: {input_file.name}")
    print(f"📁 Saída: {output_dir}")
    print("-" * 50)
    
    try:
        # Configurar o conversor com configuração mínima
        config = ConverterConfig(output_dir=output_dir)
        converter = DocxToMarkdownConverter(config=config)
        
        # Converter arquivo individual
        result = converter.convert_file(input_file)
        
        if result.is_success:
            print(f"✅ Conversão bem-sucedida!")
            print(f"📄 Arquivo de saída: {result.output_path}")
            print(f"⏱️ Tempo de processamento: {result.processing_time:.2f}s")
            print(f"📏 Tamanho do arquivo: {result.file_size} bytes")
            return 0
        else:
            print(f"❌ Falha na conversão!")
            print(f"🔍 Erro: {result.error_message}")
            return 1
            
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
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
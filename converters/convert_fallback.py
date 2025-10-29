#!/usr/bin/env python3
"""
Script alternativo para converter DOCX usando python-docx como fallback
"""

import sys
from pathlib import Path
import re

try:
    from docx import Document
    from docx.shared import Inches
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("❌ Erro: biblioteca python-docx não encontrada. Instale com: pip install python-docx")
    sys.exit(1)

def convert_docx_to_markdown(docx_path, output_path):
    """
    Converte arquivo DOCX para Markdown usando python-docx
    """
    try:
        # Carregar documento
        doc = Document(docx_path)
        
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
                # Texto normal
                markdown_content.append(text)
            
            markdown_content.append("")  # Linha em branco após cada parágrafo
        
        # Processar tabelas
        for table in doc.tables:
            markdown_content.append("")  # Linha em branco antes da tabela
            
            # Cabeçalho da tabela
            if len(table.rows) > 0:
                header_row = table.rows[0]
                header_cells = [cell.text.strip() for cell in header_row.cells]
                markdown_content.append("| " + " | ".join(header_cells) + " |")
                markdown_content.append("| " + " | ".join(["---"] * len(header_cells)) + " |")
                
                # Linhas de dados
                for row in table.rows[1:]:
                    data_cells = [cell.text.strip() for cell in row.cells]
                    markdown_content.append("| " + " | ".join(data_cells) + " |")
            
            markdown_content.append("")  # Linha em branco após a tabela
        
        # Salvar arquivo markdown
        markdown_text = "\n".join(markdown_content)
        
        # Limpar linhas em branco excessivas
        markdown_text = re.sub(r'\n{3,}', '\n\n', markdown_text)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_text)
        
        return True, None
        
    except Exception as e:
        return False, str(e)

def main():
    """Função principal"""
    
    input_file = Path("docs/source-files/FSD_POA_DEV.docx")
    output_dir = Path("Docs/converted")
    output_file = output_dir / "FSD_POA_DEV.md"
    
    # Verificar arquivo de entrada
    if not input_file.exists():
        print(f"❌ Erro: Arquivo {input_file} não encontrado!")
        return 1
    
    # Criar diretório de saída
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"📄 Convertendo: {input_file.name}")
    print(f"📁 Saída: {output_file}")
    print("-" * 50)
    
    # Realizar conversão
    success, error = convert_docx_to_markdown(input_file, output_file)
    
    if success:
        print("✅ Conversão bem-sucedida!")
        print(f"📄 Arquivo salvo: {output_file}")
        
        # Mostrar estatísticas do arquivo
        file_size = output_file.stat().st_size
        print(f"📏 Tamanho: {file_size} bytes")
        
        # Mostrar primeiras linhas
        with open(output_file, 'r', encoding='utf-8') as f:
            content = f.read()
            lines = content.split('\n')
            print(f"📝 Total de linhas: {len(lines)}")
            
            print("\n📖 Primeiras linhas do arquivo convertido:")
            print("-" * 50)
            for i, line in enumerate(lines[:10]):
                if line.strip():
                    print(f"{i+1:2d}: {line}")
            
            if len(lines) > 10:
                print("    ... (conteúdo truncado)")
        
        return 0
    else:
        print("❌ Falha na conversão!")
        print(f"🔍 Erro: {error}")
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
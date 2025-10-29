#!/usr/bin/env python3
"""
Script para converter arquivos DOCX para PDF
"""

import sys
from pathlib import Path
import time

# Adicionar o diretório raiz ao path para imports
sys.path.insert(0, str(Path(__file__).parent.parent))

def convert_with_docx2pdf(input_file, output_file):
    """
    Converte DOCX para PDF usando docx2pdf (requer Microsoft Word)
    """
    try:
        from docx2pdf import convert
        
        print("🔄 Usando docx2pdf (Microsoft Word)...")
        convert(str(input_file), str(output_file))
        return True, None
    except ImportError:
        return False, "Biblioteca docx2pdf não encontrada"
    except Exception as e:
        return False, f"Erro com docx2pdf: {str(e)}"

def convert_with_reportlab(input_file, output_file):
    """
    Converte DOCX para PDF usando python-docx + reportlab
    """
    try:
        from docx import Document
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
        
        print("🔄 Usando python-docx + reportlab...")
        
        # Carregar documento DOCX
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
        
        # Estilos
        styles = getSampleStyleSheet()
        story = []
        
        # Estilos personalizados
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        heading1_style = ParagraphStyle(
            'CustomHeading1',
            parent=styles['Heading1'],
            fontSize=16,
            spaceAfter=12,
            spaceBefore=12
        )
        
        heading2_style = ParagraphStyle(
            'CustomHeading2',
            parent=styles['Heading2'],
            fontSize=14,
            spaceAfter=10,
            spaceBefore=10
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=11,
            spaceAfter=6,
            alignment=TA_JUSTIFY
        )
        
        # Processar parágrafos
        for paragraph in doc.paragraphs:
            text = paragraph.text.strip()
            if not text:
                story.append(Spacer(1, 6))
                continue
            
            # Detectar estilo do parágrafo
            style_name = paragraph.style.name.lower()
            
            # Escapar caracteres especiais para XML
            text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            
            if 'title' in style_name or text.startswith('Título'):
                story.append(Paragraph(text, title_style))
            elif 'heading 1' in style_name or 'título 1' in style_name:
                story.append(Paragraph(text, heading1_style))
            elif 'heading 2' in style_name or 'título 2' in style_name:
                story.append(Paragraph(text, heading2_style))
            elif 'heading' in style_name:
                story.append(Paragraph(text, heading2_style))
            else:
                story.append(Paragraph(text, normal_style))
        
        # Processar tabelas
        for table in doc.tables:
            table_data = []
            for row in table.rows:
                row_data = []
                for cell in row.cells:
                    cell_text = cell.text.strip().replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                    row_data.append(cell_text)
                table_data.append(row_data)
            
            if table_data:
                # Criar tabela PDF
                pdf_table = Table(table_data)
                pdf_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                    ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 1), (-1, -1), 9),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black)
                ]))
                story.append(pdf_table)
                story.append(Spacer(1, 12))
        
        # Gerar PDF
        pdf_doc.build(story)
        return True, None
        
    except ImportError as e:
        return False, f"Biblioteca necessária não encontrada: {str(e)}"
    except Exception as e:
        return False, f"Erro com reportlab: {str(e)}"

def main():
    """Função principal para converter DOCX para PDF"""
    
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
    
    output_dir = Path("docs/converted")
    output_file = output_dir / f"{input_file.stem}.pdf"
    
    # Criar diretório de saída
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"📄 Convertendo: {input_file.name}")
    print(f"📁 Saída: {output_file}")
    print("=" * 60)
    
    start_time = time.time()
    
    # Tentar método 1: docx2pdf (Microsoft Word)
    print("🚀 Tentativa 1: docx2pdf (requer Microsoft Word)")
    success, error = convert_with_docx2pdf(input_file, output_file)
    
    if success:
        processing_time = time.time() - start_time
        print("✅ Conversão bem-sucedida com docx2pdf!")
        print(f"📄 Arquivo salvo: {output_file}")
        
        # Mostrar estatísticas
        if output_file.exists():
            file_size = output_file.stat().st_size
            print(f"📏 Tamanho: {file_size:,} bytes ({file_size/1024/1024:.2f} MB)")
        
        print(f"⏱️ Tempo de processamento: {processing_time:.2f}s")
        return 0
    else:
        print(f"❌ Falha com docx2pdf: {error}")
        print()
        
        # Tentar método 2: reportlab
        print("🚀 Tentativa 2: python-docx + reportlab")
        success, error = convert_with_reportlab(input_file, output_file)
        
        if success:
            processing_time = time.time() - start_time
            print("✅ Conversão bem-sucedida com reportlab!")
            print(f"📄 Arquivo salvo: {output_file}")
            
            # Mostrar estatísticas
            if output_file.exists():
                file_size = output_file.stat().st_size
                print(f"📏 Tamanho: {file_size:,} bytes ({file_size/1024/1024:.2f} MB)")
            
            print(f"⏱️ Tempo de processamento: {processing_time:.2f}s")
            return 0
        else:
            print(f"❌ Falha com reportlab: {error}")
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
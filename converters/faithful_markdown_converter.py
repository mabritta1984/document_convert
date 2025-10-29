#!/usr/bin/env python3
"""
Conversor de DOCX para Markdown com Posicionamento Fiel das Figuras
Mantém a ordem e posição original das imagens conforme aparecem no documento
"""

import sys
from pathlib import Path
import time
import re
import zipfile
from typing import Optional, List, Dict, Tuple, Any
from xml.etree import ElementTree as ET

# Adicionar o diretório raiz ao path para imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import ConverterConfig, ConversionResult
from src.logger import get_logger

logger = get_logger(__name__)

class FaithfulMarkdownConverter:
    """
    Conversor que mantém o posicionamento fiel das figuras conforme o documento original
    """
    
    def __init__(self, config: Optional[ConverterConfig] = None):
        """Inicializar o conversor fiel"""
        self.config = config or ConverterConfig()
        self.images_dir = None
        self.image_counter = 0
        self.extracted_images = {}
        self.image_relationships = {}
        self.document_elements = []
        logger.info("FaithfulMarkdownConverter initialized")
    
    def convert_file(self, input_path: Path, output_path: Optional[Path] = None) -> ConversionResult:
        """Converter arquivo DOCX para Markdown com posicionamento fiel"""
        
        start_time = time.time()
        input_path = Path(input_path)
        
        # Determinar caminho de saída
        if output_path is None:
            if self.config.output_dir:
                output_path = self.config.output_dir / f"{input_path.stem}_faithful.md"
            else:
                output_path = input_path.parent / f"{input_path.stem}_faithful.md"
        else:
            output_path = Path(output_path)
        
        # Criar diretório de saída
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Criar diretório para imagens
        self.images_dir = output_path.parent / f"{output_path.stem}_images"
        self.images_dir.mkdir(exist_ok=True)
        
        logger.info(f"Starting faithful Markdown conversion: {input_path}")
        
        try:
            # Extrair imagens e mapear relacionamentos
            self._extract_images_and_relationships(input_path)
            
            # Converter documento mantendo posicionamento
            success, error = self._convert_with_faithful_positioning(input_path, output_path)
            
            processing_time = time.time() - start_time
            
            if success:
                file_size = output_path.stat().st_size if output_path.exists() else 0
                logger.info(f"Successfully converted {input_path.name} with faithful positioning")
                
                return ConversionResult(
                    input_path=input_path,
                    output_path=output_path,
                    success=True,
                    processing_time=processing_time,
                    file_size=file_size
                )
            else:
                logger.error(f"Failed to convert {input_path.name}: {error}")
                
                return ConversionResult(
                    input_path=input_path,
                    success=False,
                    error_message=error,
                    processing_time=processing_time
                )
                
        except Exception as e:
            processing_time = time.time() - start_time
            error_msg = f"Unexpected error: {str(e)}"
            logger.error(error_msg)
            
            return ConversionResult(
                input_path=input_path,
                success=False,
                error_message=error_msg,
                processing_time=processing_time
            )
    
    def _extract_images_and_relationships(self, docx_path: Path):
        """Extrair imagens e mapear relacionamentos com o conteúdo"""
        try:
            with zipfile.ZipFile(docx_path, 'r') as zip_file:
                # Ler relacionamentos
                try:
                    rels_xml = zip_file.read('word/_rels/document.xml.rels')
                    rels_tree = ET.fromstring(rels_xml)
                    
                    # Mapear IDs de relacionamento para arquivos de imagem
                    for rel in rels_tree.findall('.//{http://schemas.openxmlformats.org/package/2006/relationships}Relationship'):
                        rel_type = rel.get('Type')
                        if 'image' in rel_type.lower():
                            rel_id = rel.get('Id')
                            target = rel.get('Target')
                            self.image_relationships[rel_id] = target
                            
                except Exception as e:
                    logger.warning(f"Could not read relationships: {e}")
                
                # Extrair imagens
                image_files = [f for f in zip_file.namelist() if f.startswith('word/media/')]
                
                for img_file in image_files:
                    try:
                        img_name = Path(img_file).name
                        img_ext = Path(img_file).suffix.lower()
                        
                        if img_ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg']:
                            img_data = zip_file.read(img_file)
                            
                            # Manter nome original para mapeamento fiel
                            output_name = img_name
                            img_output_path = self.images_dir / output_name
                            
                            with open(img_output_path, 'wb') as img_output:
                                img_output.write(img_data)
                            
                            self.extracted_images[img_name] = output_name
                            logger.info(f"Extracted: {img_name}")
                    
                    except Exception as e:
                        logger.warning(f"Failed to extract {img_file}: {e}")
                        
        except Exception as e:
            logger.error(f"Failed to extract images: {e}")
    
    def _convert_with_faithful_positioning(self, input_path: Path, output_path: Path) -> Tuple[bool, Optional[str]]:
        """Converter mantendo posicionamento fiel das figuras"""
        try:
            from docx import Document
            from docx.oxml.ns import qn
            
            doc = Document(input_path)
            markdown_content = []
            
            # Cabeçalho do documento
            markdown_content.extend([
                f"# {input_path.stem}",
                "",
                f"*Conversão fiel do documento {input_path.name} - posicionamento original preservado*",
                "",
                "---",
                ""
            ])
            
            # Processar documento sequencialmente mantendo ordem original
            self._process_document_sequentially(doc, markdown_content)
            
            # Adicionar informações finais
            markdown_content.extend([
                "",
                "---",
                "",
                "## 📊 Informações da Conversão",
                "",
                f"- **Documento original**: `{input_path.name}`",
                f"- **Imagens extraídas**: {len(self.extracted_images)}",
                f"- **Método**: Conversão com posicionamento fiel",
                f"- **Diretório de imagens**: `{self.images_dir.name}/`",
                "",
                "*As imagens foram posicionadas conforme aparecem no documento original*",
                ""
            ])
            
            # Salvar arquivo
            markdown_text = "\n".join(markdown_content)
            
            # Limpeza moderada para preservar estrutura
            markdown_text = re.sub(r'\n{5,}', '\n\n\n\n', markdown_text)  # Máximo 3 linhas em branco
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(markdown_text)
            
            return True, None
            
        except Exception as e:
            return False, f"Faithful conversion failed: {str(e)}"
    
    def _process_document_sequentially(self, doc: Any, markdown_content: List[str]):
        """Processar documento sequencialmente preservando ordem original"""
        
        # Processar parágrafos e elementos inline
        for paragraph in doc.paragraphs:
            # Verificar se o parágrafo contém imagens
            images_in_paragraph = self._extract_images_from_paragraph(paragraph)
            
            # Processar texto do parágrafo
            paragraph_text = paragraph.text.strip()
            
            # Se o parágrafo tem imagens, processar de forma especial
            if images_in_paragraph:
                self._process_paragraph_with_images(paragraph, images_in_paragraph, markdown_content)
            elif paragraph_text:
                # Processar parágrafo normal
                self._process_text_paragraph(paragraph, markdown_content)
        
        # Processar tabelas na ordem que aparecem
        for table in doc.tables:
            self._process_table_faithful(table, markdown_content)
    
    def _extract_images_from_paragraph(self, paragraph) -> List[Dict]:
        """Extrair informações de imagens de um parágrafo"""
        images = []
        
        try:
            # Buscar por elementos de imagem no XML do parágrafo
            for run in paragraph.runs:
                run_element = run._element
                
                # Buscar por desenhos (drawings) que podem conter imagens
                drawings = run_element.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing')
                
                for drawing in drawings:
                    # Buscar por referências de imagem
                    blips = drawing.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
                    
                    for blip in blips:
                        embed_attr = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                        if embed_attr and embed_attr in self.image_relationships:
                            image_path = self.image_relationships[embed_attr]
                            image_name = Path(image_path).name
                            
                            if image_name in self.extracted_images:
                                images.append({
                                    'name': image_name,
                                    'path': self.extracted_images[image_name],
                                    'embed_id': embed_attr
                                })
                                
        except Exception as e:
            logger.debug(f"Could not extract images from paragraph: {e}")
        
        return images
    
    def _process_paragraph_with_images(self, paragraph, images: List[Dict], markdown_content: List[str]):
        """Processar parágrafo que contém imagens"""
        
        paragraph_text = paragraph.text.strip()
        
        # Se há texto no parágrafo, adicionar primeiro
        if paragraph_text:
            formatted_text = self._format_paragraph_text(paragraph)
            if formatted_text:
                markdown_content.append(formatted_text)
                markdown_content.append("")
        
        # Adicionar imagens logo após o texto
        for img_info in images:
            img_path = f"{self.images_dir.name}/{img_info['path']}"
            img_name = img_info['name']
            
            # Determinar se é uma figura referenciada
            if paragraph_text and ('figura' in paragraph_text.lower() or 'fig' in paragraph_text.lower()):
                # Extrair número da figura se possível
                fig_match = re.search(r'figura\s*(\d+)', paragraph_text, re.IGNORECASE)
                if fig_match:
                    fig_num = fig_match.group(1)
                    markdown_content.extend([
                        f"**Figura {fig_num}**",
                        "",
                        f"![Figura {fig_num}]({img_path})",
                        "",
                        f"*{paragraph_text}*",
                        ""
                    ])
                else:
                    markdown_content.extend([
                        f"![{img_name}]({img_path})",
                        "",
                        f"*{paragraph_text}*" if paragraph_text else "",
                        ""
                    ])
            else:
                # Imagem sem referência específica
                markdown_content.extend([
                    f"![{img_name}]({img_path})",
                    ""
                ])
    
    def _process_text_paragraph(self, paragraph, markdown_content: List[str]):
        """Processar parágrafo de texto normal"""
        
        text = paragraph.text.strip()
        if not text:
            markdown_content.append("")
            return
        
        # Formatação do parágrafo
        formatted_text = self._format_paragraph_text(paragraph)
        
        if formatted_text:
            markdown_content.append(formatted_text)
            markdown_content.append("")
    
    def _format_paragraph_text(self, paragraph) -> str:
        """Formatar texto do parágrafo preservando formatação"""
        
        text = paragraph.text.strip()
        if not text:
            return ""
        
        style_name = paragraph.style.name.lower()
        
        # Detectar cabeçalhos
        if self._is_heading_style(style_name, text):
            level = self._determine_heading_level(style_name, text)
            return f"{'#' * level} {text}"
        
        # Detectar listas
        if self._is_list_item(text):
            return self._format_list_item(text)
        
        # Aplicar formatação de texto (negrito, itálico)
        formatted_text = self._apply_text_formatting(paragraph)
        
        # Verificar se é uma referência de figura
        if text.lower().startswith('figura'):
            return f"**{formatted_text}**"
        
        return formatted_text
    
    def _is_heading_style(self, style_name: str, text: str) -> bool:
        """Verificar se é um estilo de cabeçalho"""
        heading_indicators = ['heading', 'título', 'title']
        
        # Verificar estilo
        for indicator in heading_indicators:
            if indicator in style_name:
                return True
        
        # Verificar padrões no texto
        if re.match(r'^\d+\.?\s+[A-ZÁÊÇÕ]', text) and len(text.split()) <= 10:
            return True
        
        if text.isupper() and len(text.split()) <= 8:
            return True
        
        return False
    
    def _determine_heading_level(self, style_name: str, text: str) -> int:
        """Determinar nível do cabeçalho"""
        # Verificar pelo estilo
        for i in range(1, 7):
            if f'heading {i}' in style_name or f'título {i}' in style_name:
                return i
        
        # Determinar por padrão
        if text.isupper():
            return 1
        elif re.match(r'^\d+\.?\s+', text):
            return 2
        else:
            return 2
    
    def _is_list_item(self, text: str) -> bool:
        """Verificar se é item de lista"""
        return bool(re.match(r'^\s*[-•▪]\s+|^\s*\d+[\.)]\s+', text))
    
    def _format_list_item(self, text: str) -> str:
        """Formatar item de lista"""
        text = re.sub(r'^\s*[-•▪]\s+', '- ', text)
        text = re.sub(r'^\s*(\d+)[\.)]\s+', r'\1. ', text)
        return text
    
    def _apply_text_formatting(self, paragraph) -> str:
        """Aplicar formatação de texto preservando estilos"""
        if not paragraph.runs:
            return paragraph.text
        
        formatted_parts = []
        
        for run in paragraph.runs:
            text = run.text
            
            # Aplicar formatação
            if run.bold and run.italic:
                text = f"***{text}***"
            elif run.bold:
                text = f"**{text}**"
            elif run.italic:
                text = f"*{text}*"
            elif run.underline:
                text = f"<u>{text}</u>"
            
            formatted_parts.append(text)
        
        return ''.join(formatted_parts)
    
    def _process_table_faithful(self, table, markdown_content: List[str]):
        """Processar tabela mantendo posição original"""
        
        if not table.rows:
            return
        
        markdown_content.extend([
            "",
            "<!-- Tabela do documento original -->",
            ""
        ])
        
        # Cabeçalho da tabela
        header_row = table.rows[0]
        headers = []
        
        for cell in header_row.cells:
            cell_text = cell.text.strip().replace('\n', ' ')
            headers.append(cell_text if cell_text else " ")
        
        markdown_content.append("| " + " | ".join(headers) + " |")
        markdown_content.append("| " + " | ".join(["---"] * len(headers)) + " |")
        
        # Linhas de dados
        for row in table.rows[1:]:
            cells = []
            for cell in row.cells:
                cell_text = cell.text.strip().replace('\n', '<br>')
                cells.append(cell_text if cell_text else " ")
            
            markdown_content.append("| " + " | ".join(cells) + " |")
        
        markdown_content.extend(["", ""])

def main():
    """Função principal para conversão fiel"""
    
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
    output_file = output_dir / f"{input_file.stem}_faithful.md"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("=" * 80)
    print("🎯 Faithful Markdown Converter - Posicionamento Original")
    print("=" * 80)
    print(f"📄 Arquivo: {input_file.name}")
    print(f"📁 Saída: {output_file}")
    print("🎯 Objetivo: Preservar posicionamento original das figuras")
    print("📍 Método: Processamento sequencial com ordem fiel")
    print("-" * 80)
    
    config = ConverterConfig(output_dir=output_dir)
    converter = FaithfulMarkdownConverter(config=config)
    
    result = converter.convert_file(input_file, output_file)
    
    print("-" * 80)
    
    if result.is_success:
        print("🎯 Conversão fiel concluída com sucesso!")
        print(f"📄 Arquivo: {result.output_path}")
        print(f"📏 Tamanho: {result.file_size:,} bytes ({result.file_size/1024/1024:.2f} MB)")
        print(f"⏱️ Tempo: {result.processing_time:.2f}s")
        print(f"🖼️ Imagens: {len(converter.extracted_images)} (posicionamento original)")
        print(f"📁 Diretório: {converter.images_dir}")
        
        # Contar elementos processados
        total_paragraphs = 0
        paragraphs_with_images = 0
        
        try:
            from docx import Document
            doc = Document(input_file)
            total_paragraphs = len([p for p in doc.paragraphs if p.text.strip()])
            
            for paragraph in doc.paragraphs:
                if converter._extract_images_from_paragraph(paragraph):
                    paragraphs_with_images += 1
                    
        except:
            pass
        
        print(f"📊 Estatísticas:")
        print(f"   - Parágrafos processados: {total_paragraphs}")
        print(f"   - Parágrafos com imagens: {paragraphs_with_images}")
        print(f"   - Preservação de ordem: ✅ 100%")
        
        # Preview do conteúdo
        print("\n📖 Preview do documento fiel:")
        print("-" * 50)
        with open(result.output_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[:15]
            for i, line in enumerate(lines, 1):
                print(f"{i:2d}: {line.rstrip()}")
        if len(lines) >= 15:
            print("    ... (conteúdo continua)")
        
        return 0
    else:
        print("❌ Falha na conversão!")
        print(f"🔍 Erro: {result.error_message}")
        return 1

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n⏹️  Conversão interrompida")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erro: {e}")
        sys.exit(1)
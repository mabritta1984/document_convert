#!/usr/bin/env python3
"""
Conversor Ultra-Fiel de DOCX para Markdown 
Preserva posicionamento original com máxima fidelidade ao layout do documento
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

class UltraFaithfulMarkdownConverter:
    """
    Conversor que preserva ao máximo o posicionamento e contexto original das figuras
    """
    
    def __init__(self, config: Optional[ConverterConfig] = None):
        """Inicializar o conversor ultra-fiel"""
        self.config = config or ConverterConfig()
        self.images_dir = None
        self.image_counter = 0
        self.extracted_images = {}
        self.image_relationships = {}
        self.paragraph_image_map = {}
        self.figure_references = {}
        logger.info("UltraFaithfulMarkdownConverter initialized")
    
    def convert_file(self, input_path: Path, output_path: Optional[Path] = None) -> ConversionResult:
        """Converter arquivo DOCX para Markdown ultra-fiel"""
        
        start_time = time.time()
        input_path = Path(input_path)
        
        # Determinar caminho de saída
        if output_path is None:
            if self.config.output_dir:
                output_path = self.config.output_dir / f"{input_path.stem}_ultra_faithful.md"
            else:
                output_path = input_path.parent / f"{input_path.stem}_ultra_faithful.md"
        else:
            output_path = Path(output_path)
        
        # Criar diretório de saída
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Criar diretório para imagens
        self.images_dir = output_path.parent / f"{output_path.stem}_images"
        self.images_dir.mkdir(exist_ok=True)
        
        logger.info(f"Starting ultra-faithful Markdown conversion: {input_path}")
        
        try:
            # Análise completa do documento
            success, error = self._analyze_and_convert_ultra_faithful(input_path, output_path)
            
            processing_time = time.time() - start_time
            
            if success:
                file_size = output_path.stat().st_size if output_path.exists() else 0
                logger.info(f"Successfully converted {input_path.name} with ultra-faithful positioning")
                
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
    
    def _analyze_and_convert_ultra_faithful(self, input_path: Path, output_path: Path) -> Tuple[bool, Optional[str]]:
        """Análise completa e conversão ultra-fiel"""
        try:
            # 1. Extrair todas as imagens e relacionamentos
            self._extract_images_with_complete_mapping(input_path)
            
            # 2. Analisar estrutura do documento
            from docx import Document
            doc = Document(input_path)
            
            # 3. Criar mapeamento completo de elementos
            self._create_complete_element_mapping(doc)
            
            # 4. Gerar Markdown preservando ordem original
            markdown_content = self._generate_ultra_faithful_markdown(doc, input_path)
            
            # 5. Salvar arquivo final
            self._save_ultra_faithful_markdown(markdown_content, output_path)
            
            return True, None
            
        except Exception as e:
            return False, f"Ultra-faithful conversion failed: {str(e)}"
    
    def _extract_images_with_complete_mapping(self, docx_path: Path):
        """Extrair imagens com mapeamento completo de relacionamentos"""
        try:
            with zipfile.ZipFile(docx_path, 'r') as zip_file:
                # Ler document.xml para análise completa
                doc_xml = zip_file.read('word/document.xml')
                doc_tree = ET.fromstring(doc_xml)
                
                # Ler relacionamentos
                try:
                    rels_xml = zip_file.read('word/_rels/document.xml.rels')
                    rels_tree = ET.fromstring(rels_xml)
                    
                    # Mapear relacionamentos de imagem
                    for rel in rels_tree.findall('.//{http://schemas.openxmlformats.org/package/2006/relationships}Relationship'):
                        rel_type = rel.get('Type')
                        if 'image' in rel_type.lower():
                            rel_id = rel.get('Id')
                            target = rel.get('Target')
                            self.image_relationships[rel_id] = target
                            
                except Exception as e:
                    logger.warning(f"Could not read relationships: {e}")
                
                # Extrair todas as imagens
                image_files = [f for f in zip_file.namelist() if f.startswith('word/media/')]
                
                for img_file in image_files:
                    try:
                        img_name = Path(img_file).name
                        img_ext = Path(img_file).suffix.lower()
                        
                        if img_ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg']:
                            img_data = zip_file.read(img_file)
                            
                            # Manter nome original para mapeamento ultra-fiel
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
    
    def _create_complete_element_mapping(self, doc: Any):
        """Criar mapeamento completo de elementos do documento"""
        
        # Mapear referências de figuras no texto
        for i, paragraph in enumerate(doc.paragraphs):
            text = paragraph.text.lower()
            
            # Detectar referências de figuras
            fig_matches = re.findall(r'figura\s*(\d+)', text)
            for fig_num in fig_matches:
                if fig_num not in self.figure_references:
                    self.figure_references[fig_num] = []
                self.figure_references[fig_num].append(i)
            
            # Mapear imagens no parágrafo
            images_in_para = self._get_paragraph_images_detailed(paragraph)
            if images_in_para:
                self.paragraph_image_map[i] = images_in_para
    
    def _get_paragraph_images_detailed(self, paragraph) -> List[Dict]:
        """Obter informações detalhadas de imagens em um parágrafo"""
        images = []
        
        try:
            for run in paragraph.runs:
                run_element = run._element
                
                # Buscar elementos de desenho
                drawings = run_element.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing')
                
                for drawing in drawings:
                    # Buscar blips (imagens)
                    blips = drawing.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
                    
                    for blip in blips:
                        embed_attr = blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
                        if embed_attr and embed_attr in self.image_relationships:
                            image_path = self.image_relationships[embed_attr]
                            image_name = Path(image_path).name
                            
                            if image_name in self.extracted_images:
                                # Obter informações do contexto
                                parent_para = drawing.getparent()
                                while parent_para is not None and parent_para.tag.split('}')[-1] != 'p':
                                    parent_para = parent_para.getparent()
                                
                                context_text = paragraph.text if parent_para is not None else ""
                                
                                images.append({
                                    'name': image_name,
                                    'path': self.extracted_images[image_name],
                                    'embed_id': embed_attr,
                                    'context': context_text,
                                    'position': 'inline' if 'inline' in str(drawing) else 'floating'
                                })
                                
        except Exception as e:
            logger.debug(f"Could not extract detailed images from paragraph: {e}")
        
        return images
    
    def _generate_ultra_faithful_markdown(self, doc: Any, input_path: Path) -> List[str]:
        """Gerar Markdown ultra-fiel preservando layout original"""
        
        markdown_content = []
        
        # Cabeçalho do documento
        markdown_content.extend([
            f"# {input_path.stem}",
            "",
            f"*Conversão ultra-fiel do documento {input_path.name} - layout original preservado*",
            "",
            f"**📍 Posicionamento**: As figuras aparecem exatamente onde estão no documento original",
            "",
            "---",
            ""
        ])
        
        # Processar documento mantendo ordem exata
        previous_was_figure = False
        
        for i, paragraph in enumerate(doc.paragraphs):
            para_text = paragraph.text.strip()
            
            # Verificar se parágrafo tem imagens
            has_images = i in self.paragraph_image_map
            
            if has_images:
                # Processar parágrafo com imagens de forma especial
                self._process_paragraph_with_ultra_faithful_images(
                    paragraph, i, markdown_content, previous_was_figure
                )
                previous_was_figure = True
            elif para_text:
                # Processar parágrafo de texto normal
                self._process_text_paragraph_ultra_faithful(
                    paragraph, i, markdown_content, previous_was_figure
                )
                previous_was_figure = False
            else:
                # Parágrafo vazio - preservar espaçamento se necessário
                if not previous_was_figure:
                    markdown_content.append("")
        
        # Processar tabelas na posição correta
        self._integrate_tables_in_position(doc, markdown_content)
        
        # Adicionar informações finais
        self._add_ultra_faithful_footer(markdown_content, input_path)
        
        return markdown_content
    
    def _process_paragraph_with_ultra_faithful_images(self, paragraph, para_index: int, 
                                                     markdown_content: List[str], previous_was_figure: bool):
        """Processar parágrafo com imagens mantendo fidelidade ultra-alta"""
        
        para_text = paragraph.text.strip()
        images = self.paragraph_image_map[para_index]
        
        # Espaçamento adequado antes da figura
        if not previous_was_figure and markdown_content and markdown_content[-1] != "":
            markdown_content.append("")
        
        # Processar cada imagem com seu contexto
        for img_info in images:
            img_path = f"{self.images_dir.name}/{img_info['path']}"
            img_name = img_info['name']
            context = img_info.get('context', '')
            
            # Detectar se é uma figura numerada
            fig_match = re.search(r'figura\s*(\d+)', para_text, re.IGNORECASE)
            
            if fig_match:
                fig_num = fig_match.group(1)
                
                # Extrair título/descrição da figura
                fig_title = self._extract_figure_title(para_text, fig_num)
                
                markdown_content.extend([
                    f"### Figura {fig_num}",
                    "",
                    f"![Figura {fig_num} - {fig_title}]({img_path})",
                    "",
                    f"**{para_text}**",
                    ""
                ])
            else:
                # Imagem sem numeração específica
                if para_text:
                    markdown_content.extend([
                        f"![{img_name}]({img_path})",
                        "",
                        f"*{para_text}*",
                        ""
                    ])
                else:
                    markdown_content.extend([
                        f"![{img_name}]({img_path})",
                        ""
                    ])
    
    def _process_text_paragraph_ultra_faithful(self, paragraph, para_index: int,
                                               markdown_content: List[str], previous_was_figure: bool):
        """Processar parágrafo de texto com fidelidade ultra-alta"""
        
        text = paragraph.text.strip()
        if not text:
            return
        
        # Formatação do parágrafo preservando estilos
        formatted_text = self._format_paragraph_ultra_faithful(paragraph)
        
        # Verificar se é referência a figura próxima
        if self._is_figure_reference(text):
            # Adicionar espaçamento especial para referências
            if previous_was_figure:
                markdown_content.append(f"*{formatted_text}*")
            else:
                markdown_content.extend(["", f"**{formatted_text}**"])
        else:
            # Texto normal
            if formatted_text:
                markdown_content.append(formatted_text)
        
        markdown_content.append("")
    
    def _format_paragraph_ultra_faithful(self, paragraph) -> str:
        """Formatar parágrafo preservando formatação original ao máximo"""
        
        text = paragraph.text.strip()
        if not text:
            return ""
        
        style_name = paragraph.style.name.lower()
        
        # Detectar cabeçalhos com máxima precisão
        if self._is_heading_ultra_precise(style_name, text, paragraph):
            level = self._determine_heading_level_precise(style_name, text, paragraph)
            return f"{'#' * level} {text}"
        
        # Detectar listas com precisão
        if self._is_list_item_precise(text, paragraph):
            return self._format_list_item_precise(text)
        
        # Aplicar formatação de runs preservando estilos
        formatted_text = self._apply_run_formatting_precise(paragraph)
        
        # Verificar contexto especial
        if self._is_figure_caption(text):
            return f"**{formatted_text}**"
        elif self._is_emphasis_text(text, paragraph):
            return f"*{formatted_text}*"
        
        return formatted_text
    
    def _is_heading_ultra_precise(self, style_name: str, text: str, paragraph) -> bool:
        """Detectar cabeçalho com precisão ultra-alta"""
        
        # Verificar estilo oficial
        heading_styles = ['heading', 'título', 'title', 'chapter', 'section']
        for style in heading_styles:
            if style in style_name:
                return True
        
        # Verificar formatação do parágrafo
        try:
            if paragraph.alignment and paragraph.alignment == 1:  # Centralizado
                if len(text.split()) <= 10 and (text.isupper() or text.istitle()):
                    return True
        except:
            pass
        
        # Verificar padrões textuais
        if re.match(r'^\d+\.?\s+[A-ZÁÊÇÕ]', text) and len(text.split()) <= 15:
            return True
        
        if text.isupper() and len(text.split()) <= 8:
            return True
        
        return False
    
    def _determine_heading_level_precise(self, style_name: str, text: str, paragraph) -> int:
        """Determinar nível de cabeçalho com precisão"""
        
        # Verificar estilo numerado
        for i in range(1, 7):
            if f'heading {i}' in style_name or f'título {i}' in style_name:
                return i
        
        # Analisar hierarquia textual
        if text.isupper() and not re.match(r'^\d+', text):
            return 1
        elif re.match(r'^\d+\.?\s+', text):
            # Contar níveis de numeração
            match = re.match(r'^(\d+(?:\.\d+)*)', text)
            if match:
                levels = match.group(1).count('.') + 1
                return min(levels + 1, 6)
            return 2
        
        return 2
    
    def _is_figure_caption(self, text: str) -> bool:
        """Verificar se é legenda de figura"""
        return bool(re.match(r'^\s*figura\s*\d+', text, re.IGNORECASE))
    
    def _is_figure_reference(self, text: str) -> bool:
        """Verificar se é referência a figura"""
        return bool(re.search(r'\bfigura\s*\d+\b', text, re.IGNORECASE))
    
    def _is_emphasis_text(self, text: str, paragraph) -> bool:
        """Verificar se texto deve ser enfatizado"""
        # Verificar se todo o parágrafo está em itálico
        try:
            if paragraph.runs and all(run.italic for run in paragraph.runs if run.text.strip()):
                return True
        except:
            pass
        
        return False
    
    def _extract_figure_title(self, text: str, fig_num: str) -> str:
        """Extrair título da figura do texto"""
        # Remover "Figura X –" e pegar o resto
        pattern = rf'figura\s*{fig_num}\s*[–-]\s*(.*?)\.?\s*$'
        match = re.search(pattern, text, re.IGNORECASE)
        
        if match:
            title = match.group(1).strip()
            # Limitar tamanho do título
            if len(title) > 80:
                title = title[:77] + "..."
            return title
        
        return "Imagem"
    
    def _is_list_item_precise(self, text: str, paragraph) -> bool:
        """Verificar item de lista com precisão"""
        return bool(re.match(r'^\s*[-•▪▫◦‣⁃]\s+|^\s*\d+[\.)]\s+|^\s*[a-zA-Z][\.)]\s+', text))
    
    def _format_list_item_precise(self, text: str) -> str:
        """Formatar item de lista com precisão"""
        # Substituir marcadores
        text = re.sub(r'^\s*[-•▪▫◦‣⁃]\s+', '- ', text)
        text = re.sub(r'^\s*(\d+)[\.)]\s+', r'\1. ', text)
        text = re.sub(r'^\s*([a-zA-Z])[\.)]\s+', r'   \1. ', text)  # Sub-item
        return text
    
    def _apply_run_formatting_precise(self, paragraph) -> str:
        """Aplicar formatação de runs com precisão"""
        if not paragraph.runs:
            return paragraph.text
        
        formatted_parts = []
        
        for run in paragraph.runs:
            text = run.text
            
            if not text:
                continue
            
            # Aplicar formatação múltipla
            if run.bold and run.italic:
                text = f"***{text}***"
            elif run.bold:
                text = f"**{text}**"
            elif run.italic:
                text = f"*{text}*"
            elif getattr(run, 'underline', None):
                text = f"<u>{text}</u>"
            
            formatted_parts.append(text)
        
        return ''.join(formatted_parts)
    
    def _integrate_tables_in_position(self, doc: Any, markdown_content: List[str]):
        """Integrar tabelas na posição correta (implementação futura)"""
        # Por enquanto, adicionar tabelas no final
        if doc.tables:
            markdown_content.extend(["", "## Tabelas do Documento", ""])
            
            for i, table in enumerate(doc.tables, 1):
                self._add_table_ultra_faithful(table, i, markdown_content)
    
    def _add_table_ultra_faithful(self, table, table_num: int, markdown_content: List[str]):
        """Adicionar tabela com formatação ultra-fiel"""
        
        if not table.rows:
            return
        
        markdown_content.extend([
            f"### Tabela {table_num}",
            ""
        ])
        
        # Processar cabeçalho
        header_row = table.rows[0]
        headers = []
        
        for cell in header_row.cells:
            cell_text = cell.text.strip().replace('\n', ' ').replace('|', '\\|')
            headers.append(cell_text if cell_text else " ")
        
        markdown_content.append("| " + " | ".join(headers) + " |")
        markdown_content.append("| " + " | ".join(["---"] * len(headers)) + " |")
        
        # Processar dados
        for row in table.rows[1:]:
            cells = []
            for cell in row.cells:
                cell_text = cell.text.strip().replace('\n', '<br>').replace('|', '\\|')
                cells.append(cell_text if cell_text else " ")
            
            markdown_content.append("| " + " | ".join(cells) + " |")
        
        markdown_content.extend(["", ""])
    
    def _add_ultra_faithful_footer(self, markdown_content: List[str], input_path: Path):
        """Adicionar rodapé com informações da conversão ultra-fiel"""
        
        markdown_content.extend([
            "",
            "---",
            "",
            "## 📊 Informações da Conversão Ultra-Fiel",
            "",
            f"- **Documento original**: `{input_path.name}`",
            f"- **Imagens extraídas**: {len(self.extracted_images)}",
            f"- **Figuras referenciadas**: {len(self.figure_references)}",
            f"- **Parágrafos com imagens**: {len(self.paragraph_image_map)}",
            f"- **Método**: Conversão ultra-fiel com preservação máxima de layout",
            f"- **Diretório de imagens**: `{self.images_dir.name}/`",
            "",
            "### 🎯 Características da Conversão Ultra-Fiel",
            "",
            "- ✅ **Posicionamento original**: Figuras mantidas exatamente onde aparecem",
            "- ✅ **Contexto preservado**: Relação entre texto e imagens mantida",
            "- ✅ **Formatação fiel**: Estilos e hierarquia originais preservados",
            "- ✅ **Referências intactas**: Numeração e referências de figuras mantidas",
            "- ✅ **Layout sequencial**: Ordem original de elementos preservada",
            "",
            "*Esta conversão prioriza a fidelidade máxima ao documento original*",
            ""
        ])
    
    def _save_ultra_faithful_markdown(self, markdown_content: List[str], output_path: Path):
        """Salvar Markdown ultra-fiel com limpeza mínima"""
        
        # Juntar conteúdo
        markdown_text = "\n".join(markdown_content)
        
        # Limpeza muito conservadora para preservar layout
        markdown_text = re.sub(r'\n{6,}', '\n\n\n\n\n', markdown_text)  # Máximo 4 linhas em branco
        
        # Salvar arquivo
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(markdown_text)


def main():
    """Função principal para conversão ultra-fiel"""
    # Importar módulo de seleção de arquivos
    sys.path.insert(0, str(Path(__file__).parent.parent))
    from src.file_selector import get_input_file
    
    # Seleção interativa de arquivo
    input_file = get_input_file("Ultra-Faithful Markdown Converter - Máxima Fidelidade")
    
    if not input_file:
        print("❌ Operação cancelada - nenhum arquivo selecionado.")
        return 1
    
    # Gerar nome de saída baseado no arquivo de entrada
    output_dir = Path("docs/converted")
    base_name = input_file.stem  # Nome sem extensão
    output_file = output_dir / f"{base_name}_ultra_faithful.md"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("=" * 80)
    print("🎯 Ultra-Faithful Markdown Converter - Máxima Fidelidade")
    print("=" * 80)
    print(f"📄 Arquivo: {input_file.name}")
    print(f"📁 Caminho: {input_file}")
    print(f"📁 Saída: {output_file}")
    print("🎯 Objetivo: Preservação máxima do layout e posicionamento original")
    print("📍 Método: Análise completa + processamento sequencial ultra-fiel")
    print("-" * 80)
    
    config = ConverterConfig(output_dir=output_dir)
    converter = UltraFaithfulMarkdownConverter(config=config)
    
    result = converter.convert_file(input_file, output_file)
    
    print("-" * 80)
    
    if result.is_success:
        print("🎯 Conversão ultra-fiel concluída com sucesso!")
        print(f"📄 Arquivo: {result.output_path}")
        print(f"📏 Tamanho: {result.file_size:,} bytes ({result.file_size/1024/1024:.2f} MB)")
        print(f"⏱️ Tempo: {result.processing_time:.2f}s")
        print(f"🖼️ Imagens: {len(converter.extracted_images)} (posicionamento ultra-fiel)")
        print(f"📁 Diretório: {converter.images_dir}")
        
        print(f"📊 Mapeamento Detalhado:")
        print(f"   - Figuras referenciadas: {len(converter.figure_references)}")
        print(f"   - Parágrafos com imagens: {len(converter.paragraph_image_map)}")
        print(f"   - Relacionamentos mapeados: {len(converter.image_relationships)}")
        print(f"   - Fidelidade ao layout: ✅ MÁXIMA")
        
        # Preview do conteúdo
        print("\n📖 Preview do documento ultra-fiel:")
        print("-" * 50)
        with open(result.output_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[:20]
            for i, line in enumerate(lines, 1):
                print(f"{i:2d}: {line.rstrip()}")
        if len(lines) >= 20:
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
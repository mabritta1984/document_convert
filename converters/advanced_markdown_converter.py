#!/usr/bin/env python3
"""
Conversor Avançado de DOCX para Markdown com Extração de Imagens e Formatação Rica
"""

import sys
from pathlib import Path
import time
import re
import zipfile
import base64
from typing import Optional, List, Dict, Tuple
from io import BytesIO

# Adicionar o diretório raiz ao path para imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import ConverterConfig, ConversionResult
from src.logger import get_logger

logger = get_logger(__name__)

class AdvancedMarkdownConverter:
    """
    Conversor avançado de DOCX para Markdown com extração de imagens e formatação rica
    """
    
    def __init__(self, config: Optional[ConverterConfig] = None):
        """Inicializar o conversor avançado"""
        self.config = config or ConverterConfig()
        self.images_dir = None
        self.image_counter = 0
        self.extracted_images = {}
        logger.info("AdvancedMarkdownConverter initialized")
    
    def convert_file(self, input_path: Path, output_path: Optional[Path] = None, 
                    extract_images: bool = True) -> ConversionResult:
        """Converter arquivo DOCX para Markdown avançado"""
        
        start_time = time.time()
        input_path = Path(input_path)
        
        # Determinar caminho de saída
        if output_path is None:
            if self.config.output_dir:
                output_path = self.config.output_dir / f"{input_path.stem}_advanced.md"
            else:
                output_path = input_path.parent / f"{input_path.stem}_advanced.md"
        else:
            output_path = Path(output_path)
        
        # Criar diretório de saída
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Criar diretório para imagens se necessário
        if extract_images:
            self.images_dir = output_path.parent / f"{output_path.stem}_images"
            self.images_dir.mkdir(exist_ok=True)
        
        logger.info(f"Starting advanced Markdown conversion: {input_path}")
        
        try:
            # Extrair imagens primeiro se solicitado
            if extract_images:
                self._extract_images_from_docx(input_path)
            
            # Converter documento
            success, error = self._convert_to_advanced_markdown(input_path, output_path, extract_images)
            
            processing_time = time.time() - start_time
            
            if success:
                file_size = output_path.stat().st_size if output_path.exists() else 0
                logger.info(f"Successfully converted {input_path.name} to advanced Markdown")
                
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
    
    def _extract_images_from_docx(self, docx_path: Path):
        """Extrair imagens do arquivo DOCX"""
        try:
            with zipfile.ZipFile(docx_path, 'r') as zip_file:
                image_files = [f for f in zip_file.namelist() if f.startswith('word/media/')]
                
                for img_file in image_files:
                    try:
                        # Determinar extensão da imagem
                        img_name = Path(img_file).name
                        img_ext = Path(img_file).suffix.lower()
                        
                        if img_ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg']:
                            # Extrair e salvar imagem
                            img_data = zip_file.read(img_file)
                            
                            # Gerar nome único para a imagem
                            self.image_counter += 1
                            new_img_name = f"image_{self.image_counter:03d}{img_ext}"
                            img_output_path = self.images_dir / new_img_name
                            
                            with open(img_output_path, 'wb') as img_output:
                                img_output.write(img_data)
                            
                            # Mapear nome original para novo nome
                            self.extracted_images[img_name] = new_img_name
                            
                            logger.info(f"Extracted image: {img_name} -> {new_img_name}")
                    
                    except Exception as e:
                        logger.warning(f"Failed to extract image {img_file}: {e}")
                        
        except Exception as e:
            logger.error(f"Failed to extract images from {docx_path}: {e}")
    
    def _convert_to_advanced_markdown(self, input_path: Path, output_path: Path, 
                                    extract_images: bool) -> Tuple[bool, Optional[str]]:
        """Converter para Markdown avançado com formatação rica"""
        try:
            from docx import Document
            from docx.shared import Inches
            
            # Tentar importar enums de alinhamento
            try:
                from docx.enum.text import WD_ALIGN_PARAGRAPH
                alignment_available = True
            except ImportError:
                alignment_available = False
                WD_ALIGN_PARAGRAPH = None
            
            # Carregar documento
            doc = Document(input_path)
            markdown_content = []
            
            # Adicionar cabeçalho do documento
            markdown_content.append(f"# {input_path.stem}")
            markdown_content.append("")
            markdown_content.append(f"*Documento convertido automaticamente de {input_path.name}*")
            markdown_content.append("")
            markdown_content.append("---")
            markdown_content.append("")
            
            # Processar parágrafos com formatação avançada
            for paragraph in doc.paragraphs:
                md_paragraph = self._process_paragraph_advanced(paragraph, extract_images)
                if md_paragraph:
                    markdown_content.extend(md_paragraph)
            
            # Processar tabelas com formatação avançada
            for table in doc.tables:
                md_table = self._process_table_advanced(table)
                if md_table:
                    markdown_content.extend(md_table)
            
            # Adicionar seção de imagens se existirem
            if extract_images and self.extracted_images:
                markdown_content.append("")
                markdown_content.append("---")
                markdown_content.append("")
                markdown_content.append("## 📸 Galeria de Imagens")
                markdown_content.append("")
                
                for original_name, new_name in self.extracted_images.items():
                    img_rel_path = f"{output_path.stem}_images/{new_name}"
                    markdown_content.append(f"### {original_name}")
                    markdown_content.append(f"![{original_name}]({img_rel_path})")
                    markdown_content.append("")
            
            # Adicionar rodapé
            markdown_content.append("")
            markdown_content.append("---")
            markdown_content.append("")
            markdown_content.append("*Documento processado pelo Advanced Document Converter*")
            markdown_content.append("")
            
            # Salvar arquivo
            markdown_text = "\n".join(markdown_content)
            
            # Limpeza final
            markdown_text = re.sub(r'\n{4,}', '\n\n\n', markdown_text)  # Máximo 2 linhas em branco
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(markdown_text)
            
            return True, None
            
        except Exception as e:
            return False, f"Advanced Markdown conversion failed: {str(e)}"
    
    def _process_paragraph_advanced(self, paragraph, extract_images: bool) -> List[str]:
        """Processar parágrafo com formatação avançada"""
        if not paragraph.text.strip():
            return [""]
        
        text = paragraph.text.strip()
        style_name = paragraph.style.name.lower()
        result = []
        
        # Detectar e processar diferentes tipos de conteúdo
        
        # Cabeçalhos
        if self._is_heading(style_name, text):
            level = self._get_heading_level(style_name, text)
            result.append(f"{'#' * level} {text}")
            result.append("")
            return result
        
        # Figuras e legendas
        if text.lower().startswith('figura'):
            result.append(self._format_figure_reference(text, extract_images))
            result.append("")
            return result
        
        # Listas
        if self._is_list_item(text):
            result.append(self._format_list_item(text))
            return result
        
        # Citações
        if self._is_quote(paragraph):
            result.append(f"> {text}")
            result.append("")
            return result
        
        # Texto formatado (negrito, itálico)
        formatted_text = self._apply_text_formatting(paragraph)
        
        # Alinhamento (simplificado)
        result.append(formatted_text)
        
        result.append("")
        return result
    
    def _process_table_advanced(self, table) -> List[str]:
        """Processar tabela com formatação avançada"""
        if not table.rows:
            return []
        
        result = []
        result.append("")
        result.append("<!-- Tabela extraída do documento -->")
        
        # Cabeçalho da tabela
        header_row = table.rows[0]
        header_cells = []
        
        for cell in header_row.cells:
            cell_text = cell.text.strip().replace('\n', ' ')
            if not cell_text:
                cell_text = " "
            header_cells.append(cell_text)
        
        # Criar cabeçalho Markdown
        result.append("| " + " | ".join(header_cells) + " |")
        
        # Criar linha separadora com alinhamento
        separators = []
        for i, cell in enumerate(header_row.cells):
            # Detectar alinhamento (simplificado)
            if len(header_cells[i]) > 10:
                separators.append(":---:")  # Centro para células longas
            else:
                separators.append("---")    # Esquerda para células curtas
        
        result.append("| " + " | ".join(separators) + " |")
        
        # Processar linhas de dados
        for row in table.rows[1:]:
            data_cells = []
            for cell in row.cells:
                cell_text = cell.text.strip().replace('\n', '<br>')
                if not cell_text:
                    cell_text = " "
                data_cells.append(cell_text)
            
            result.append("| " + " | ".join(data_cells) + " |")
        
        result.append("")
        return result
    
    def _is_heading(self, style_name: str, text: str) -> bool:
        """Verificar se é um cabeçalho"""
        heading_indicators = [
            'heading', 'título', 'title', 'header'
        ]
        
        # Verificar estilo
        for indicator in heading_indicators:
            if indicator in style_name:
                return True
        
        # Verificar padrões no texto
        if re.match(r'^\d+\.?\s+[A-ZÁÊÇÕ]', text):  # "1. Introdução", "2.1 Metodologia"
            return True
        
        if text.isupper() and len(text.split()) <= 5:  # Títulos em maiúscula
            return True
        
        return False
    
    def _get_heading_level(self, style_name: str, text: str) -> int:
        """Determinar nível do cabeçalho"""
        # Verificar estilo
        if 'heading 1' in style_name or 'título 1' in style_name:
            return 1
        elif 'heading 2' in style_name or 'título 2' in style_name:
            return 2
        elif 'heading 3' in style_name or 'título 3' in style_name:
            return 3
        elif 'heading 4' in style_name or 'título 4' in style_name:
            return 4
        elif 'heading 5' in style_name or 'título 5' in style_name:
            return 5
        elif 'heading 6' in style_name or 'título 6' in style_name:
            return 6
        
        # Determinar nível por padrão numérico
        match = re.match(r'^(\d+)\.(\d+)?\.?', text)
        if match:
            if match.group(2):  # "2.1"
                return 3
            else:  # "2"
                return 2
        
        # Padrão simples
        if re.match(r'^\d+\.?\s+', text):
            return 2
        
        # Título em maiúscula
        if text.isupper():
            return 1
        
        return 2  # Padrão
    
    def _format_figure_reference(self, text: str, extract_images: bool) -> str:
        """Formatar referência de figura"""
        # Extrair número da figura
        match = re.match(r'Figura\s+(\d+)', text, re.IGNORECASE)
        if match:
            fig_num = match.group(1)
            
            if extract_images:
                # Tentar encontrar imagem correspondente
                img_name = f"image_{int(fig_num):03d}"
                for original, new in self.extracted_images.items():
                    if new.startswith(img_name):
                        img_path = f"{self.images_dir.name}/{new}"
                        return f"**{text}**\n\n![Figura {fig_num}]({img_path})\n\n*{text}*"
            
            return f"**📊 {text}**"
        
        return f"**📊 {text}**"
    
    def _is_list_item(self, text: str) -> bool:
        """Verificar se é item de lista"""
        list_patterns = [
            r'^\s*[-•▪▫]\s+',  # Marcadores
            r'^\s*\d+[\.)]\s+',  # Numeração
            r'^\s*[a-z][\.)]\s+',  # Letras
            r'^\s*[A-Z][\.)]\s+'   # Letras maiúsculas
        ]
        
        for pattern in list_patterns:
            if re.match(pattern, text):
                return True
        
        return False
    
    def _format_list_item(self, text: str) -> str:
        """Formatar item de lista"""
        # Substituir marcadores por markdown
        text = re.sub(r'^\s*[-•▪▫]\s+', '- ', text)
        text = re.sub(r'^\s*(\d+)[\.)]\s+', r'\1. ', text)
        return text
    
    def _is_quote(self, paragraph) -> bool:
        """Verificar se é uma citação"""
        style_name = paragraph.style.name.lower()
        return 'quote' in style_name or 'citação' in style_name
    
    def _apply_text_formatting(self, paragraph) -> str:
        """Aplicar formatação de texto (negrito, itálico)"""
        text_parts = []
        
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
            
            text_parts.append(text)
        
        return ''.join(text_parts)

def main():
    """Função principal para conversão avançada"""
    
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
    output_file = output_dir / f"{input_file.stem}_advanced.md"
    
    # Criar diretório de saída
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("=" * 70)
    print("📄 Advanced Markdown Converter")
    print("=" * 70)
    print(f"📄 Convertendo: {input_file.name}")
    print(f"📁 Saída: {output_file}")
    print("🖼️ Extração de imagens: Habilitada")
    print("-" * 70)
    
    # Configurar e executar conversor
    config = ConverterConfig(output_dir=output_dir)
    converter = AdvancedMarkdownConverter(config=config)
    
    result = converter.convert_file(input_file, output_file, extract_images=True)
    
    print("-" * 70)
    
    if result.is_success:
        print("✅ Conversão avançada bem-sucedida!")
        print(f"📄 Arquivo salvo: {result.output_path}")
        print(f"📏 Tamanho: {result.file_size:,} bytes ({result.file_size/1024/1024:.2f} MB)")
        print(f"⏱️ Tempo: {result.processing_time:.2f}s")
        
        # Mostrar estatísticas de imagens
        if converter.extracted_images:
            print(f"🖼️ Imagens extraídas: {len(converter.extracted_images)}")
            print(f"📁 Diretório de imagens: {converter.images_dir}")
            
            print("\n📸 Imagens extraídas:")
            for original, new in list(converter.extracted_images.items())[:5]:
                print(f"   - {original} → {new}")
            if len(converter.extracted_images) > 5:
                print(f"   ... e mais {len(converter.extracted_images) - 5} imagens")
        
        # Mostrar preview do conteúdo
        print("\n📖 Preview do conteúdo convertido:")
        print("-" * 50)
        with open(result.output_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[:15]
            for i, line in enumerate(lines, 1):
                print(f"{i:2d}: {line.rstrip()}")
        if len(lines) >= 15:
            print("    ... (conteúdo truncado)")
        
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
        print("\n⏹️  Conversão interrompida pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        sys.exit(1)
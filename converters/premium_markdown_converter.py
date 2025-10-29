#!/usr/bin/env python3
"""
Conversor Premium de DOCX para Markdown com Galeria de Imagens e Formatação Profissional
"""

import sys
from pathlib import Path
import time
import re
import zipfile
from typing import Optional, List, Dict, Tuple

# Adicionar o diretório raiz ao path para imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config import ConverterConfig, ConversionResult
from src.logger import get_logger

logger = get_logger(__name__)

class PremiumMarkdownConverter:
    """
    Conversor premium de DOCX para Markdown com recursos avançados
    """
    
    def __init__(self, config: Optional[ConverterConfig] = None):
        """Inicializar o conversor premium"""
        self.config = config or ConverterConfig()
        self.images_dir = None
        self.image_counter = 0
        self.extracted_images = {}
        self.figure_references = {}
        self.table_counter = 0
        logger.info("PremiumMarkdownConverter initialized")
    
    def convert_file(self, input_path: Path, output_path: Optional[Path] = None) -> ConversionResult:
        """Converter arquivo DOCX para Markdown premium"""
        
        start_time = time.time()
        input_path = Path(input_path)
        
        # Determinar caminho de saída
        if output_path is None:
            if self.config.output_dir:
                output_path = self.config.output_dir / f"{input_path.stem}_premium.md"
            else:
                output_path = input_path.parent / f"{input_path.stem}_premium.md"
        else:
            output_path = Path(output_path)
        
        # Criar diretório de saída
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Criar diretório para imagens
        self.images_dir = output_path.parent / f"{output_path.stem}_assets"
        self.images_dir.mkdir(exist_ok=True)
        
        logger.info(f"Starting premium Markdown conversion: {input_path}")
        
        try:
            # Extrair imagens
            self._extract_images_from_docx(input_path)
            
            # Converter documento
            success, error = self._convert_to_premium_markdown(input_path, output_path)
            
            processing_time = time.time() - start_time
            
            if success:
                file_size = output_path.stat().st_size if output_path.exists() else 0
                logger.info(f"Successfully converted {input_path.name} to premium Markdown")
                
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
        """Extrair imagens do arquivo DOCX organizadamente"""
        try:
            with zipfile.ZipFile(docx_path, 'r') as zip_file:
                image_files = [f for f in zip_file.namelist() if f.startswith('word/media/')]
                
                for img_file in image_files:
                    try:
                        img_name = Path(img_file).name
                        img_ext = Path(img_file).suffix.lower()
                        
                        if img_ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg']:
                            img_data = zip_file.read(img_file)
                            
                            # Gerar nome organizado
                            self.image_counter += 1
                            new_img_name = f"fig_{self.image_counter:02d}{img_ext}"
                            img_output_path = self.images_dir / new_img_name
                            
                            with open(img_output_path, 'wb') as img_output:
                                img_output.write(img_data)
                            
                            self.extracted_images[img_name] = new_img_name
                            logger.info(f"Extracted: {img_name} -> {new_img_name}")
                    
                    except Exception as e:
                        logger.warning(f"Failed to extract {img_file}: {e}")
                        
        except Exception as e:
            logger.error(f"Failed to extract images: {e}")
    
    def _convert_to_premium_markdown(self, input_path: Path, output_path: Path) -> Tuple[bool, Optional[str]]:
        """Converter para Markdown premium"""
        try:
            from docx import Document
            
            doc = Document(input_path)
            markdown_content = []
            
            # Cabeçalho do documento
            self._add_document_header(markdown_content, input_path)
            
            # Processar conteúdo
            current_section = None
            
            for paragraph in doc.paragraphs:
                text = paragraph.text.strip()
                if not text:
                    continue
                
                # Identificar seções
                if self._is_section_header(text):
                    current_section = text
                    markdown_content.extend(self._format_section_header(text))
                
                # Figuras
                elif text.lower().startswith('figura'):
                    markdown_content.extend(self._format_figure(text))
                
                # Texto normal
                else:
                    formatted_text = self._format_text(paragraph)
                    if formatted_text:
                        markdown_content.append(formatted_text)
                        markdown_content.append("")
            
            # Processar tabelas
            if doc.tables:
                markdown_content.append("## 📊 Tabelas do Documento")
                markdown_content.append("")
                
                for table in doc.tables:
                    self.table_counter += 1
                    markdown_content.extend(self._format_table_premium(table))
            
            # Adicionar galeria de imagens
            if self.extracted_images:
                markdown_content.extend(self._create_image_gallery())
            
            # Adicionar índice de figuras
            if self.figure_references:
                markdown_content.extend(self._create_figure_index())
            
            # Rodapé
            self._add_document_footer(markdown_content)
            
            # Salvar arquivo
            markdown_text = "\n".join(markdown_content)
            markdown_text = re.sub(r'\n{4,}', '\n\n\n', markdown_text)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(markdown_text)
            
            return True, None
            
        except Exception as e:
            return False, f"Premium conversion failed: {str(e)}"
    
    def _add_document_header(self, content: List[str], input_path: Path):
        """Adicionar cabeçalho profissional"""
        content.extend([
            f"# 📄 {input_path.stem}",
            "",
            f"> **Documento**: {input_path.name}  ",
            f"> **Convertido em**: {time.strftime('%d/%m/%Y às %H:%M')}  ",
            f"> **Formato**: Markdown Premium com imagens extraídas  ",
            "",
            "---",
            ""
        ])
    
    def _add_document_footer(self, content: List[str]):
        """Adicionar rodapé profissional"""
        content.extend([
            "",
            "---",
            "",
            "## 📋 Informações do Documento",
            "",
            f"- **Total de imagens extraídas**: {len(self.extracted_images)}",
            f"- **Total de tabelas**: {self.table_counter}",
            f"- **Formato de saída**: Markdown Premium",
            f"- **Diretório de assets**: `{self.images_dir.name}/`",
            "",
            "### 🛠️ Ferramentas Utilizadas",
            "",
            "- **Conversor**: Premium Document Converter",
            "- **Tecnologia**: Python + python-docx",
            "- **Recursos**: Extração automática de imagens, formatação rica",
            "",
            "*Documento processado automaticamente*",
            ""
        ])
    
    def _is_section_header(self, text: str) -> bool:
        """Identificar cabeçalhos de seção"""
        # Padrões de cabeçalho
        patterns = [
            r'^[A-ZÁÊÇÕ\s]{5,}$',  # Texto em maiúsculas
            r'^\d+\.?\s+[A-ZÁÊÇÕ]',  # Numeração + maiúscula
            r'^[A-Z][a-záêçõ\s]+$'   # Primeira maiúscula
        ]
        
        return any(re.match(pattern, text) for pattern in patterns) and len(text.split()) <= 8
    
    def _format_section_header(self, text: str) -> List[str]:
        """Formatar cabeçalho de seção"""
        # Determinar nível
        if re.match(r'^\d+\.?\s+', text):
            level = 2
        elif text.isupper():
            level = 1
        else:
            level = 2
        
        return [
            f"{'#' * level} {text}",
            ""
        ]
    
    def _format_figure(self, text: str) -> List[str]:
        """Formatar referência de figura com imagem"""
        result = []
        
        # Extrair número da figura
        match = re.match(r'Figura\\s+(\\d+)', text, re.IGNORECASE)
        if match:
            fig_num = int(match.group(1))
            
            # Procurar imagem correspondente
            img_file = None
            for original, new in self.extracted_images.items():
                if f"fig_{fig_num:02d}" in new:
                    img_file = new
                    break
            
            if not img_file and len(self.extracted_images) >= fig_num:
                # Usar imagem na ordem se não encontrar por número
                img_file = list(self.extracted_images.values())[fig_num - 1]
            
            # Formatar figura
            result.extend([
                f"### 📊 {text}",
                ""
            ])
            
            if img_file:
                img_path = f"{self.images_dir.name}/{img_file}"
                result.extend([
                    f"![{text}]({img_path})",
                    "",
                    f"*{text}*",
                    ""
                ])
                
                # Registrar referência
                self.figure_references[fig_num] = {
                    'text': text,
                    'image': img_file
                }
            else:
                result.extend([
                    f"*⚠️ Imagem não encontrada para: {text}*",
                    ""
                ])
        else:
            result.extend([
                f"**📊 {text}**",
                ""
            ])
        
        return result
    
    def _format_text(self, paragraph) -> str:
        """Formatar texto com formatação rica"""
        if not paragraph.runs:
            return paragraph.text
        
        formatted_parts = []
        
        for run in paragraph.runs:
            text = run.text
            
            if run.bold and run.italic:
                text = f"***{text}***"
            elif run.bold:
                text = f"**{text}**"
            elif run.italic:
                text = f"*{text}*"
            
            formatted_parts.append(text)
        
        return ''.join(formatted_parts)
    
    def _format_table_premium(self, table) -> List[str]:
        """Formatar tabela com estilo premium"""
        if not table.rows:
            return []
        
        result = []
        result.extend([
            f"### 📋 Tabela {self.table_counter}",
            ""
        ])
        
        # Cabeçalho
        header_row = table.rows[0]
        headers = [cell.text.strip() or "Col" for cell in header_row.cells]
        
        result.append("| " + " | ".join(headers) + " |")
        result.append("| " + " | ".join(["---"] * len(headers)) + " |")
        
        # Dados
        for row in table.rows[1:]:
            cells = [cell.text.strip().replace('\n', '<br>') or " " for cell in row.cells]
            result.append("| " + " | ".join(cells) + " |")
        
        result.extend(["", ""])
        return result
    
    def _create_image_gallery(self) -> List[str]:
        """Criar galeria de imagens"""
        result = [
            "## 🖼️ Galeria de Imagens",
            "",
            f"Esta seção contém todas as {len(self.extracted_images)} imagens extraídas do documento original.",
            ""
        ]
        
        # Organizar imagens em grid
        for i, (original, new) in enumerate(self.extracted_images.items(), 1):
            img_path = f"{self.images_dir.name}/{new}"
            result.extend([
                f"### Imagem {i:02d}",
                f"**Arquivo original**: `{original}`  ",
                f"**Arquivo convertido**: `{new}`",
                "",
                f"![{original}]({img_path})",
                ""
            ])
        
        return result
    
    def _create_figure_index(self) -> List[str]:
        """Criar índice de figuras"""
        result = [
            "## 📑 Índice de Figuras",
            ""
        ]
        
        for fig_num in sorted(self.figure_references.keys()):
            fig_info = self.figure_references[fig_num]
            img_path = f"{self.images_dir.name}/{fig_info['image']}"
            
            result.extend([
                f"**Figura {fig_num}**: {fig_info['text']}  ",
                f"[![Figura {fig_num}]({img_path})]({img_path})",
                ""
            ])
        
        return result

def main():
    """Função principal"""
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
    output_file = output_dir / f"{input_file.stem}_premium.md"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("=" * 80)
    print("🏆 Premium Markdown Converter")
    print("=" * 80)
    print(f"📄 Arquivo: {input_file.name}")
    print(f"📁 Saída: {output_file}")
    print("🎨 Recursos: Galeria de imagens, formatação rica, índices")
    print("-" * 80)
    
    config = ConverterConfig(output_dir=output_dir)
    converter = PremiumMarkdownConverter(config=config)
    
    result = converter.convert_file(input_file, output_file)
    
    print("-" * 80)
    
    if result.is_success:
        print("🎉 Conversão premium concluída!")
        print(f"📄 Arquivo: {result.output_path}")
        print(f"📏 Tamanho: {result.file_size:,} bytes ({result.file_size/1024/1024:.2f} MB)")
        print(f"⏱️ Tempo: {result.processing_time:.2f}s")
        print(f"🖼️ Imagens: {len(converter.extracted_images)}")
        print(f"📊 Tabelas: {converter.table_counter}")
        print(f"📁 Assets: {converter.images_dir}")
        
        # Preview
        print("\n📖 Preview do documento:")
        print("-" * 50)
        with open(result.output_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()[:12]
            for i, line in enumerate(lines, 1):
                print(f"{i:2d}: {line.rstrip()}")
        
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
#!/usr/bin/env python3
"""
Módulo de Seleção de Arquivos para Document Converter
Oferece interface amigável para seleção de arquivos DOCX
"""

import sys
import os
from pathlib import Path
from typing import Optional, List
import argparse

def get_available_docx_files(search_dirs: List[str] = None) -> List[Path]:
    """
    Encontra todos os arquivos DOCX disponíveis nos diretórios especificados
    
    Args:
        search_dirs: Lista de diretórios para buscar. Se None, usa padrões.
        
    Returns:
        Lista de caminhos para arquivos DOCX encontrados
    """
    if search_dirs is None:
        search_dirs = ["docs/source-files", "docs", "."]
    
    docx_files = []
    seen_files = set()  # Para evitar duplicatas
    
    for search_dir in search_dirs:
        dir_path = Path(search_dir)
        if dir_path.exists():
            docx_files.extend(_find_docx_in_directory(dir_path, seen_files))
    
    # Filtrar arquivos de template/sistema
    filtered_files = _filter_system_files(docx_files)
    
    return sorted(filtered_files, key=lambda x: x.name)


def _find_docx_in_directory(dir_path: Path, seen_files: set) -> List[Path]:
    """Encontra arquivos DOCX em um diretório específico"""
    files = []
    for docx_file in dir_path.rglob("*.docx"):
        if docx_file.is_file() and not docx_file.name.startswith('~'):
            resolved_path = docx_file.resolve()
            if resolved_path not in seen_files:
                seen_files.add(resolved_path)
                files.append(docx_file)
    return files


def _filter_system_files(docx_files: List[Path]) -> List[Path]:
    """Remove arquivos de template e sistema"""
    filtered_files = []
    skip_patterns = ['template', 'venv', '__pycache__', '.git']
    
    for file_path in docx_files:
        path_str = str(file_path).lower()
        if not any(skip in path_str for skip in skip_patterns):
            filtered_files.append(file_path)
    
    return filtered_files

def select_file_gui() -> Optional[Path]:
    """
    Interface gráfica para seleção de arquivo usando tkinter
    
    Returns:
        Caminho do arquivo selecionado ou None se cancelado
    """
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox
        
        # Criar janela oculta
        root = tk.Tk()
        root.withdraw()
        
        # Configurar diálogo
        title = "Selecionar Arquivo DOCX - Document Converter"
        filetypes = [
            ("Documentos Word", "*.docx"),
            ("Todos os arquivos", "*.*")
        ]
        
        # Diretório inicial preferencial
        initial_dirs = ["docs/source-files", "docs", "."]
        initialdir = "."
        for dir_path in initial_dirs:
            if Path(dir_path).exists():
                initialdir = dir_path
                break
        
        # Mostrar diálogo
        filename = filedialog.askopenfilename(
            title=title,
            filetypes=filetypes,
            initialdir=initialdir
        )
        
        root.destroy()
        
        if filename:
            return Path(filename)
        return None
        
    except ImportError:
        print("❌ tkinter não disponível. Use seleção por linha de comando.")
        return None

def select_file_cli(available_files: List[Path] = None) -> Optional[Path]:
    """
    Interface de linha de comando para seleção de arquivo
    
    Args:
        available_files: Lista de arquivos disponíveis. Se None, busca automaticamente.
        
    Returns:
        Caminho do arquivo selecionado ou None se cancelado
    """
    if available_files is None:
        available_files = get_available_docx_files()
    
    if not available_files:
        print("❌ Nenhum arquivo DOCX encontrado!")
        print("💡 Coloque arquivos DOCX em:")
        print("   - docs/source-files/")
        print("   - docs/")
        print("   - diretório atual")
        return None
    
    print("\n" + "="*70)
    print("📄 SELEÇÃO DE ARQUIVO - Document Converter")
    print("="*70)
    
    print("\n📁 Arquivos DOCX disponíveis:")
    print("-" * 50)
    
    for i, file_path in enumerate(available_files, 1):
        # Mostrar caminho relativo mais limpo
        rel_path = file_path.relative_to(Path.cwd()) if file_path.is_absolute() else file_path
        file_size = file_path.stat().st_size if file_path.exists() else 0
        size_mb = file_size / (1024 * 1024)
        
        print(f"  {i:2d}. {rel_path}")
        print(f"      📏 {size_mb:.2f} MB")
        print()
    
    print("  0. ❌ Cancelar")
    print("-" * 50)
    
    while True:
        try:
            choice = input(f"\n🎯 Selecione um arquivo (1-{len(available_files)}) ou 0 para cancelar: ").strip()
            
            if choice == "0":
                print("❌ Operação cancelada pelo usuário.")
                return None
            
            file_index = int(choice) - 1
            
            if 0 <= file_index < len(available_files):
                selected_file = available_files[file_index]
                print(f"\n✅ Arquivo selecionado: {selected_file}")
                return selected_file
            else:
                print(f"❌ Número inválido. Digite um número entre 1 e {len(available_files)}, ou 0 para cancelar.")
                
        except ValueError:
            print("❌ Entrada inválida. Digite apenas números.")
        except KeyboardInterrupt:
            print("\n❌ Operação cancelada pelo usuário.")
            return None

def select_file_interactive(use_gui: bool = True, available_files: List[Path] = None) -> Optional[Path]:
    """
    Seleção interativa de arquivo com fallback automático
    
    Args:
        use_gui: Tentar usar interface gráfica primeiro
        available_files: Lista de arquivos disponíveis
        
    Returns:
        Caminho do arquivo selecionado ou None se cancelado
    """
    selected_file = None
    
    # Tentar GUI primeiro se solicitado
    if use_gui:
        selected_file = select_file_gui()
    
    # Fallback para CLI se GUI falhar ou não for solicitada
    if selected_file is None:
        selected_file = select_file_cli(available_files)
    
    return selected_file

def parse_file_argument() -> Optional[Path]:
    """
    Analisa argumentos de linha de comando para arquivo de entrada
    
    Returns:
        Caminho do arquivo especificado via CLI ou None
    """
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--file', '-f', type=str, help='Arquivo DOCX para conversão')
    parser.add_argument('--no-gui', action='store_true', help='Não usar interface gráfica')
    
    args, _ = parser.parse_known_args()
    
    if args.file:
        file_path = Path(args.file)
        if file_path.exists() and file_path.suffix.lower() == '.docx':
            return file_path
        else:
            print(f"❌ Arquivo não encontrado ou não é DOCX: {args.file}")
            return None
    
    return None

def get_input_file(prompt_message: str = "Document Converter") -> Optional[Path]:
    """
    Função principal para obter arquivo de entrada de forma inteligente
    
    Args:
        prompt_message: Mensagem personalizada para exibir
        
    Returns:
        Caminho do arquivo selecionado ou None se cancelado
    """
    print(f"\n🚀 {prompt_message}")
    print("="*70)
    
    # 1. Verificar se arquivo foi especificado via linha de comando
    file_from_args = parse_file_argument()
    if file_from_args:
        print(f"✅ Usando arquivo especificado: {file_from_args}")
        return file_from_args
    
    # 2. Buscar arquivos disponíveis
    available_files = get_available_docx_files()
    
    # 3. Se só há um arquivo, usar automaticamente (com confirmação)
    if len(available_files) == 1:
        single_file = available_files[0]
        print(f"\n📄 Arquivo encontrado: {single_file}")
        
        while True:
            confirm = input("🎯 Usar este arquivo? (s/N): ").strip().lower()
            if confirm in ['s', 'sim', 'y', 'yes']:
                print(f"✅ Usando arquivo: {single_file}")
                return single_file
            elif confirm in ['n', 'não', 'nao', 'no', '']:
                break
            else:
                print("❌ Responda com 's' para sim ou 'n' para não.")
    
    # 4. Múltiplos arquivos ou usuário escolheu não usar o único arquivo
    # Verificar se deve usar GUI
    use_gui = '--no-gui' not in sys.argv
    
    return select_file_interactive(use_gui=use_gui, available_files=available_files)

def main():
    """Função principal para teste do módulo"""
    print("🧪 Teste do Módulo de Seleção de Arquivos")
    
    selected_file = get_input_file("Teste de Seleção")
    
    if selected_file:
        print("\n✅ Arquivo selecionado com sucesso:")
        print(f"   📁 Caminho: {selected_file}")
        print(f"   📏 Tamanho: {selected_file.stat().st_size / (1024*1024):.2f} MB")
    else:
        print("\n❌ Nenhum arquivo foi selecionado.")

if __name__ == "__main__":
    main()
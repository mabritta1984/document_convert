@echo off
REM Script de Setup Simples para Document Converter
REM Execute: setup.bat

echo.
echo ================================================================
echo   DOCUMENT CONVERTER - Setup Automatizado
echo ================================================================
echo.

REM Verificar Python
echo Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo.
    echo Instale o Python primeiro:
    echo 1. Microsoft Store: Win+S e busque "Python 3.12"
    echo 2. Site oficial: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

python --version
echo [OK] Python encontrado!
echo.

REM Criar ambiente virtual
echo Criando ambiente virtual...
if exist venv (
    echo [INFO] Ambiente virtual ja existe
    choice /C SN /M "Deseja recriar? (S/N)"
    if errorlevel 2 goto skip_venv
    if errorlevel 1 (
        echo Removendo ambiente antigo...
        rmdir /s /q venv
    )
)

python -m venv venv
echo [OK] Ambiente virtual criado!
echo.

:skip_venv

REM Ativar ambiente e instalar dependências
echo Instalando dependencias...
echo.

call venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install docling python-docx

echo.
echo [OK] Dependencias instaladas!
echo.

REM Verificar instalação
echo Verificando instalacao...
echo.
python verify_project.py

echo.
echo ================================================================
echo   SETUP CONCLUIDO!
echo ================================================================
echo.
echo Proximos passos:
echo.
echo 1. Ativar ambiente virtual:
echo    venv\Scripts\activate.bat
echo.
echo 2. Executar exemplos:
echo    python examples\professional_usage.py
echo.
echo 3. Ver ajuda da CLI:
echo    python -m src.cli --help
echo.
echo 4. Ler documentacao:
echo    - QUICKSTART.md (inicio rapido)
echo    - README.md (documentacao completa)
echo.
echo ================================================================
echo.

pause

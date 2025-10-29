# Script de Setup Automatizado para Document Converter
# Execute: .\setup.ps1

Write-Host ""
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host "  DOCUMENT CONVERTER - Setup Automatizado" -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host ""

# Função para verificar se comando existe
function Test-Command {
    param($command)
    try {
        if (Get-Command $command -ErrorAction Stop) {
            return $true
        }
    }
    catch {
        return $false
    }
}

# Passo 1: Verificar Python
Write-Host "Passo 1: Verificando Python..." -ForegroundColor Yellow
Write-Host ""

if (Test-Command python) {
    $pythonVersion = python --version
    Write-Host "  [OK] Python encontrado: $pythonVersion" -ForegroundColor Green
} elseif (Test-Command py) {
    $pythonVersion = py --version
    Write-Host "  [OK] Python encontrado (py): $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "  [ERRO] Python nao encontrado!" -ForegroundColor Red
    Write-Host ""
    Write-Host "  Opcoes para instalar:" -ForegroundColor Yellow
    Write-Host "  1. Microsoft Store: Win+S -> busque 'Python 3.12'" -ForegroundColor White
    Write-Host "  2. Site oficial: https://www.python.org/downloads/" -ForegroundColor White
    Write-Host ""
    Write-Host "  Apos instalar, execute este script novamente!" -ForegroundColor Cyan
    Write-Host ""
    Read-Host "Pressione Enter para sair"
    exit 1
}

Write-Host ""

# Passo 2: Verificar pip
Write-Host "Passo 2: Verificando pip..." -ForegroundColor Yellow

try {
    $pipVersion = python -m pip --version
    Write-Host "  [OK] pip encontrado: $pipVersion" -ForegroundColor Green
}
catch {
    Write-Host "  [ERRO] pip nao encontrado!" -ForegroundColor Red
    Write-Host "  Tentando instalar pip..." -ForegroundColor Yellow
    python -m ensurepip --upgrade
}

Write-Host ""

# Passo 3: Criar ambiente virtual
Write-Host "Passo 3: Criando ambiente virtual..." -ForegroundColor Yellow

if (Test-Path "venv") {
    Write-Host "  [INFO] Ambiente virtual ja existe" -ForegroundColor Cyan
    $recreate = Read-Host "  Deseja recriar? (s/n)"
    if ($recreate -eq "s") {
        Write-Host "  Removendo ambiente antigo..." -ForegroundColor Yellow
        Remove-Item -Recurse -Force venv
        Write-Host "  Criando novo ambiente..." -ForegroundColor Yellow
        python -m venv venv
        Write-Host "  [OK] Ambiente virtual criado!" -ForegroundColor Green
    }
} else {
    python -m venv venv
    Write-Host "  [OK] Ambiente virtual criado!" -ForegroundColor Green
}

Write-Host ""

# Passo 4: Ativar ambiente virtual e instalar dependências
Write-Host "Passo 4: Instalando dependencias..." -ForegroundColor Yellow
Write-Host ""

# Verificar política de execução
$policy = Get-ExecutionPolicy -Scope CurrentUser
if ($policy -eq "Restricted" -or $policy -eq "AllSigned") {
    Write-Host "  [AVISO] Politica de execucao restritiva detectada" -ForegroundColor Yellow
    Write-Host "  Ajustando politica para CurrentUser..." -ForegroundColor Yellow
    try {
        Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
        Write-Host "  [OK] Politica ajustada!" -ForegroundColor Green
    }
    catch {
        Write-Host "  [AVISO] Nao foi possivel ajustar. Continue manualmente." -ForegroundColor Yellow
    }
    Write-Host ""
}

# Ativar e instalar
Write-Host "  Ativando ambiente virtual e instalando pacotes..." -ForegroundColor Cyan
Write-Host ""

$activateScript = @"
& .\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install docling python-docx
Write-Host ""
Write-Host "[OK] Dependencias instaladas!" -ForegroundColor Green
"@

# Salvar script temporário
$activateScript | Out-File -FilePath "temp_install.ps1" -Encoding UTF8

# Executar
try {
    & .\temp_install.ps1
}
catch {
    Write-Host "  [ERRO] Falha ao instalar dependencias" -ForegroundColor Red
    Write-Host "  Erro: $_" -ForegroundColor Red
}
finally {
    Remove-Item "temp_install.ps1" -ErrorAction SilentlyContinue
}

Write-Host ""

# Passo 5: Verificar instalação
Write-Host "Passo 5: Verificando instalacao..." -ForegroundColor Yellow
Write-Host ""

$verifyScript = @"
& .\venv\Scripts\Activate.ps1
python verify_project.py
"@

$verifyScript | Out-File -FilePath "temp_verify.ps1" -Encoding UTF8

try {
    & .\temp_verify.ps1
}
catch {
    Write-Host "  [AVISO] Nao foi possivel executar verificacao automatica" -ForegroundColor Yellow
    Write-Host "  Execute manualmente: python verify_project.py" -ForegroundColor Cyan
}
finally {
    Remove-Item "temp_verify.ps1" -ErrorAction SilentlyContinue
}

Write-Host ""

# Resumo Final
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host "  SETUP CONCLUIDO!" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Proximos passos:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Ativar ambiente virtual:" -ForegroundColor White
Write-Host "   .\venv\Scripts\Activate.ps1" -ForegroundColor Cyan
Write-Host ""
Write-Host "2. Executar exemplos:" -ForegroundColor White
Write-Host "   python examples\professional_usage.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. Ver ajuda da CLI:" -ForegroundColor White
Write-Host "   python -m src.cli --help" -ForegroundColor Cyan
Write-Host ""
Write-Host "4. Ler documentacao:" -ForegroundColor White
Write-Host "   - QUICKSTART.md (inicio rapido)" -ForegroundColor Cyan
Write-Host "   - README.md (documentacao completa)" -ForegroundColor Cyan
Write-Host "   - ARCHITECTURE.md (arquitetura)" -ForegroundColor Cyan
Write-Host ""
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host ""

Read-Host "Pressione Enter para sair"

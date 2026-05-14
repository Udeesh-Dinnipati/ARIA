# ARIA Installation Script for PowerShell
# Run: powershell -ExecutionPolicy Bypass -File setup.ps1

Write-Host "`n" -ForegroundColor White
Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                                                        ║" -ForegroundColor Cyan
Write-Host "║     ARIA - Augmented Response & Intelligent            ║" -ForegroundColor Cyan
Write-Host "║           Automation Setup Script                     ║" -ForegroundColor Cyan
Write-Host "║                                                        ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

# Function to print section headers
function Print-Section {
    param([string]$Title, [int]$Step, [int]$Total)
    Write-Host "[$Step/$Total] $Title" -ForegroundColor Green -BackgroundColor Black
}

# Function to check command existence
function Test-CommandExists {
    param([string]$Command)
    try {
        if (Get-Command $Command -ErrorAction Stop) {
            return $true
        }
    }
    catch {
        return $false
    }
}

# Check Python
Print-Section "Checking Python Installation" 1 5
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found $pythonVersion" -ForegroundColor Green
}
catch {
    Write-Host "✗ Python not found!" -ForegroundColor Red
    Write-Host "Please install Python from https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "Make sure to check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Create virtual environment
Print-Section "Creating Virtual Environment" 2 5
if (-not (Test-Path "aria_env")) {
    python -m venv aria_env
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Virtual environment created" -ForegroundColor Green
    } else {
        Write-Host "✗ Failed to create virtual environment" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "✓ Virtual environment already exists" -ForegroundColor Green
}

Write-Host ""

# Activate virtual environment
Print-Section "Activating Virtual Environment" 3 5
& "$PSScriptRoot\aria_env\Scripts\Activate.ps1"
Write-Host "✓ Virtual environment activated" -ForegroundColor Green

Write-Host ""

# Upgrade pip
Print-Section "Upgrading pip" 4 5
python -m pip install --upgrade pip | Out-Null
Write-Host "✓ pip upgraded" -ForegroundColor Green

Write-Host ""

# Install dependencies
Print-Section "Installing Dependencies" 5 5
Write-Host "Installing packages from requirements.txt..." -ForegroundColor White

pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ All dependencies installed successfully" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install dependencies" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Create directories
Write-Host "[Verification] Creating directories..." -ForegroundColor Green
if (-not (Test-Path "screenshots")) { New-Item -ItemType Directory -Name "screenshots" | Out-Null }
if (-not (Test-Path "logs")) { New-Item -ItemType Directory -Name "logs" | Out-Null }
if (-not (Test-Path "assets")) { New-Item -ItemType Directory -Name "assets" | Out-Null }
Write-Host "✓ Directories created/verified" -ForegroundColor Green

Write-Host ""

# Test imports
Write-Host "[Verification] Testing Python imports..." -ForegroundColor Green
$imports = @{
    'SpeechRecognition' = 'speech_recognition'
    'pyttsx3' = 'pyttsx3'
    'pyautogui' = 'pyautogui'
    'psutil' = 'psutil'
}

foreach ($name in $imports.Keys) {
    $module = $imports[$name]
    try {
        python -c "import $module" 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "  ✓ $name" -ForegroundColor Green
        } else {
            Write-Host "  ✗ $name failed" -ForegroundColor Red
        }
    }
    catch {
        Write-Host "  ✗ $name failed" -ForegroundColor Red
    }
}

Write-Host ""

# Success message
Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║           Installation Complete! 🎉                   ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════╝`n" -ForegroundColor Cyan

Write-Host "To run ARIA, use one of these commands:" -ForegroundColor White
Write-Host ""
Write-Host "  Voice Mode (with microphone):" -ForegroundColor Yellow
Write-Host "  python main.py" -ForegroundColor White
Write-Host ""
Write-Host "  Manual Input Mode (no microphone needed):" -ForegroundColor Yellow
Write-Host "  python main.py --manual" -ForegroundColor White
Write-Host ""
Write-Host "  Help:" -ForegroundColor Yellow
Write-Host "  python main.py --help" -ForegroundColor White
Write-Host ""

# Ask to run ARIA
$response = Read-Host "Would you like to run ARIA now? (y/n)"
if ($response -eq "y" -or $response -eq "Y") {
    Write-Host ""
    Write-Host "Starting ARIA in manual mode..." -ForegroundColor Green
    Write-Host ""
    python main.py --manual
} else {
    Write-Host ""
    Write-Host "Setup complete! Run ARIA anytime with: python main.py" -ForegroundColor Green
    Read-Host "Press Enter to exit"
}

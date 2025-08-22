# YieldScout AI - Development Script (Windows PowerShell)
# This script starts both the frontend and backend development servers

param(
    [switch]$SkipChecks
)

# Function to write colored output
function Write-Status {
    param([string]$Message)
    Write-Host "[INFO] $Message" -ForegroundColor Blue
}

function Write-Success {
    param([string]$Message)
    Write-Host "[SUCCESS] $Message" -ForegroundColor Green
}

function Write-Warning {
    param([string]$Message)
    Write-Host "[WARNING] $Message" -ForegroundColor Yellow
}

function Write-Error {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

# Check if we're in the project root
if (-not (Test-Path "package.json")) {
    Write-Error "Please run this script from the project root directory"
    exit 1
}

Write-Status "Starting YieldScout AI development environment..."

# Check if .env file exists
if (-not (Test-Path ".env")) {
    Write-Warning ".env file not found. Creating from template..."
    if (Test-Path "env.example") {
        Copy-Item "env.example" ".env"
        Write-Success "Created .env file from template"
        Write-Warning "Please update .env with your actual configuration values"
    } else {
        Write-Error "env.example not found. Please create a .env file manually"
        exit 1
    }
}

if (-not $SkipChecks) {
    # Check if Node.js is installed
    try {
        $nodeVersion = node --version
        Write-Success "Node.js version: $nodeVersion"
    } catch {
        Write-Error "Node.js is not installed. Please install Node.js 18+ first"
        exit 1
    }

    # Check if Python is installed
    try {
        $pythonVersion = python --version
        Write-Success "Python version: $pythonVersion"
    } catch {
        Write-Error "Python 3 is not installed. Please install Python 3.11+ first"
        exit 1
    }
}

# Install dependencies if node_modules doesn't exist
if (-not (Test-Path "node_modules")) {
    Write-Status "Installing Node.js dependencies..."
    npm install
    Write-Success "Node.js dependencies installed"
}

# Install Python dependencies if needed
if (-not (Test-Path "apps/api/venv")) {
    Write-Status "Setting up Python virtual environment..."
    Set-Location "apps/api"
    python -m venv venv
    & "venv/Scripts/Activate.ps1"
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    Set-Location "../.."
    Write-Success "Python virtual environment created and dependencies installed"
}

Write-Status "Starting development servers..."

# Function to cleanup background processes on exit
function Cleanup {
    Write-Status "Shutting down development servers..."
    if ($backendJob) { Stop-Job $backendJob; Remove-Job $backendJob }
    if ($frontendJob) { Stop-Job $frontendJob; Remove-Job $frontendJob }
    exit 0
}

# Set up signal handlers
Register-EngineEvent PowerShell.Exiting -Action { Cleanup }

# Start backend server
Write-Status "Starting FastAPI backend server..."
Set-Location "apps/api"
$backendJob = Start-Job -ScriptBlock {
    & "venv/Scripts/Activate.ps1"
    python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
}
Set-Location "../.."

# Wait a moment for backend to start
Start-Sleep -Seconds 3

# Start frontend server
Write-Status "Starting Next.js frontend server..."
$frontendJob = Start-Job -ScriptBlock {
    npm run dev:web
}

Write-Success "Development servers started!"
Write-Status "Frontend: http://localhost:3000"
Write-Status "Backend: http://localhost:8000"
Write-Status "API Docs: http://localhost:8000/docs"
Write-Status ""
Write-Status "Press Ctrl+C to stop all servers"

# Monitor jobs and display output
try {
    while ($true) {
        # Check if jobs are still running
        if ($backendJob.State -eq "Failed") {
            Write-Error "Backend server failed to start"
            Receive-Job $backendJob
            exit 1
        }
        
        if ($frontendJob.State -eq "Failed") {
            Write-Error "Frontend server failed to start"
            Receive-Job $frontendJob
            exit 1
        }
        
        Start-Sleep -Seconds 1
    }
} catch {
    Cleanup
}

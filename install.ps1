Set-Location $PSScriptRoot
if (!(Test-Path ".venv")) { Write-Host "[1/6] Criando venv..."; py -3 -m venv .venv }
& .\.venv\Scripts\Activate.ps1
Write-Host "[3/6] Instalando dependencias..."
python -m pip install --upgrade pip
pip install -r requirements.txt
if (!(Test-Path "env\backend\.env")) {
  New-Item -ItemType Directory -Force -Path "env\backend" | Out-Null
  Copy-Item "env\backend\.env.example" "env\backend\.env" -Force
  Write-Host "ATENCAO: Ajuste DATABASE_URL/SECRET_KEY no env\backend\.env"
}
Write-Host "[5/6] Migracoes Alembic..."; alembic upgrade head
Write-Host "[6/6] Seed admin..."; python seed_admin.py
Write-Host "`nPara iniciar: .\.venv\Scripts\Activate.ps1 ; uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload`n"

@echo off
setlocal enabledelayedexpansion
cd /d %~dp0
IF NOT EXIST ".venv" ( echo [1/6] Criando virtualenv... & py -3 -m venv .venv )
echo [2/6] Ativando virtualenv...
call .venv\Scripts\activate
echo [3/6] Atualizando pip e instalando dependencias...
python -m pip install --upgrade pip
pip install -r requirements.txt
IF NOT EXIST "env\backend\.env" (
  echo [4/6] Criando env\backend\.env...
  mkdir env\backend 2> NUL
  copy env\backend\.env.example env\backend\.env > NUL
  echo ATENCAO: Ajuste DATABASE_URL/SECRET_KEY no arquivo env\backend\.env.
)
echo [5/6] Migracoes Alembic...
alembic upgrade head
echo [6/6] Seed admin...
python seed_admin.py
echo.
echo Pronto! Para iniciar local:
echo   .venv\Scripts\activate
echo   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
pause

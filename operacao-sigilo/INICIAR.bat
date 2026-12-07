@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   OPERACAO SIGILO - Gerador de videos
echo ============================================
set "PY="
python --version >nul 2>nul && set "PY=python"
if not defined PY if exist "%LocalAppData%\Programs\Python\Python312\python.exe" set "PY=%LocalAppData%\Programs\Python\Python312\python.exe"
if not defined PY (
  echo Instalando o Python (so na primeira vez)...
  winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements
  if exist "%LocalAppData%\Programs\Python\Python312\python.exe" set "PY=%LocalAppData%\Programs\Python\Python312\python.exe"
)
if not defined PY (
  echo.
  echo Nao consegui instalar o Python sozinho. Baixe em https://www.python.org/downloads/ marcando "Add Python to PATH" e abra este arquivo de novo.
  pause & exit /b 1
)
if not exist ".instalado" (
  echo Instalando as bibliotecas (so na primeira vez, pode demorar uns minutos)...
  "%PY%" -m pip install --upgrade pip
  "%PY%" -m pip install -r requirements.txt && echo ok > .instalado
)
echo.
echo Abrindo o gerador no navegador. NAO feche esta janela enquanto estiver usando.
"%PY%" app.py
pause

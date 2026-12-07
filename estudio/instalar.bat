@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo === Instalando o Estudio de Videos ===
echo.
py -3 --version >nul 2>nul
if errorlevel 1 (
  echo Instalando o Python...
  winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
)
where ffmpeg >nul 2>nul
if errorlevel 1 (
  echo Instalando o FFmpeg...
  winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements
)
py -3 --version >nul 2>nul
if errorlevel 1 (
  echo.
  echo O Python foi instalado. Feche esta janela e rode o instalar.bat de novo.
  pause
  exit /b
)
echo Instalando a voz gratis da Microsoft...
py -3 -m pip install --upgrade edge-tts
where ffmpeg >nul 2>nul
if errorlevel 1 (
  echo.
  echo O FFmpeg foi instalado. Feche esta janela e rode o instalar.bat de novo.
  pause
  exit /b
)
echo.
echo Tudo pronto. Estilos disponiveis:
py -3 scripts\estudio.py estilos
echo.
pause

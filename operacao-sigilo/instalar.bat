@echo off
REM Instalador (Windows): Python + ffmpeg + bibliotecas. Rode uma vez (duplo clique).
where python >nul 2>nul || winget install -e --id Python.Python.3.12 --accept-source-agreements --accept-package-agreements
where ffmpeg >nul 2>nul || winget install -e --id Gyan.FFmpeg --accept-source-agreements --accept-package-agreements
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo.
echo Pronto. FECHE esta janela e abra de novo antes de usar o gerar.bat
pause

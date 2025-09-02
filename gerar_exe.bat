@echo off
REM ===== CONFIGURAÇÃO =====
REM Caminho padrão do Python (ajuste se sua versão for diferente!)
set PYTHON_PATH=%LocalAppData%\Programs\Python\Python313\python.exe

REM ===== INÍCIO =====
if not exist "%PYTHON_PATH%" (
    echo [ERRO] Python nao encontrado em: %PYTHON_PATH%
    echo Ajuste o caminho do Python dentro deste .bat antes de rodar.
    pause
    exit /b
)

echo.
echo === Instalando PyInstaller ===
"%PYTHON_PATH%" -m pip install --upgrade pip
"%PYTHON_PATH%" -m pip install pyinstaller

echo.
echo === Gerando EXE ===
"%PYTHON_PATH%" -m PyInstaller --onefile --noconsole classificadorXML.py

echo.
echo === Concluido! ===
echo O executavel estara na pasta "dist\" com o nome classificadorXML.exe
pause


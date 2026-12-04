@echo off
chcp 65001 >nul
title Sprint 3 - Abrir Jupyter
cd /d "%~dp0"
echo.
echo  Procurando o Anaconda...
set "AC="
for %%P in ("%USERPROFILE%\anaconda3" "%LOCALAPPDATA%\anaconda3" "C:\ProgramData\anaconda3" "%USERPROFILE%\Anaconda3" "C:\anaconda3") do (
  if not defined AC if exist "%%~P\Scripts\activate.bat" set "AC=%%~P"
)
if not defined AC (
  echo.
  echo  [ERRO] Nao encontrei o Anaconda nas pastas padrao.
  echo  Abra o Menu Iniciar, digite "Anaconda Prompt", abra e digite:
  echo      cd /d "%~dp0"
  echo      jupyter lab
  echo.
  pause
  exit /b
)
echo  Anaconda encontrado em: %AC%
call "%AC%\Scripts\activate.bat" "%AC%"
echo.
echo  Verificando as bibliotecas...
python -c "import pandas, sklearn, scipy, openpyxl, matplotlib; print('  OK - pandas', pandas.__version__, '| scikit-learn', sklearn.__version__)"
if errorlevel 1 (
  echo  Instalando bibliotecas que faltam...
  python -m pip install pandas scikit-learn scipy openpyxl matplotlib
)
echo.
echo  Abrindo o JupyterLab no navegador. NAO FECHE esta janela enquanto estiver usando o Jupyter.
echo  Se o navegador nao abrir, copie o endereco que comeca com http://localhost:8888 que aparecer abaixo.
echo.
jupyter lab
pause

@echo off
setlocal ENABLEDELAYEDEXPANSION

REM Servidor estatico simples para rodar o projeto localmente
REM Requisitos: Python 3 instalado e no PATH

set PORT=8000
cd /d %~dp0

echo Iniciando servidor em http://localhost:%PORT%/
echo (Deixe esta janela aberta para manter o servidor rodando)

REM inicia o servidor em uma nova janela do cmd
start "Nexus Local Server" cmd /c python -m http.server %PORT%

REM aguarda um instante e abre o navegador
timeout /t 1 >nul 2>nul
start "" http://localhost:%PORT%/login.html

echo Se a pagina nao abrir, acesse manualmente: http://localhost:%PORT%/
echo Pressione Ctrl+C para interromper. Esta janela pode ser fechada apos uso.
pause >nul


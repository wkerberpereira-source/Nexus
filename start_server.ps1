# Servidor estatico simples para rodar o projeto localmente
# Requisitos: Python 3 instalado e no PATH

param(
  [int]$Port = 8000
)

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
Write-Host "Iniciando servidor em http://localhost:$Port/" -ForegroundColor Cyan
Write-Host "(Deixe esta janela aberta para manter o servidor rodando)" -ForegroundColor DarkGray

# inicia o servidor em um novo processo separado
Start-Process -WindowStyle Normal -FilePath "python" -ArgumentList @('-m','http.server',"$Port") -WorkingDirectory $here

Start-Sleep -Seconds 1
Start-Process "http://localhost:$Port/login.html"

Write-Host "Se a pagina nao abrir, acesse manualmente: http://localhost:$Port/" -ForegroundColor DarkGray
Write-Host "Para encerrar, feche a janela do servidor Python." -ForegroundColor DarkGray


# Run the Flask app using the virtual environment's python
# Usage: .\run.ps1

$venvPython = Join-Path -Path $PSScriptRoot -ChildPath ".venv\Scripts\python.exe"
if (-Not (Test-Path $venvPython)) {
    Write-Error "No se encontró el intérprete en $venvPython. Asegúrate de que el entorno virtual .venv existe."
    exit 1
}

Write-Host "Iniciando server con: $venvPython app.py"
Start-Process -NoNewWindow -FilePath $venvPython -ArgumentList 'app.py' -WorkingDirectory $PSScriptRoot
Write-Host "Servidor iniciado (si no hubo errores). Usa .\stop.ps1 para detenerlo."
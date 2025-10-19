# Stop any python processes started from this project (simple approach)
# Usage: .\stop.ps1

# Intentamos identificar procesos python que estén ejecutando app.py desde este directorio
$procs = Get-Process -Name python -ErrorAction SilentlyContinue | Where-Object {
    try {
        $_.Path -and (Split-Path $_.Path -Parent) -eq (Join-Path $PSScriptRoot '.venv\Scripts')
    } catch {
        $false
    }
}

if (!$procs) {
    # fallback: terminar cualquier python para evitar procesos colgados (advertencia)
    Write-Warning "No se detectaron procesos python específicos del .venv. Se detendrán procesos python globales (si existen)."
    $procs = Get-Process -Name python -ErrorAction SilentlyContinue
}

if ($procs) {
    $procs | Select-Object Id,ProcessName,Path | Format-Table -AutoSize
    $procs | Stop-Process -Force
    Write-Host "Procesos python detenidos."
} else {
    Write-Host "No se encontraron procesos python en ejecución."
}
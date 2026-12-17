# Carga las variables del .env de la raíz del proyecto en este proceso y ejecuta el comando dado.
# Uso: powershell -NoProfile -ExecutionPolicy Bypass -File tools\run-with-env.ps1 <comando> [args...]
# No imprime ningún valor.
$root = Split-Path -Parent $PSScriptRoot
$envFile = Join-Path $root '.env'
if (Test-Path $envFile) {
    foreach ($line in Get-Content $envFile -Encoding UTF8) {
        if ($line -match '^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$') {
            $val = $matches[2].Trim()
            if ($val.Length -ge 2 -and (($val.StartsWith('"') -and $val.EndsWith('"')) -or ($val.StartsWith("'") -and $val.EndsWith("'")))) {
                $val = $val.Substring(1, $val.Length - 2)
            }
            if ($val) { [Environment]::SetEnvironmentVariable($matches[1], $val, 'Process') }
        }
    }
}
# PATH: herramientas del sistema + tools\bin del proyecto (pnpm, ovs)
$env:Path = (Join-Path $root 'tools\bin') + ';' + [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') + ';' + $env:Path
if ($args.Count -eq 0) { exit 0 }
$cmd = $args[0]
$rest = @()
if ($args.Count -gt 1) { $rest = $args[1..($args.Count - 1)] }
& $cmd @rest
exit $LASTEXITCODE

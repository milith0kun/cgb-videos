# Instala VideosCGB en una PC con Windows nueva. Ejecutar desde la carpeta del proyecto:
#   powershell -NoProfile -ExecutionPolicy Bypass -File instalar.ps1
# Es seguro repetirlo: solo instala lo que falta. No escribe ni muestra claves.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

function Paso($t) { Write-Host "`n== $t" -ForegroundColor Cyan }
function Refrescar-Path {
  $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
}
function Asegurar($cmd, $wingetId) {
  if (Get-Command $cmd -ErrorAction SilentlyContinue) { Write-Host "OK $cmd"; return }
  Write-Host "Instalando $wingetId con winget..."
  winget install --id $wingetId -e --accept-source-agreements --accept-package-agreements --silent
  Refrescar-Path
  if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "No se encontró '$cmd' tras instalar $wingetId. Cierra y abre la terminal y repite." }
}
function Ejecutar($exe, [string[]]$argumentos) {
  & $exe @argumentos
  if ($LASTEXITCODE -ne 0) { throw "Falló: $exe $($argumentos -join ' ')" }
}
# Clona un repositorio externo en una versión fija (la probada con este proyecto).
function Repo($url, $destino, $commit) {
  if (-not (Test-Path "$destino\.git")) { Ejecutar git @('clone', $url, $destino) }
  Ejecutar git @('-C', $destino, 'fetch', '--quiet', 'origin')
  Ejecutar git @('-C', $destino, 'checkout', '--quiet', $commit)
}

Paso 'Programas del sistema'
Asegurar git 'Git.Git'
Asegurar node 'OpenJS.NodeJS.LTS'
Asegurar python 'Python.Python.3.11'
Asegurar ffmpeg 'Gyan.FFmpeg'

Paso 'Dependencias de Node (HyperFrames, Playwright)'
Ejecutar npm @('ci')

Paso 'Entorno de Python (.venv)'
if (-not (Test-Path '.venv\Scripts\python.exe')) { Ejecutar python @('-m', 'venv', '.venv') }
Ejecutar '.venv\Scripts\python.exe' @('-m', 'pip', 'install', '--quiet', '--upgrade', 'pip')
Ejecutar '.venv\Scripts\python.exe' @('-m', 'pip', 'install', '--quiet', '-r', 'requirements.txt')

Paso 'video-use (corte de grabaciones)'
Repo 'https://github.com/browser-use/video-use' 'repos\video-use' '43cfc566833548093455c9d4a46bd69913b7e552'
if (-not (Test-Path 'repos\video-use\.venv\Scripts\python.exe')) { Ejecutar python @('-m', 'venv', 'repos\video-use\.venv') }
Ejecutar 'repos\video-use\.venv\Scripts\python.exe' @('-m', 'pip', 'install', '--quiet', '-e', 'repos\video-use')

Paso 'Google Flow (servidor MCP y Playwright del navegador)'
$flow = 'repos\flow-candidatos\gflow-mitanshp5'
Repo 'https://github.com/Mitanshp5/Google-Flow_MCP' $flow '1b3b85cd476b3cefbc75b11ecfa9f7c9082ff57a'
Ejecutar npm @('ci', '--prefix', $flow)
if (-not (Test-Path "$flow\dist\index.js")) { Ejecutar npm @('run', 'build', '--prefix', $flow) }

Paso 'Estudio de collage (Remotion)'
Ejecutar npm @('run', 'collage:instalar')

Paso 'Claves'
if (-not (Test-Path '.env')) {
  Copy-Item '.env.example' '.env'
  Write-Host 'Se creó .env desde .env.example: complétalo con tus claves (Deepgram, ElevenLabs).' -ForegroundColor Yellow
} else { Write-Host 'OK .env (no se modifica)' }
if (-not (Test-Path '.env.meta')) { Write-Host 'Meta: ejecuta "npm run meta:conectar" para traer la conexión de CGB Leads (solo lectura).' -ForegroundColor Yellow }

Paso 'Comprobaciones'
Ejecutar npx @('hyperframes', 'doctor')
Ejecutar npm @('test')

Write-Host "`nVideosCGB listo." -ForegroundColor Green
Write-Host 'Para Google Flow: abre el Chrome de depuración con "npm run start-browser --prefix repos\flow-candidatos\gflow-mitanshp5" e inicia sesión en flow.google.com.'

param([int]$BatchSize = 100)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$python = Join-Path $root 'venv\Scripts\python.exe'
if (!(Test-Path $python)) { $python = 'python' }
& $python (Join-Path $root 'data_generator\generator.py') --batch-size $BatchSize
& $python (Join-Path $root 'etl\incremental_etl.py')

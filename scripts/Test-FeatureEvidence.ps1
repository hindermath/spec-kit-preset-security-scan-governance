#requires -Version 7.0
<#
.SYNOPSIS
Prüft Feature-Nachweise / Checks feature evidence.
.DESCRIPTION
Startet den gemeinsamen Prüfkern. Hilfe über --help.
Runs the shared validator. Use --help for options.
.EXAMPLE
./Test-FeatureEvidence.ps1 --help
#>
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$python = if ($IsWindows) { 'python' } else { 'python3' }
& $python -I (Join-Path $PSScriptRoot 'gate.py') @args
exit $LASTEXITCODE

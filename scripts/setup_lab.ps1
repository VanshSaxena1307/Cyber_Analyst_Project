param([string]$InternalNetwork = 'HCL-Cyber-Lab')
$ErrorActionPreference = 'Stop'
$vbox = if ($env:VBOX_MSI_INSTALL_PATH) { Join-Path $env:VBOX_MSI_INSTALL_PATH 'VBoxManage.exe' } else { 'VBoxManage.exe' }
if (-not (Get-Command $vbox -ErrorAction SilentlyContinue) -and -not (Test-Path $vbox)) { throw 'VBoxManage not found.' }
Write-Host 'Current registered VMs (read-only):'
& $vbox list vms
if ($LASTEXITCODE -ne 0) { throw 'VirtualBox API access denied. Run interactively as the logged-in VM owner; no changes made.' }
Write-Host "Create or select the Internal Network '$InternalNetwork' in VirtualBox Network settings, then attach the existing Server and Client adapters to it."
Write-Warning 'No VM modifications were made. Review docs/Installation_Guide.md before changing network adapters. Do not alter disks.'

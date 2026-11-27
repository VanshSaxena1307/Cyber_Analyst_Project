$ErrorActionPreference = 'Continue'
Write-Host '=== Host and tool inspection ==='
Get-ComputerInfo | Select-Object WindowsProductName, WindowsVersion, OsArchitecture
python --version
$PSVersionTable.PSVersion
$vbox = Get-Command VBoxManage.exe -ErrorAction SilentlyContinue
if (-not $vbox -and $env:VBOX_MSI_INSTALL_PATH) { $candidate = Join-Path $env:VBOX_MSI_INSTALL_PATH 'VBoxManage.exe'; if (Test-Path $candidate) { $vbox = Get-Item $candidate } }
if ($vbox) { & $vbox.Source --version; & $vbox.Source list vms; if ($LASTEXITCODE -ne 0) { Write-Warning 'VirtualBox API enumeration failed; try an interactive user session.' } }
else { Write-Warning 'VBoxManage.exe was not found.' }
try { Get-WinEvent -ListLog Security -ErrorAction Stop | Select-Object LogName,RecordCount,IsEnabled } catch { Write-Warning 'Security log inspection was denied. Run this check in elevated PowerShell.' }
try { Get-WindowsFeature AD-Domain-Services -ErrorAction Stop | Select-Object Name,Installed } catch { Write-Host 'Get-WindowsFeature unavailable on this host; run inside Windows Server.' }

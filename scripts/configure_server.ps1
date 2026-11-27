# Run only inside the intended Windows Server VM from elevated PowerShell.
param([switch]$InstallADDS, [string]$DomainName = 'hcllab.test')
$ErrorActionPreference = 'Stop'
Write-Host 'Host:' $env:COMPUTERNAME
Get-NetIPConfiguration | Format-Table InterfaceAlias,IPv4Address,IPv4DefaultGateway
Get-WindowsFeature AD-Domain-Services | Format-Table Name,InstallState
Write-Host 'This script does not promote the server or set passwords. First assign a documented static address on the isolated lab network.'
if ($InstallADDS) {
  Write-Warning 'AD DS role installation is an irreversible configuration change requiring a planned reboot and administrator choice.'
  throw 'Follow docs/Installation_Guide.md manually to install/promote AD DS. This script deliberately will not promote a server unattended.'
}

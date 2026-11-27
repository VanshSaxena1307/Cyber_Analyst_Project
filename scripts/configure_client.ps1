# Run inside Windows Client VM from elevated PowerShell after DNS can resolve the lab DC.
param([string]$DomainName = 'hcllab.test', [switch]$JoinDomain)
$ErrorActionPreference = 'Stop'
Get-NetIPConfiguration | Format-Table InterfaceAlias,IPv4Address,DNSServer
Write-Host "Expected domain: $DomainName"
if ($JoinDomain) { throw 'Domain join prompts for authorized credentials and may require a restart. Use the documented interactive Add-Computer procedure in docs/Installation_Guide.md.' }
Write-Host 'Read-only validation complete. No network or domain changes made.'

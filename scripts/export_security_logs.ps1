param([datetime]$Since = (Get-Date).AddDays(-1), [string]$OutputPath = '.\data\raw\security-auth-events.csv')
$ErrorActionPreference = 'Stop'
$ids = 4624,4625,4740,4771,4776
try { $records = Get-WinEvent -FilterHashtable @{LogName='Security'; Id=$ids; StartTime=$Since} -ErrorAction Stop }
catch { throw "Cannot read Security log. Run elevated on the system whose log you are collecting. $($_.Exception.Message)" }
$rows = foreach ($event in $records) { [pscustomobject]@{ timestamp=$event.TimeCreated.ToUniversalTime().ToString('o'); event_id=$event.Id; computer=$event.MachineName; record_id=$event.RecordId; message=$event.Message; xml=$event.ToXml() } }
$parent = Split-Path -Parent $OutputPath; if ($parent) { New-Item -ItemType Directory -Force -Path $parent | Out-Null }
$rows | Export-Csv -NoTypeInformation -Encoding UTF8 -Path $OutputPath
Write-Host "Exported $($rows.Count) events to $OutputPath. Protect and handle this file as security telemetry."

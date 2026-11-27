param([Parameter(Mandatory)][string]$Target, [Parameter(Mandatory)][string]$UserName, [ValidateRange(1,3)][int]$FailureAttempts = 3)
$ErrorActionPreference = 'Stop'
Write-Host "This performs up to $FailureAttempts bounded interactive failures for $UserName on $Target, then one prompt for a successful authorized login."
Write-Warning 'Use a disposable test account, notify the lab owner, and ensure the lockout threshold is higher than FailureAttempts. Never use real user credentials.'
for ($i=1; $i -le $FailureAttempts; $i++) {
  $credential = Get-Credential -UserName $UserName -Message "Attempt $i of ${FailureAttempts}: enter an intentionally incorrect lab password"
  try { Invoke-Command -ComputerName $Target -Credential $credential -ScriptBlock { whoami } -ErrorAction Stop } catch { Write-Host "Attempt $i rejected as expected: $($_.Exception.GetType().Name)" }
}
Write-Host 'Use the Windows sign-in screen in the client VM for successful and lockout validation. No password values are stored by this script.'

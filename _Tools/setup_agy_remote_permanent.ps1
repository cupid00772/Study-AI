# Run this script ONCE in an Administrator PowerShell window.
param(
  [string]$InstanceName = "Study-PC",
  [int]$BootDelaySeconds = 30,
  [int]$WatchdogIntervalMinutes = 15
)

$ErrorActionPreference = "Stop"

# 1. Require Administrator privileges
$principalCheck = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
if (-not $principalCheck.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
  Write-Host "[ERROR] Please run this script in an Administrator PowerShell window." -ForegroundColor Red
  exit 1
}

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$watchdogScript = Join-Path $scriptDir "agy_remote_watchdog.ps1"
if (-not (Test-Path $watchdogScript)) {
  Write-Host "[ERROR] Missing watchdog script: $watchdogScript" -ForegroundColor Red
  exit 1
}

Write-Host "=== [1/4] Disable agy CLI background auto-update (prevents silent daemon token/binary mismatch) ===" -ForegroundColor Cyan
[Environment]::SetEnvironmentVariable("AGY_CLI_DISABLE_AUTO_UPDATE", "true", "User")
[Environment]::SetEnvironmentVariable("AGY_CLI_DISABLE_AUTO_UPDATE", "true", "Machine")
$env:AGY_CLI_DISABLE_AUTO_UPDATE = "true"
Write-Host "Set AGY_CLI_DISABLE_AUTO_UPDATE=true (User & Machine). Manual 'agy update' still works anytime."

Write-Host "`n=== [2/4] Clean stale updater locks (if any) ===" -ForegroundColor Cyan
Remove-Item "$env:USERPROFILE\.gemini\antigravity-cli\updater\update.lock" -ErrorAction SilentlyContinue
Remove-Item "$env:LOCALAPPDATA\agy\bin\.new" -ErrorAction SilentlyContinue

Write-Host "`n=== [3/4] Restore and start AntigravityCliDaemon now ===" -ForegroundColor Cyan
& $watchdogScript -Force -InstanceName $InstanceName -BootDelaySeconds $BootDelaySeconds

Write-Host "`n=== [4/4] Register self-healing watchdog task (\AntigravityCliWatchdog) ===" -ForegroundColor Cyan
$watchdogTaskName = "AntigravityCliWatchdog"
$currentUser = "$env:USERDOMAIN\$env:USERNAME"

$watchdogVbs = Join-Path $scriptDir "agy_remote_watchdog_silent.vbs"
if (Test-Path $watchdogVbs) {
  $action = New-ScheduledTaskAction `
    -Execute "wscript.exe" `
    -Argument "//B //Nologo `"$watchdogVbs`" `"$InstanceName`" $BootDelaySeconds"
} else {
  $action = New-ScheduledTaskAction `
    -Execute "powershell.exe" `
    -Argument "-NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$watchdogScript`" -InstanceName `"$InstanceName`" -BootDelaySeconds $BootDelaySeconds"
}

$logonTrigger = New-ScheduledTaskTrigger -AtLogOn -User $currentUser
$logonTrigger.Delay = "PT20S"
$periodicTrigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes($WatchdogIntervalMinutes) -RepetitionInterval (New-TimeSpan -Minutes $WatchdogIntervalMinutes)

$principal = New-ScheduledTaskPrincipal -UserId $currentUser -LogonType Interactive -RunLevel Highest
$settings = New-ScheduledTaskSettingsSet `
  -AllowStartIfOnBatteries `
  -DontStopIfGoingOnBatteries `
  -StartWhenAvailable `
  -MultipleInstances IgnoreNew `
  -ExecutionTimeLimit (New-TimeSpan -Minutes 5)

Register-ScheduledTask `
  -TaskName $watchdogTaskName `
  -Action $action `
  -Trigger @($logonTrigger, $periodicTrigger) `
  -Principal $principal `
  -Settings $settings `
  -Description "Monitors AntigravityCliDaemon and auto-heals lost headless auth using official agy remote-control start." `
  -Force | Out-Null

$ErrorActionPreference = "Continue"
Write-Host "`n=== Verification ===" -ForegroundColor Green
& "$env:LOCALAPPDATA\agy\bin\agy.exe" remote-control status
Write-Host "`n--- \AntigravityCliDaemon Triggers ---"
(Get-ScheduledTask -TaskName "AntigravityCliDaemon").Triggers | Select-Object CimClass, Enabled, Delay | Format-Table -AutoSize
Write-Host "--- \AntigravityCliWatchdog ---"
$wt = Get-ScheduledTask -TaskName $watchdogTaskName
$wt | Select-Object TaskName, State | Format-Table -AutoSize
$wt.Triggers | Select-Object CimClass, Enabled, Delay, UserId, @{N='Interval';E={$_.Repetition.Interval}} | Format-Table -AutoSize
Write-Host "Done! Watchdog log path: $env:USERPROFILE\.gemini\antigravity-cli\watchdog.log" -ForegroundColor Green

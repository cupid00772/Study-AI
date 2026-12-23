param(
  [switch]$Force,
  [switch]$DryRun,
  [string]$InstanceName = "Study-PC",
  [int]$BootDelaySeconds = 30
)

$ErrorActionPreference = "Continue"

$agyExe = Join-Path $env:LOCALAPPDATA "agy\bin\agy.exe"
if (-not (Test-Path $agyExe)) {
  $cmd = Get-Command agy -ErrorAction SilentlyContinue
  if ($cmd) { $agyExe = $cmd.Source }
}

$cliDir = Join-Path $env:USERPROFILE ".gemini\antigravity-cli"
$logDir = Join-Path $cliDir "log"
$watchdogLog = Join-Path $cliDir "watchdog.log"
$cooldownFile = Join-Path $cliDir "watchdog-last-heal.txt"
$daemonTaskName = "AntigravityCliDaemon"

function Write-WatchdogLog {
  param([string]$Message)
  try {
    if (-not (Test-Path $cliDir)) { New-Item -ItemType Directory -Path $cliDir -Force | Out-Null }
    $ts = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss")
    Add-Content -Path $watchdogLog -Value "[$ts] $Message" -Encoding UTF8
    # Keep log compact (last 200 lines)
    $all = Get-Content -Path $watchdogLog -ErrorAction SilentlyContinue
    if ($all -and $all.Count -gt 240) {
      $all | Select-Object -Last 200 | Set-Content -Path $watchdogLog -Encoding UTF8
    }
  } catch {}
}

function Test-NetworkReady {
  try {
    $addrs = [System.Net.Dns]::GetHostAddresses("oauth2.googleapis.com")
    return ($addrs -and $addrs.Count -gt 0)
  } catch {
    return $false
  }
}

function Read-LogHeadLines {
  param(
    [string]$Path,
    [int]$MaxLines = 15
  )
  $result = New-Object System.Collections.Generic.List[string]
  $fs = $null
  $sr = $null
  try {
    $fs = [System.IO.File]::Open(
      $Path,
      [System.IO.FileMode]::Open,
      [System.IO.FileAccess]::Read,
      [System.IO.FileShare]::ReadWrite
    )
    $sr = New-Object System.IO.StreamReader($fs, [System.Text.Encoding]::UTF8, $true)
    while ($result.Count -lt $MaxLines -and -not $sr.EndOfStream) {
      $result.Add($sr.ReadLine())
    }
  } catch {}
  finally {
    if ($sr) { $sr.Dispose() }
    elseif ($fs) { $fs.Dispose() }
  }
  return @($result)
}

function Read-LogTailLines {
  param(
    [string]$Path,
    [int]$MaxLines = 25,
    [int]$MaxBytes = 16384
  )
  $fs = $null
  $sr = $null
  try {
    $fs = [System.IO.File]::Open(
      $Path,
      [System.IO.FileMode]::Open,
      [System.IO.FileAccess]::Read,
      [System.IO.FileShare]::ReadWrite
    )
    $startPos = [Math]::Max([int64]0, $fs.Length - [int64]$MaxBytes)
    if ($startPos -gt 0) {
      [void]$fs.Seek($startPos, [System.IO.SeekOrigin]::Begin)
    }
    $sr = New-Object System.IO.StreamReader($fs, [System.Text.Encoding]::UTF8, $true)
    $raw = $sr.ReadToEnd()
    $lines = @($raw -split "`r?`n" | Where-Object { $_.Trim() -ne "" })
    if ($startPos -gt 0 -and $lines.Count -gt 1) {
      # Drop potentially truncated first partial line after seeking
      $lines = @($lines | Select-Object -Skip 1)
    }
    if ($lines.Count -gt $MaxLines) {
      return @($lines | Select-Object -Last $MaxLines)
    }
    return $lines
  } catch {
    return @()
  }
  finally {
    if ($sr) { $sr.Dispose() }
    elseif ($fs) { $fs.Dispose() }
  }
}

function Find-DaemonLogForPid {
  param([int]$DaemonPid)
  if (-not (Test-Path $logDir)) { return $null }
  # Do NOT filter by $_.Length -gt 0 or sort by LastWriteTime:
  # On Windows NTFS, an open log file written continuously by the daemon often reports
  # Length=0 and a frozen LastWriteTime in directory metadata until opened or closed.
  # Filename format cli-YYYYMMDD_HHMMSS.log sorts monotonically by creation time.
  $candidates = Get-ChildItem -Path $logDir -Filter "cli-*.log" -File -ErrorAction SilentlyContinue |
    Sort-Object Name -Descending |
    Select-Object -First 40

  $pidPattern = "Starting language server process with pid $DaemonPid\b"
  foreach ($f in $candidates) {
    $head = Read-LogHeadLines -Path $f.FullName -MaxLines 15
    if ($head -and ($head -match $pidPattern)) {
      return $f.FullName
    }
  }
  return $null
}

if (-not (Test-Path $agyExe)) {
  Write-WatchdogLog "ERROR: agy.exe not found at $agyExe"
  exit 1
}

$needsHeal = $false
$reason = ""

if ($Force) {
  $needsHeal = $true
  $reason = "Forced restart/heal requested"
} else {
  $task = Get-ScheduledTask -TaskName $daemonTaskName -ErrorAction SilentlyContinue
  $session0Procs = @(Get-Process -Name "agy" -ErrorAction SilentlyContinue | Where-Object { $_.SessionId -eq 0 })

  if (-not $task) {
    $needsHeal = $true
    $reason = "Scheduled task \$daemonTaskName not found"
  } elseif ($task.State -ne "Running") {
    $info = Get-ScheduledTaskInfo -TaskName $daemonTaskName -ErrorAction SilentlyContinue
    $lastRes = if ($info) { $info.LastTaskResult } else { "unknown" }
    $needsHeal = $true
    $reason = "Scheduled task state is $($task.State) (LastTaskResult=$lastRes)"
  } elseif ($session0Procs.Count -eq 0) {
    $needsHeal = $true
    $reason = "No Session 0 agy daemon process running"
  } elseif ($session0Procs.Count -gt 1) {
    $needsHeal = $true
    $reason = "Multiple Session 0 agy daemon processes detected ($($session0Procs.Count))"
  } else {
    $daemonPid = $session0Procs[0].Id
    $daemonLog = Find-DaemonLogForPid -DaemonPid $daemonPid
    if ($daemonLog) {
      $tail = @(Read-LogTailLines -Path $daemonLog -MaxLines 25)
      $lastAuthOkIdx = -1
      for ($i = 0; $i -lt $tail.Count; $i++) {
        if ($tail[$i] -match "Headless auth: authenticated|Auth succeeded, refreshing features") {
          $lastAuthOkIdx = $i
        }
      }
      $recentLines = if ($lastAuthOkIdx -ge 0) {
        if ($lastAuthOkIdx + 1 -lt $tail.Count) { @($tail[($lastAuthOkIdx + 1)..($tail.Count - 1)]) } else { @() }
      } else {
        $tail
      }
      $authErrCount = @($recentLines | Where-Object { $_ -match "You are not logged into Antigravity\." }).Count
      if ($authErrCount -ge 2) {
        $needsHeal = $true
        $reason = "Daemon PID $daemonPid lost auth in $(Split-Path -Leaf $daemonLog) ($authErrCount/$($recentLines.Count) recent lines)"
      }
    } else {
      Write-WatchdogLog "WARN: Running Session 0 daemon PID $daemonPid found, but matching cli-*.log was not located in $logDir"
    }
  }
}

if ($DryRun) {
  Write-Output "DryRun: needsHeal=$needsHeal | reason=$reason"
  exit 0
}

if (-not $needsHeal) {
  exit 0
}

# Cooldown check (skip if healed within last 180s unless -Force)
if (-not $Force -and (Test-Path $cooldownFile)) {
  try {
    $lastRaw = (Get-Content -Path $cooldownFile -Raw -ErrorAction SilentlyContinue).Trim()
    $lastTime = [datetime]::Parse($lastRaw)
    if (((Get-Date) - $lastTime).TotalSeconds -lt 180) {
      exit 0
    }
  } catch {}
}

if (-not (Test-NetworkReady)) {
  Write-WatchdogLog "SKIP heal ($reason): network/DNS not ready yet"
  exit 0
}

Write-WatchdogLog "HEAL triggered: $reason"
try { (Get-Date).ToString("o") | Set-Content -Path $cooldownFile -Encoding UTF8 } catch {}

# Clean any stray HKCU Run entry that could cause duplicate daemon conflicts
Remove-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Run" -Name "AntigravityCliDaemon" -ErrorAction SilentlyContinue

# Stop daemon cleanly via official CLI
$stopOut = & $agyExe remote-control stop 2>&1 | Out-String
Start-Sleep -Seconds 2

# Ensure no orphaned Session 0 agy daemon process remains (NEVER touch Session 1 IDE hub)
$remainingS0 = @(Get-Process -Name "agy" -ErrorAction SilentlyContinue | Where-Object { $_.SessionId -eq 0 })
foreach ($p in $remainingS0) {
  try {
    Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
    Write-WatchdogLog "Stopped lingering Session 0 daemon PID $($p.Id)"
  } catch {}
}

# Re-register and start daemon (syncs fresh token from Windows Credential Manager)
$startOut = & $agyExe remote-control start --name $InstanceName 2>&1 | Out-String
Start-Sleep -Seconds 3

# Re-apply boot delay to \AntigravityCliDaemon so cold boots wait for NIC/DNS
try {
  $bootTrigger = New-ScheduledTaskTrigger -AtStartup
  $bootTrigger.Delay = "PT${BootDelaySeconds}S"
  Set-ScheduledTask -TaskName $daemonTaskName -Trigger $bootTrigger | Out-Null
} catch {
  Write-WatchdogLog "WARN: failed to set PT${BootDelaySeconds}S boot delay: $($_.Exception.Message)"
}

$statusOut = (& $agyExe remote-control status 2>&1 | Out-String).Trim() -replace "\r?\n", " | "
Write-WatchdogLog "HEAL completed. StartOut=$($startOut.Trim() -replace '\r?\n', ' | ') || Status=$statusOut"
exit 0


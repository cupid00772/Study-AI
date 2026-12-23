Option Explicit
Dim fso, scriptDir, ps1, instanceName, bootDelay, cmd, shell
Set fso = CreateObject("Scripting.FileSystemObject")
scriptDir = fso.GetParentFolderName(WScript.ScriptFullName)
ps1 = scriptDir & "\agy_remote_watchdog.ps1"
instanceName = "Study-PC"
bootDelay = "30"
If WScript.Arguments.Count >= 1 Then instanceName = WScript.Arguments(0)
If WScript.Arguments.Count >= 2 Then bootDelay = WScript.Arguments(1)
cmd = "powershell.exe -NoProfile -NonInteractive -WindowStyle Hidden -ExecutionPolicy Bypass -File """ & ps1 & """ -InstanceName """ & instanceName & """ -BootDelaySeconds " & bootDelay
Set shell = CreateObject("WScript.Shell")
shell.Run cmd, 0, True


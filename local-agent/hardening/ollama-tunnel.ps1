# Reverse SSH tunnel: this PC's Ollama (127.0.0.1:11434) -> the agent PC's 127.0.0.1:<RemotePort> (loopback only there).
# Lets an agent on another PC use this PC's GPU model without opening any port on the LAN or VPN.
# Run it from a scheduled task at logon. It restarts ssh when the connection drops and keeps one copy running.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File ollama-tunnel.ps1 -Target user@agent-pc
#
# On the agent PC, sshd must NOT set "GatewayPorts yes" (the default "no" keeps the forwarded port on loopback).
param(
    [Parameter(Mandatory = $true)][string]$Target,   # user@host of the agent PC (key-based login already set up)
    [int]$RemotePort = 11500,
    [int]$LocalPort = 11434
)
$ErrorActionPreference = "Continue"
$ssh = "$env:SystemRoot\System32\OpenSSH\ssh.exe"
$dir = Join-Path $env:LOCALAPPDATA "local-agent"
$log = Join-Path $dir "tunnel.log"
New-Item -ItemType Directory -Force -Path $dir | Out-Null

# One instance only.
$mutex = New-Object System.Threading.Mutex($false, "Local\LocalAgentOllamaTunnel")
if (-not $mutex.WaitOne(0)) { exit 0 }

function Write-Log($m) {
    "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m" | Add-Content -Path $log -Encoding utf8
    if ((Get-Item $log).Length -gt 1MB) { Move-Item $log "$log.old" -Force }
}

$sshArgs = @('-N', '-o', 'BatchMode=yes', '-o', 'ExitOnForwardFailure=yes',
             '-o', 'ServerAliveInterval=30', '-o', 'ServerAliveCountMax=3',
             '-R', "127.0.0.1:${RemotePort}:127.0.0.1:${LocalPort}", $Target)
while ($true) {
    Write-Log "starting tunnel"
    $p = Start-Process -FilePath $ssh -ArgumentList $sshArgs -PassThru -WindowStyle Hidden -Wait
    Write-Log "ssh exited with code $($p.ExitCode); retry in 20 s"
    Start-Sleep -Seconds 20
}

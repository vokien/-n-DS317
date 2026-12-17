param([string]$ThreadId = $env:CODEX_THREAD_ID)
$ErrorActionPreference = 'Stop'
$env:PYTHONIOENCODING = 'utf8'
if (!$ThreadId) { throw 'Missing Codex thread ID' }
Write-Output "WATCH_START pid=$PID"
Start-Sleep -Seconds 5
Write-Output "WATCH_COMPLETE pid=$PID"
$output = Join-Path $PSScriptRoot 'results/wake_test.md'
$prompt = 'This is a watcher smoke test. Reply exactly WATCHER_WAKE_OK without using tools.'
$flags = @('exec','--sandbox','read-only','--skip-git-repo-check','--output-last-message',$output)
$ErrorActionPreference = "Continue"
$reply = & codex @flags resume $ThreadId $prompt 2>&1
$code = $LASTEXITCODE
$ErrorActionPreference = "Stop"
if ($code -ne 0) {
    if (($reply | Out-String) -notmatch 'already has an active writer') {
        throw ($reply | Out-String)
    }
    Write-Output 'THREAD_BUSY: starting separate Codex turn'
    & codex @flags $prompt
    if ($LASTEXITCODE -ne 0) { throw "Codex exited $LASTEXITCODE" }
}
if ((Get-Content -LiteralPath $output -Raw).Trim() -cne 'WATCHER_WAKE_OK') {
    throw 'Missing or unexpected response from agent'
}
Write-Output 'WATCHER_WAKE_OK verified'


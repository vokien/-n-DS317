$ErrorActionPreference = 'Stop'
$env:PYTHONIOENCODING = 'utf8'
$tokenPath = Join-Path $env:USERPROFILE '.kaggle/profiles/kien1344/access_token'
$env:KAGGLE_CPU_KERNEL_TOKEN = [IO.File]::ReadAllText($tokenPath).Trim()
$deadline = (Get-Date).AddHours(8)
$seeds = @(42,100,999)
while ((Get-Date) -lt $deadline) {
    $ready = 0
    foreach ($seed in $seeds) {
        $dest = Join-Path (Join-Path $PSScriptRoot 'diagnostics') "$seed"
        $file = Join-Path $dest 'gate_diagnostics.csv'
        if (!(Test-Path -LiteralPath $file)) {
            $owner = 'kienvo134'
            if ($seed -eq 999) {
                $owner = 'kien1344'
                $env:KAGGLE_API_TOKEN = $env:KAGGLE_CPU_KERNEL_TOKEN
            }
            else {
                Remove-Item Env:KAGGLE_API_TOKEN -ErrorAction SilentlyContinue
            }
            kaggle kernels output "$owner/ds317-c3-s-soft-gate-$seed" -p $dest --file-pattern '^gate_diagnostics\.csv$'
        }
        if (Test-Path -LiteralPath $file) {
            $evalRows = @(Import-Csv -LiteralPath $file | Where-Object {
                $_.split -eq 'Eval' -and [int]$_.seed -eq $seed
            })
            $keys = @($evalRows | Group-Object fold,horizon)
            if ($evalRows.Count -eq 12 -and $keys.Count -eq 12) { $ready++ }
        }
    }
    Remove-Item Env:KAGGLE_API_TOKEN -ErrorAction SilentlyContinue
    Write-Output ("[{0:HH:mm:ss}] PID={1} diagnostics={2}/3 next=120s" -f (Get-Date),$PID,$ready)
    if ($ready -eq 3) {
        $watcher = Join-Path $env:USERPROFILE '.agents/skills/kaggle-kernel-orchestration/scripts/generic_kaggle_watcher.py'
        $python = Join-Path $env:LOCALAPPDATA 'Python/pythoncore-3.14-64/python.exe'
        & $python -u $watcher --mode queue --workspace ds317 --queue-file (Join-Path $PSScriptRoot 'queue_ordinal.json') --pending-interval 60 --interval 120 --max-wait 28800
        exit $LASTEXITCODE
    }
    Start-Sleep -Seconds 120
}
throw 'Soft-gate diagnostic deadline reached'

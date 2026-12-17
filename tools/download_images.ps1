# Copies every image from the old WordPress site into this repo. Needs nothing installed:
# PowerShell is built into Windows.
#
#   powershell -ExecutionPolicy Bypass -File tools\download_images.ps1
#
# For each image listed in tools\images.txt it saves
#   images\<path>   a large copy (2000 px wide at most; the old site resizes it for us)
#   thumbs\<path>   a small copy (720 px wide) used in the gallery grids
# Files that already exist are skipped, so it is safe to run again after an interruption.
# Failures are written to tools\failed.txt.

$ErrorActionPreference = 'Continue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
$ProgressPreference = 'SilentlyContinue'   # makes Invoke-WebRequest much faster

$root  = Split-Path -Parent $PSScriptRoot
$base  = 'https://rkdesigngarage.com/wp-content/uploads/'
$paths = Get-Content (Join-Path $PSScriptRoot 'images.txt') | Where-Object { $_.Trim() -ne '' }

function Get-One($path, $query, $dest) {
    if ((Test-Path $dest) -and ((Get-Item $dest).Length -gt 0)) { return $true }
    $dir = Split-Path -Parent $dest
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
    $tmp = "$dest.part"
    foreach ($q in @($query, '')) {          # resized copy first, then the original
        $url = $base + $path + $q
        for ($try = 1; $try -le 3; $try++) {
            try {
                Invoke-WebRequest -Uri $url -OutFile $tmp -UseBasicParsing -TimeoutSec 90 `
                    -Headers @{ 'User-Agent' = 'Mozilla/5.0 (RKDESIGNGARAGE site migration)' }
                if ((Test-Path $tmp) -and ((Get-Item $tmp).Length -gt 0)) {
                    Move-Item -Force $tmp $dest
                    return $true
                }
            } catch {
                $code = 0
                if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
                if ($code -eq 404 -or $code -eq 403) { break }   # try the next variant
                Start-Sleep -Seconds $try
            }
        }
    }
    if (Test-Path $tmp) { Remove-Item -Force $tmp }
    return $false
}

$failed = @()
$i = 0
foreach ($p in $paths) {
    $i++
    $p = $p.Trim()
    $winPath = $p -replace '/', '\'
    $okFull  = Get-One $p '?w=2000' (Join-Path $root "images\$winPath")
    $okThumb = Get-One $p '?w=720'  (Join-Path $root "thumbs\$winPath")
    if ($okFull -and $okThumb) {
        Write-Host ("[{0,3}/{1}] ok    {2}" -f $i, $paths.Count, $p)
    } else {
        Write-Host ("[{0,3}/{1}] FAIL  {2}" -f $i, $paths.Count, $p) -ForegroundColor Red
        $failed += $p
    }
}

$failFile = Join-Path $PSScriptRoot 'failed.txt'
if ($failed.Count -gt 0) {
    $failed | Set-Content $failFile
    Write-Host "`n$($failed.Count) image(s) failed. They are listed in tools\failed.txt. Run this script again to retry." -ForegroundColor Yellow
} else {
    if (Test-Path $failFile) { Remove-Item $failFile }
    Write-Host "`nDone. All $($paths.Count) images copied. Open index.html to see the site."
}

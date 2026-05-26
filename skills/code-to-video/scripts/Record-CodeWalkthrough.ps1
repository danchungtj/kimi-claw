# Record-CodeWalkthrough.ps1
# Records syntax-highlighted code with auto-scrolling

function Record-CodeWalkthrough {
    param(
        [Parameter(Mandatory = $true)]
        [string]$File,
        
        [int]$Duration = 10,
        [string]$OutputFile = "temp/code-recording.webm"
    )
    
    Write-Host "📝 Recording code walkthrough..." -ForegroundColor Yellow
    Write-Host "  File: $File"
    Write-Host "  Duration: $Duration seconds"
    
    # Start local server if not running
    $serverRunning = Get-Process | Where-Object { $_.ProcessName -like "*python*" }
    
    if (!$serverRunning) {
        $serverProcess = Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; python -m http.server 8080" -WindowStyle Hidden -PassThru
        Start-Sleep -Seconds 2
    }
    
    # Run Playwright recording
    node .agent/skills/code-to-video/scripts/record-code.js $File $Duration $OutputFile
    
    # Find the generated video
    $recordedFile = Get-ChildItem "temp/*.webm" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    
    if ($recordedFile) {
        Write-Host "  ✓ Code walkthrough recorded" -ForegroundColor Green
        return $recordedFile.FullName
    }
    else {
        Write-Error "Recording failed"
        return $null
    }
}

Export-ModuleMember -Function Record-CodeWalkthrough

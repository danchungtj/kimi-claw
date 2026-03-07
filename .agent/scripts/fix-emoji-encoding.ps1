# Final emoji fix - use proper UTF-8 BOM encoding
$contentPages = Get-ChildItem -Path "." -Filter "*.html" | Where-Object { 
    $_.Name -match '^\d+-\d+-.+\.html$' 
}

Write-Host "Fixing emoji encoding on $($contentPages.Count) pages..." -ForegroundColor Green

foreach ($file in $contentPages) {
    # Read with UTF-8 encoding
    $content = [System.IO.File]::ReadAllText($file.FullName, [System.Text.Encoding]::UTF8)
    
    # Replace all variations of the garbled emoji
    $content = $content -replace 'ðŸ"š', '📚'
    $content = $content -replace 'ð\x9F\x93\x9A', '📚'
    $content = $content -replace '\xF0\x9F\x93\x9A', '📚'
    
    # Write back with UTF-8 BOM to ensure proper encoding
    $utf8BOM = New-Object System.Text.UTF8Encoding $true
    [System.IO.File]::WriteAllText($file.FullName, $content, $utf8BOM)
}

Write-Host "Emoji encoding fixed!" -ForegroundColor Green

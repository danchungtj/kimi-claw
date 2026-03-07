# Remove emoji from footer in all content pages
$contentPages = Get-ChildItem -Path "." -Filter "*.html" | Where-Object { 
    $_.Name -match '^\d+-\d+-.+\.html$' 
}

Write-Host "Removing emoji from $($contentPages.Count) content pages..." -ForegroundColor Green

foreach ($file in $contentPages) {
    $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8
    
    # Remove the emoji and just leave "Source Material"
    $content = $content -replace '<p><strong>ðŸ"š Source Material</strong></p>', '<p><strong>Source Material</strong></p>'
    $content = $content -replace '<p><strong>📚 Source Material</strong></p>', '<p><strong>Source Material</strong></p>'
    
    Set-Content -Path $file.FullName -Value $content -Encoding UTF8 -NoNewline
    Write-Host "  Fixed: $($file.Name)" -ForegroundColor Cyan
}

Write-Host "`nDone! Emoji removed from all pages." -ForegroundColor Green

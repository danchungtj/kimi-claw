# PowerShell script to update all IB Biology content pages
# 1. Update back button styling (dark blue background, less opacity)
# 2. Fix back button links to point to subtopic landing pages
# 3. Add standardized footer with TEHS logo and attribution

$contentPages = Get-ChildItem -Path "." -Filter "*.html" | Where-Object { 
    $_.Name -match '^\d+-\d+-.+\.html$' 
}

Write-Host "Found $($contentPages.Count) content pages to update" -ForegroundColor Green

# Define the new footer HTML
$newFooter = @'
            <div class="attribution">
                <p><strong>📚 Source Material</strong></p>
                <p>Content adapted from IB Biology syllabus materials</p>
                <p>Edited and checked by TEHS IB Biology Department, Kimi K2.5 and Claude Opus 4.5</p>
                <p>Images from <a href="https://ib.bioninja.com.au/topic-notes/" target="_blank">BioNinja</a></p>
                <p>Additional resources: <a href="https://www.biologyforlife.com/syllabus.html" target="_blank">Biology For Life</a></p>
                <div style="margin-top: 1rem;">
                    <img src="logos/TEHS LOGO TRANSPARENT.png" alt="TEHS Logo" style="height: 60px; opacity: 0.8;">
                </div>
            </div>
'@

foreach ($file in $contentPages) {
    Write-Host "Processing: $($file.Name)" -ForegroundColor Cyan
    
    $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8
    
    # Determine which topic this file belongs to
    if ($file.Name -match '^(\d+)-') {
        $topicNum = $matches[1]
        
        # Map topic numbers to their landing pages
        $landingPageMap = @{
            '1'  = 'topic-1-biomolecules.html'
            '2'  = 'topic-2-cells.html'
            '3'  = 'topic-3-metabolism.html'
            '4'  = 'topic-4-genetics.html'
            '5'  = 'topic-5-heredity.html'
            '6'  = 'topic-6-equilibrium.html'
            '7'  = 'topic-7-body-systems.html'
            '8'  = 'topic-8-plant-systems.html'
            '9'  = 'topic-9-biodiversity.html'
            '10' = 'topic-10-nutrition.html'
            '11' = 'topic-11-ecology.html'
            '12' = 'topic-12-human-impacts.html'
        }
        
        $landingPage = $landingPageMap[$topicNum]
        
        if ($landingPage) {
            # Update back button link from index.html to topic landing page
            $content = $content -replace 'href="index\.html" class="back-button"', "href=`"$landingPage`" class=`"back-button`""
            
            # Also update "Back to Topics" text to be more specific
            $content = $content -replace '← Back to Topics', '← Back to Topic Overview'
        }
    }
    
    # Update back button styling in the <style> section
    # Find the .back-button style and update it
    $oldBackButtonStyle = @'
\.back-button\s*\{[^}]*\}
'@
    
    $newBackButtonStyle = @'
.back-button {
            position: fixed;
            top: 2rem;
            right: 2rem;
            background: rgba(30, 58, 95, 0.9);
            color: white;
            padding: 0.8rem 1.5rem;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 600;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.2);
            transition: all 0.3s ease;
            z-index: 1000;
        }
        .back-button:hover {
            background: rgba(30, 58, 95, 1);
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0, 0, 0, 0.3);
        }
'@
    
    $content = $content -replace $oldBackButtonStyle, $newBackButtonStyle
    
    # Replace existing attribution/footer section or add new one
    if ($content -match '<div class="attribution">.*?</div>\s*</main>') {
        # Replace existing attribution
        $content = $content -replace '<div class="attribution">.*?</div>(\s*</main>)', "$newFooter`$1"
    }
    elseif ($content -match '</main>') {
        # Add new attribution before </main>
        $content = $content -replace '(\s*</main>)', "`n$newFooter`n`$1"
    }
    
    # Save the updated content
    Set-Content -Path $file.FullName -Value $content -Encoding UTF8 -NoNewline
    Write-Host "  Updated successfully" -ForegroundColor Green
}

Write-Host ""
Write-Host "All content pages updated!" -ForegroundColor Green
Write-Host "Changes made:" -ForegroundColor Yellow
Write-Host "  1. Back button now has dark blue background" -ForegroundColor White
Write-Host "  2. Back button links to topic landing page" -ForegroundColor White
Write-Host "  3. Standardized footer added with TEHS logo" -ForegroundColor White

# Code-to-Video Tutorial Generator
# Main PowerShell script for generating tutorial videos from code files

function Generate-CodeVideo {
    param(
        [Parameter(Mandatory=$true)]
        [string]$File,
        
        [string]$Language = "en",
        [int]$Duration = 60,
        [string]$OutputDir = "videos",
        [string]$Title = $null,
        [string]$Voice = $null,
        [bool]$IncludeCode = $false,
        [bool]$TextOverlays = $true,
        [string]$CustomScript = $null
    )
    
    # Validate file exists
    if (!(Test-Path $File)) {
        Write-Error "File not found: $File"
        return
    }
    
    # Create output and temp directories
    if (!(Test-Path $OutputDir)) {
        New-Item -ItemType Directory -Path $OutputDir -Force | Out-Null
    }
    
    if (!(Test-Path "temp")) {
        New-Item -ItemType Directory -Path "temp" -Force | Out-Null
    }
    
    # Get file info
    $fileInfo = Get-Item $File
    $baseName = $fileInfo.BaseName
    $outputFile = "$OutputDir/$baseName-tutorial-$Language.mp4"
    
    # Auto-generate title if not provided
    if (!$Title) {
        $Title = $baseName -replace '-', ' ' -replace '_', ' '
        $Title = (Get-Culture).TextInfo.ToTitleCase($Title.ToLower())
    }
    
    # Select voice based on language
    if (!$Voice) {
        $Voice = if ($Language -eq "cn") { "fnlp/MOSS-TTSD-v0.5:anna" } else { "fnlp/MOSS-TTSD-v0.5:alex" }
    }
    
    Write-Host "🎬 Generating tutorial video..." -ForegroundColor Cyan
    Write-Host "📄 File: $File"
    Write-Host "🌐 Language: $Language"
    Write-Host "⏱️ Target Duration: $Duration seconds"
    Write-Host ""
    
    # Step 1: Generate narration script (if not provided)
    if (!$CustomScript) {
        Write-Host "📝 Step 1/6: Generating narration script..." -ForegroundColor Yellow
        $CustomScript = Generate-NarrationScript -File $File -Language $Language
    }
    
    # Step 2: Generate narration audio
    Write-Host "🎙️ Step 2/6: Generating voiceover..." -ForegroundColor Yellow
    Generate-Narration -Script $CustomScript -Voice $Voice -OutputFile "temp/narration.mp3"
    
    # Step 3: Create title screen
    Write-Host "🎨 Step 3/6: Creating title screen..." -ForegroundColor Yellow
    Create-TitleScreen -Title $Title -OutputFile "temp/title.mp4"
    
    # Step 4: Record browser demo
    Write-Host "📹 Step 4/6: Recording browser demo..." -ForegroundColor Yellow
    Record-BrowserDemo -File $File -Duration $Duration -TextOverlays $TextOverlays -OutputFile "temp/demo.webm"
    
    # Step 5: Create closing screen
    Write-Host "🎬 Step 5/6: Creating closing screen..." -ForegroundColor Yellow
    Create-ClosingScreen -OutputFile "temp/closing.mp4"
    
    # Step 6: Combine everything
    Write-Host "🔧 Step 6/6: Combining scenes..." -ForegroundColor Yellow
    Combine-VideoScenes -OutputFile $outputFile
    
    # Cleanup temp files
    Write-Host ""
    Write-Host "🧹 Cleaning up temporary files..." -ForegroundColor Gray
    Remove-Item "temp/*" -Force -ErrorAction SilentlyContinue
    
    # Report success
    $fileSize = (Get-Item $outputFile).Length / 1MB
    Write-Host ""
    Write-Host "✅ Video created successfully!" -ForegroundColor Green
    Write-Host "📹 Output: $outputFile"
    Write-Host "💾 Size: $([math]::Round($fileSize, 2)) MB"
    Write-Host "🎙️ Narration: $Language ($Voice)"
    Write-Host ""
}

function Generate-NarrationScript {
    param(
        [string]$File,
        [string]$Language
    )
    
    # Read code file
    $code = Get-Content $File -Raw
    
    # Extract title from HTML
    $titleMatch = $code | Select-String -Pattern '<title>(.*?)</title>'
    $projectName = if ($titleMatch) { $titleMatch.Matches[0].Groups[1].Value } else { "this project" }
    
    # Generate simple script based on file type
    if ($Language -eq "cn") {
        return @"
这是$projectName。
点击页面与动画互动。
观察视觉效果和动画。
这个演示展示了代码的功能。
"@
    } else {
        return @"
This is $projectName.
Click on the page to interact with the animation.
Watch the visual effects and animations.
This demo showcases the code functionality.
"@
    }
}

function Generate-Narration {
    param(
        [string]$Script,
        [string]$Voice,
        [string]$OutputFile
    )
    
    $apiKey = $env:SILICON_FLOW_API_KEY
    
    $body = @{
        model = "fnlp/MOSS-TTSD-v0.5"
        input = $Script
        voice = $Voice
        stream = $false
    } | ConvertTo-Json
    
    Invoke-RestMethod -Uri "https://api.siliconflow.cn/v1/audio/speech" `
        -Method POST `
        -Headers @{
            "Authorization" = "Bearer $apiKey"
            "Content-Type" = "application/json"
        } `
        -Body $body `
        -OutFile $OutputFile
    
    Write-Host "  ✓ Narration generated" -ForegroundColor Green
}

function Create-TitleScreen {
    param(
        [string]$Title,
        [string]$OutputFile
    )
    
    ffmpeg -f lavfi -i "color=c=#1e3d1a:s=1920x1080:d=3" `
        -vf "drawtext=fontfile=C\\:/Windows/Fonts/arial.ttf:text='$Title':fontsize=80:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2" `
        -y $OutputFile 2>&1 | Out-Null
    
    Write-Host "  ✓ Title screen created" -ForegroundColor Green
}

function Record-BrowserDemo {
    param(
        [string]$File,
        [int]$Duration,
        [bool]$TextOverlays,
        [string]$OutputFile
    )
    
    # Start local server
    $serverProcess = Start-Process powershell -ArgumentList "-NoExit", "-Command", "python -m http.server 8080" -WindowStyle Hidden -PassThru
    Start-Sleep -Seconds 2
    
    # Get absolute path
    $absolutePath = (Get-Item $File).FullName
    $fileName = Split-Path $absolutePath -Leaf
    
    # Create Playwright recording script
    $recordScript = @"
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: false });
  const context = await browser.newContext({
    viewport: { width: 1920, height: 1080 },
    recordVideo: {
      dir: './temp/',
      size: { width: 1920, height: 1080 }
    }
  });
  
  const page = await context.newPage();
  await page.goto('http://localhost:8080/$fileName');
  await page.waitForTimeout(1000);
  
  // Simulate interactions for $Duration seconds
  const interactions = Math.floor($Duration / 3);
  for (let i = 0; i < interactions; i++) {
    const x = 400 + Math.random() * 1000;
    const y = 400 + Math.random() * 400;
    await page.mouse.click(x, y);
    await page.waitForTimeout(3000);
  }
  
  await context.close();
  await browser.close();
  console.log('Recording complete');
})();
"@
    
    $recordScript | Out-File -FilePath "temp/record.js" -Encoding UTF8
    
    # Run Playwright recording
    node temp/record.js 2>&1 | Out-Null
    
    # Stop server
    Stop-Process -Id $serverProcess.Id -Force -ErrorAction SilentlyContinue
    
    # Find the generated video file
    $recordedFile = Get-ChildItem "temp/*.webm" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    
    if ($recordedFile) {
        Move-Item $recordedFile.FullName $OutputFile -Force
        Write-Host "  ✓ Browser demo recorded" -ForegroundColor Green
    } else {
        Write-Error "Recording failed"
    }
}

function Create-ClosingScreen {
    param(
        [string]$OutputFile
    )
    
    ffmpeg -f lavfi -i "color=c=#1e3d1a:s=1920x1080:d=2" `
        -vf "drawtext=fontfile=C\\:/Windows/Fonts/arial.ttf:text='Thanks for watching!':fontsize=60:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2" `
        -y $OutputFile 2>&1 | Out-Null
    
    Write-Host "  ✓ Closing screen created" -ForegroundColor Green
}

function Combine-VideoScenes {
    param(
        [string]$OutputFile
    )
    
    # Convert webm to mp4 for compatibility
    ffmpeg -i "temp/demo.webm" -c:v libx264 -c:a aac -y "temp/demo.mp4" 2>&1 | Out-Null
    
    # Create concat file
    @"
file 'title.mp4'
file 'demo.mp4'
file 'closing.mp4'
"@ | Out-File -FilePath "temp/concat.txt" -Encoding ASCII
    
    # Concatenate videos
    ffmpeg -f concat -safe 0 -i "temp/concat.txt" -c copy -y "temp/combined.mp4" 2>&1 | Out-Null
    
    # Add narration with boosted volume
    ffmpeg -i "temp/combined.mp4" -i "temp/narration.mp3" `
        -filter_complex "[1:a]volume=3.0[a]" `
        -map 0:v -map "[a]" `
        -c:v copy -c:a aac -shortest `
        -y $OutputFile 2>&1 | Out-Null
    
    Write-Host "  ✓ Scenes combined" -ForegroundColor Green
}

# Export function
Export-ModuleMember -Function Generate-CodeVideo

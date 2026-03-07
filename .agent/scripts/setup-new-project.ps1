# setup-new-project.ps1
# Automated setup script for new Antigravity IDE projects
# Author: Dan Chung
# Last Updated: 2026-02-01

param(
    [Parameter(Mandatory = $true)]
    [string]$ProjectName
)

$ErrorActionPreference = "Stop"
$projectRoot = "E:\AI CODING\= DAN PROJECTS"
$globalSkills = "$projectRoot\- SKILLS\.agent\skills"
$globalAgents = "$projectRoot\- SKILLS\.agent\agents"
$globalWorkflows = "$projectRoot\- SKILLS\.agent\workflows"
$globalRules = "$projectRoot\- SKILLS\.agent\rules\GEMINI.md"
$projectPath = Join-Path $projectRoot $ProjectName

Write-Host "🚀 Setting up new project: $ProjectName" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Gray

# Step 1: Create project directory
Write-Host "`n📁 Step 1/8: Creating project directory..." -ForegroundColor Yellow
if (Test-Path $projectPath) {
    Write-Host "  ⚠️  Project directory already exists!" -ForegroundColor Red
    $response = Read-Host "  Continue anyway? (y/n)"
    if ($response -ne 'y') {
        Write-Host "  ❌ Setup cancelled." -ForegroundColor Red
        exit 1
    }
}
New-Item -ItemType Directory -Path $projectPath -Force | Out-Null
Set-Location $projectPath
Write-Host "  ✓ Created: $projectPath" -ForegroundColor Green

# Step 2: Create .agent structure
Write-Host "`n📁 Step 2/8: Creating .agent structure..." -ForegroundColor Yellow
@("agents", "workflows", "scripts", "rules") | ForEach-Object {
    $dir = ".agent\$_"
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
    Write-Host "  ✓ Created: $dir" -ForegroundColor Green
}

# Step 3: Create skills symlink
Write-Host "`n🔗 Step 3/8: Creating skills symlink..." -ForegroundColor Yellow
try {
    cmd /c mklink /D ".agent\skills" $globalSkills 2>&1 | Out-Null
    Write-Host "  ✓ Symlink created: .agent\skills → $globalSkills" -ForegroundColor Green
}
catch {
    Write-Host "  ⚠️  Symlink creation failed. Run PowerShell as Administrator." -ForegroundColor Red
    Write-Host "  Manual command: cmd /c mklink /D `".agent\skills`" `"$globalSkills`"" -ForegroundColor Yellow
}

# Step 4: Copy agents and workflows
Write-Host "`n📋 Step 4/8: Copying agents and workflows..." -ForegroundColor Yellow
Copy-Item "$globalAgents\*" -Destination ".agent\agents\" -Recurse -Force
$agentCount = (Get-ChildItem ".agent\agents").Count
Write-Host "  ✓ Copied $agentCount agents" -ForegroundColor Green

Copy-Item "$globalWorkflows\*" -Destination ".agent\workflows\" -Recurse -Force
$workflowCount = (Get-ChildItem ".agent\workflows").Count
Write-Host "  ✓ Copied $workflowCount workflows" -ForegroundColor Green

Copy-Item $globalRules -Destination ".agent\rules\" -Force
Write-Host "  ✓ Copied GEMINI.md (global rules)" -ForegroundColor Green

# Step 5: Copy global .env
Write-Host "`n🔐 Step 5/8: Copying global .env file..." -ForegroundColor Yellow
$globalEnv = "$projectRoot\- SKILLS\.env"
if (Test-Path $globalEnv) {
    Copy-Item $globalEnv -Destination ".env" -Force
    Write-Host "  ✓ Copied .env from global template" -ForegroundColor Green
    Write-Host "  📝 Note: .env is in .gitignore (will not be committed)" -ForegroundColor Gray
}
else {
    Write-Host "  ⚠️  Global .env not found at: $globalEnv" -ForegroundColor Red
    Write-Host "  Creating empty .env file..." -ForegroundColor Yellow
    New-Item -ItemType File -Path ".env" -Force | Out-Null
    Write-Host "  ✓ Created empty .env (add your API keys manually)" -ForegroundColor Green
}

# Step 6: Create .gitignore
Write-Host "`n📝 Step 6/8: Creating .gitignore..." -ForegroundColor Yellow
@"
# Node
node_modules/
package-lock.json
npm-debug.log*

# Environment (CRITICAL - Contains API keys)
.env
.env.local
.env.*.local

# Build
dist/
build/
*.tsbuildinfo

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
desktop.ini

# Logs
*.log
logs/

# Testing
test-results/
playwright-report/
playwright/.cache/

# Temporary
tmp/
temp/
*.tmp
"@ | Set-Content .gitignore
Write-Host "  ✓ Created .gitignore" -ForegroundColor Green

# Step 7: Create package.json and install dependencies
Write-Host "`n📦 Step 7/8: Creating package.json and installing dependencies..." -ForegroundColor Yellow
$packageName = $ProjectName.ToLower() -replace ' ', '-'
@"
{
  "name": "$packageName",
  "version": "1.0.0",
  "description": "$ProjectName",
  "scripts": {
    "test": "playwright test",
    "preview": "npx http-server . -p 8080 -o"
  },
  "devDependencies": {
    "@playwright/test": "^1.41.0",
    "playwright": "^1.41.0",
    "http-server": "^14.1.1"
  }
}
"@ | Set-Content package.json
Write-Host "  ✓ Created package.json" -ForegroundColor Green

Write-Host "  Installing npm dependencies (this may take a minute)..." -ForegroundColor Gray
try {
    npm install --silent 2>&1 | Out-Null
    Write-Host "  ✓ Installed Playwright and dependencies" -ForegroundColor Green
}
catch {
    Write-Host "  ⚠️  npm install failed. Run manually: npm install" -ForegroundColor Red
}

# Step 8: Verification
Write-Host "`n✅ Step 8/8: Verifying setup..." -ForegroundColor Yellow
$skillCount = 0
if (Test-Path ".agent\skills") {
    $skillCount = (Get-ChildItem .agent\skills).Count
    Write-Host "  ✓ Skills linked: $skillCount" -ForegroundColor Green
}
else {
    Write-Host "  ⚠️  Skills symlink not created" -ForegroundColor Red
}

Write-Host "  ✓ Agents copied: $agentCount" -ForegroundColor Green
Write-Host "  ✓ Workflows copied: $workflowCount" -ForegroundColor Green

if (Test-Path "node_modules") {
    Write-Host "  ✓ Playwright installed" -ForegroundColor Green
}
else {
    Write-Host "  ⚠️  Playwright not installed (run: npm install)" -ForegroundColor Red
}

if (Test-Path ".env") {
    Write-Host "  ✓ .env file present" -ForegroundColor Green
}
else {
    Write-Host "  ⚠️  .env file missing" -ForegroundColor Red
}

# Final summary
Write-Host "`n" + ("=" * 60) -ForegroundColor Gray
Write-Host "🎉 Project setup complete!" -ForegroundColor Cyan
Write-Host "`nProject location: $projectPath" -ForegroundColor White
Write-Host "`n📋 Next steps:" -ForegroundColor Yellow
Write-Host "  1. Verify .env has your API keys" -ForegroundColor White
Write-Host "  2. Create README.md when ready" -ForegroundColor White
Write-Host "  3. Initialize Git when ready: git init" -ForegroundColor White
Write-Host "  4. Start coding!" -ForegroundColor White
Write-Host "`n💡 Tip: Use /brainstorm or /plan workflows to get started" -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Gray

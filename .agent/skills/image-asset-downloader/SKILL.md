---
name: Image Asset Downloader
description: Programmatically download images from stock photo APIs (Pexels, Unsplash, Pixabay) and curated libraries (NASA textures) directly to project folders. Optimized for Three.js textures, backgrounds, and 3D assets.
trigger: "download image", "get texture", "find image", "fetch background"
priority: P1
---

# Image Asset Downloader

> **Purpose:** Accelerate project creation by programmatically downloading images, textures, and backgrounds from stock photo APIs and curated libraries directly into project folders. Optimized for Three.js development workflows.

---

## 🎯 Use Cases

### When to Use This Skill

**Trigger Phrases:**
- "Download a wood texture"
- "Get me 3 mountain backgrounds"
- "Find a Mars planet texture"
- "Fetch images of dogs"
- "I need a brick wall texture for Three.js"

**Primary Use:**
- Teacher (Dan) rapidly building project prototypes
- Downloading textures for Three.js materials
- Getting backgrounds for games/simulations
- Sourcing reference images for student projects

---

## 🔑 API Configuration

### Supported Services

| Service | Free Tier | Rate Limit | Best For |
|---------|-----------|------------|----------|
| **Pexels** | ✅ Yes | 200 req/hour | General photos, textures, backgrounds |
| **Pixabay** | ✅ Yes | Unlimited* | Vectors, illustrations, general images |
| **NASA** | ✅ Yes | Unlimited | Planet textures, space imagery |

*Requires attribution link back to Pixabay

### Environment Variables

Add to your `.env` file:

```bash
# Pexels API (https://www.pexels.com/api/)
PEXELS_API_KEY=your-key-here

# Pixabay API (https://pixabay.com/api/docs/)
PIXABAY_API_KEY=your-key-here
```

### Getting API Keys

#### Pexels
1. Visit: https://www.pexels.com/api/
2. Click "Get Started"
3. Sign up with email
4. Copy API key from dashboard
5. **Free Tier:** 200 requests/hour

#### Pixabay
1. Visit: https://pixabay.com/api/docs/
2. Sign up for account
3. Navigate to API documentation
4. Copy API key
5. **Free Tier:** Unlimited (must link back to Pixabay)

---

## 💻 Implementation Patterns

### PowerShell Commands (Windows)

#### 1. Pexels - Search and Download

```powershell
# Search for images
$apiKey = $env:PEXELS_API_KEY
$query = "wood texture"
$perPage = 3

$response = Invoke-RestMethod -Uri "https://api.pexels.com/v1/search?query=$query&per_page=$perPage" -Headers @{Authorization=$apiKey}

# Download first result
$imageUrl = $response.photos[0].src.large
$filename = "images/wood-texture.jpg"
Invoke-WebRequest -Uri $imageUrl -OutFile $filename

Write-Host "✅ Downloaded: $filename"
```

#### 2. Pixabay - Search and Download

```powershell
# Search for images
$apiKey = $env:PIXABAY_API_KEY
$query = "brick wall"

$response = Invoke-RestMethod -Uri "https://pixabay.com/api/?key=$apiKey&q=$([uri]::EscapeDataString($query))&image_type=photo&per_page=3"

# Download first result
$imageUrl = $response.hits[0].largeImageURL
$filename = "textures/brick-wall.jpg"
Invoke-WebRequest -Uri $imageUrl -OutFile $filename

Write-Host "✅ Downloaded: $filename"
```

#### 3. NASA - Direct Download (No API Key)

```powershell
# Download Mars texture
$url = "https://nasa3d.arc.nasa.gov/shared_assets/images/mars_8k.jpg"
$filename = "textures/mars-8k.jpg"

Invoke-WebRequest -Uri $url -OutFile $filename
Write-Host "✅ Downloaded: $filename"
```

---

### Batch Download Script

```powershell
# Download multiple images at once
function Download-Images {
    param(
        [string]$Query,
        [int]$Count = 3,
        [string]$OutputDir = "images",
        [string]$Service = "pexels"
    )
    
    # Create output directory if it doesn't exist
    if (!(Test-Path $OutputDir)) {
        New-Item -ItemType Directory -Path $OutputDir | Out-Null
    }
    
    switch ($Service.ToLower()) {
        "pexels" {
            $apiKey = $env:PEXELS_API_KEY
            $response = Invoke-RestMethod -Uri "https://api.pexels.com/v1/search?query=$Query&per_page=$Count" -Headers @{Authorization=$apiKey}
            
            for ($i = 0; $i -lt $response.photos.Count; $i++) {
                $imageUrl = $response.photos[$i].src.large
                $filename = "$OutputDir/$Query-$($i+1).jpg" -replace ' ','-'
                Invoke-WebRequest -Uri $imageUrl -OutFile $filename
                Write-Host "✅ Downloaded: $filename"
            }
        }
        
        "unsplash" {
            $apiKey = $env:UNSPLASH_ACCESS_KEY
            
            for ($i = 0; $i -lt $Count; $i++) {
                $response = Invoke-RestMethod -Uri "https://api.unsplash.com/photos/random?query=$Query&client_id=$apiKey"
                $imageUrl = $response.urls.regular
                $filename = "$OutputDir/$Query-$($i+1).jpg" -replace ' ','-'
                Invoke-WebRequest -Uri $imageUrl -OutFile $filename
                Write-Host "✅ Downloaded: $filename"
            }
        }
        
        "pixabay" {
            $apiKey = $env:PIXABAY_API_KEY
            $response = Invoke-RestMethod -Uri "https://pixabay.com/api/?key=$apiKey&q=$([uri]::EscapeDataString($Query))&image_type=photo&per_page=$Count"
            
            for ($i = 0; $i -lt $response.hits.Count; $i++) {
                $imageUrl = $response.hits[$i].largeImageURL
                $filename = "$OutputDir/$Query-$($i+1).jpg" -replace ' ','-'
                Invoke-WebRequest -Uri $imageUrl -OutFile $filename
                Write-Host "✅ Downloaded: $filename"
            }
        }
    }
}

# Usage examples:
# Download-Images -Query "wood texture" -Count 3 -OutputDir "textures" -Service "pexels"
# Download-Images -Query "mountain" -Count 5 -OutputDir "backgrounds" -Service "unsplash"
```

---

## 🎨 Curated Resource Library

### NASA Planet Textures (No API Key Required)

```powershell
# Direct download URLs (8K resolution)
$nasaTextures = @{
    "mars"    = "https://nasa3d.arc.nasa.gov/shared_assets/images/mars_8k.jpg"
    "earth"   = "https://nasa3d.arc.nasa.gov/shared_assets/images/earth_8k.jpg"
    "jupiter" = "https://nasa3d.arc.nasa.gov/shared_assets/images/jupiter_8k.jpg"
    "moon"    = "https://nasa3d.arc.nasa.gov/shared_assets/images/moon_8k.jpg"
    "venus"   = "https://nasa3d.arc.nasa.gov/shared_assets/images/venus_8k.jpg"
    "saturn"  = "https://nasa3d.arc.nasa.gov/shared_assets/images/saturn_8k.jpg"
}

# Download all planet textures
foreach ($planet in $nasaTextures.Keys) {
    $url = $nasaTextures[$planet]
    $filename = "textures/$planet-8k.jpg"
    Invoke-WebRequest -Uri $url -OutFile $filename
    Write-Host "✅ Downloaded: $filename"
}
```

---

## 📁 Folder Structure

### Recommended Organization

```
project/
├── images/          ← General images, backgrounds
├── textures/        ← Material textures (wood, brick, metal, planet surfaces)
├── backgrounds/     ← Sky, environment backgrounds
└── assets/          ← Other assets (icons, UI elements)
```

### Naming Conventions

```
✅ Good:
- wood-texture-1.jpg
- mountain-bg-sunset.jpg
- mars-8k.jpg
- brick-wall-red.jpg

❌ Avoid:
- image1.jpg
- download.jpg
- IMG_1234.jpg
```

---

## 🚀 Common Use Cases

### Three.js Material Textures

```powershell
# Download wood texture for Three.js material
Download-Images -Query "wood texture" -Count 1 -OutputDir "textures" -Service "pexels"

# In Three.js code:
# const texture = new THREE.TextureLoader().load('textures/wood-texture-1.jpg');
# const material = new THREE.MeshStandardMaterial({ map: texture });
```

### Game Backgrounds

```powershell
# Download mountain backgrounds for game
Download-Images -Query "mountain landscape" -Count 3 -OutputDir "backgrounds" -Service "unsplash"
```

### Planet Textures for Solar System

```powershell
# Download all planet textures from NASA
$planets = @("mars", "earth", "jupiter", "moon", "venus", "saturn")
foreach ($planet in $planets) {
    $url = "https://nasa3d.arc.nasa.gov/shared_assets/images/${planet}_8k.jpg"
    Invoke-WebRequest -Uri $url -OutFile "textures/$planet-8k.jpg"
    Write-Host "✅ Downloaded: textures/$planet-8k.jpg"
}
```

### Material Textures (Brick, Metal, Stone)

```powershell
# Download various material textures
$materials = @("brick wall", "metal texture", "stone texture", "concrete texture")
foreach ($material in $materials) {
    Download-Images -Query $material -Count 1 -OutputDir "textures" -Service "pexels"
}
```

---

## 🎯 AI Assistant Workflow

### When User Says: "Download a wood texture"

**Step 1: Identify Requirements**
- Query: "wood texture"
- Count: 1 (default)
- Output: `textures/` folder
- Service: Pexels (default for textures)

**Step 2: Execute Command**
```powershell
$apiKey = $env:PEXELS_API_KEY
$response = Invoke-RestMethod -Uri "https://api.pexels.com/v1/search?query=wood texture&per_page=1" -Headers @{Authorization=$apiKey}
$imageUrl = $response.photos[0].src.large
Invoke-WebRequest -Uri $imageUrl -OutFile "textures/wood-texture.jpg"
```

**Step 3: Verify and Report**
```
✅ Downloaded: textures/wood-texture.jpg (2.3 MB)
📸 Source: Pexels
📏 Resolution: 4000x3000
```

---

### When User Says: "Get me 3 mountain backgrounds"

**Step 1: Identify Requirements**
- Query: "mountain"
- Count: 3
- Output: `backgrounds/` folder
- Service: Unsplash (best for backgrounds)

**Step 2: Execute Commands**
```powershell
Download-Images -Query "mountain" -Count 3 -OutputDir "backgrounds" -Service "unsplash"
```

**Step 3: Report**
```
✅ Downloaded: backgrounds/mountain-1.jpg (1.8 MB)
✅ Downloaded: backgrounds/mountain-2.jpg (2.1 MB)
✅ Downloaded: backgrounds/mountain-3.jpg (1.9 MB)
📸 Source: Unsplash
```

---

## 📊 Service Selection Guide

| Need | Best Service | Why |
|------|-------------|-----|
| **Textures** (wood, brick, metal) | Pexels | High-quality, realistic textures |
| **Backgrounds** (landscapes, sky) | Unsplash | Artistic, high-res backgrounds |
| **Planets** (Mars, Jupiter, etc.) | NASA | Scientifically accurate, 8K resolution |
| **General images** | Pixabay | Unlimited, good variety |
| **Vectors/Illustrations** | Pixabay | Only service with vectors |

---

## 🔐 Security & Attribution

### API Key Storage

**✅ DO:**
- Store in `.env` file (gitignored)
- Use environment variables in scripts
- Never commit API keys to Git

**❌ DON'T:**
- Hardcode keys in scripts
- Share keys publicly
- Commit `.env` to repository

### Attribution Requirements

| Service | Attribution Required? | How to Attribute |
|---------|----------------------|------------------|
| **Pexels** | ❌ No (but appreciated) | Optional: "Photo by [Name] on Pexels" |
| **Unsplash** | ✅ Yes (API terms) | "Photo by [Name] on Unsplash" |
| **Pixabay** | ✅ Yes (free tier) | Link back to Pixabay |
| **NASA** | ❌ No | Public domain |

---

## 🛠️ Troubleshooting

### Common Issues

**Issue: "401 Unauthorized"**
```
Solution: Check API key is set correctly
$env:PEXELS_API_KEY  # Should show your key
```

**Issue: "Rate limit exceeded"**
```
Solution: Wait or switch to different service
Pexels: 200/hour
Unsplash: 50/hour (demo)
Pixabay: Unlimited
```

**Issue: "Image URL returns 404"**
```
Solution: Some URLs expire. Re-run search to get fresh URLs
```

**Issue: "Folder doesn't exist"**
```powershell
# Create folder first
New-Item -ItemType Directory -Path "textures" -Force
```

---

## 🔗 Related Skills

- `@[skills/user-profile]` - API infrastructure and keys
- `@[skills/clean-code]` - Code quality standards
- `@[skills/frontend-design]` - Image usage in UI

---

## 📝 Quick Reference

### Most Common Commands

```powershell
# Download single texture
Download-Images -Query "wood texture" -Count 1 -OutputDir "textures" -Service "pexels"

# Download multiple backgrounds
Download-Images -Query "mountain" -Count 3 -OutputDir "backgrounds" -Service "unsplash"

# Download NASA planet texture
Invoke-WebRequest -Uri "https://nasa3d.arc.nasa.gov/shared_assets/images/mars_8k.jpg" -OutFile "textures/mars-8k.jpg"

# Download with custom filename
$response = Invoke-RestMethod -Uri "https://api.pexels.com/v1/search?query=brick&per_page=1" -Headers @{Authorization=$env:PEXELS_API_KEY}
Invoke-WebRequest -Uri $response.photos[0].src.large -OutFile "textures/brick-wall-red.jpg"
```

---

**Last Updated:** 2026-01-27  
**Priority:** P1 (Workflow Acceleration)  
**Trigger:** `download image`, `get texture`, `find image`, `fetch background`

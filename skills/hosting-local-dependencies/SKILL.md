---
name: Hosting Local Dependencies
description: Standards for locally hosting fonts, JavaScript libraries, and logos to maximize page performance. Eliminates CDN downloads at runtime for reliability and speed, especially behind the GFW.
trigger: manual
priority: P1
---

# Hosting Local Dependencies

> **Purpose:** Ensure all web pages load instantly by hosting fonts, JS libraries, and logos locally in the project folder. No CDN calls at runtime — everything ships with the repo and deploys to Cloudflare Pages.

---

## Why Local Hosting?

1. **Performance** — Zero network requests to third-party CDNs at page load
2. **China Reliability** — CDNs can be blocked or throttled behind the GFW
3. **Offline Capability** — Pages work fully offline once loaded
4. **Consistency** — No version drift from CDN updates
5. **Deploy with Git** — Assets push to Cloudflare Pages alongside code

---

## 📁 Required Folder Structure

Every project that uses locally hosted dependencies MUST follow this structure:

```
project-folder/
├── fonts/
│   ├── simkai.ttf           # KaiTi (楷体) — Chinese font (11.2 MB)
│   └── SourceSans3.ttf      # Source Sans 3 — English font / Aptos fallback (646 KB)
├── libs/
│   ├── tailwind.js           # Tailwind CSS runtime (407 KB)
│   ├── react.min.js          # React 18 production (11 KB)
│   ├── react-dom.min.js      # ReactDOM 18 production (132 KB)
│   ├── babel.min.js          # Babel standalone for JSX (3.1 MB)
│   └── particles.min.js     # Particles.js background effects (23 KB)
├── logos/
│   ├── TEHS LOGO TRANSPARENT.png
│   ├── IB DP LOGO TRANSPARENT.png
│   └── tehs_logo.png        # Favicon
├── images/                   # Project-specific images
└── index.html                # Main page
```

---

## 🔤 Fonts

### Required Fonts

| Font | File | Size | Language | Purpose |
|------|------|------|----------|---------|
| **KaiTi (楷体)** | `fonts/simkai.ttf` | 11.2 MB | Chinese | Primary Chinese font |
| **Source Sans 3** | `fonts/SourceSans3.ttf` | 646 KB | English | Aptos alternative for English |

### Font Loading Pattern

```html
<style>
  @font-face {
    font-family: 'KaiTi';
    src: url('fonts/simkai.ttf') format('truetype');
    font-weight: normal;
    font-style: normal;
    font-display: swap;
  }

  @font-face {
    font-family: 'Source Sans 3';
    src: url('fonts/SourceSans3.ttf') format('truetype');
    font-weight: 100 900;
    font-style: normal;
    font-display: swap;
  }

  body {
    font-family: 'Source Sans 3', 'KaiTi', '楷体', system-ui, sans-serif;
  }
</style>
```

> **IMPORTANT:** Always use `font-display: swap` to prevent invisible text during font loading. The `font-weight: 100 900` on Source Sans 3 enables all weight variants from a single file.

### ❌ NEVER Do This

```html
<!-- BANNED: Google Fonts API -->
<link href="https://fonts.googleapis.com/css2?family=Inter" rel="stylesheet">

<!-- BANNED: Any external font CDN -->
<link href="https://cdn.example.com/fonts/roboto.css" rel="stylesheet">
```

---

## 📦 JavaScript Libraries

### Required Libraries

| Library | File | Size | Version | CDN Source (for downloading only) |
|---------|------|------|---------|----------------------------------|
| **Tailwind CSS** | `libs/tailwind.js` | 407 KB | v3.x | `cdn.tailwindcss.com` |
| **React** | `libs/react.min.js` | 11 KB | 18.x | `unpkg.com/react@18/umd/react.production.min.js` |
| **ReactDOM** | `libs/react-dom.min.js` | 132 KB | 18.x | `unpkg.com/react-dom@18/umd/react-dom.production.min.js` |
| **Babel** | `libs/babel.min.js` | 3.1 MB | 7.x | `unpkg.com/@babel/standalone/babel.min.js` |
| **Particles.js** | `libs/particles.min.js` | 23 KB | 2.x | `cdn.jsdelivr.net/particles.js/2.0.0/particles.min.js` |

> The CDN URLs above are **only for initial download** to your local `libs/` folder. Never reference them in HTML.

### Library Loading Pattern

```html
<head>
  <!-- Tailwind (local) -->
  <script src="libs/tailwind.js"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            /* project-specific colors */
          },
        },
      },
    };
  </script>

  <!-- React + ReactDOM + Babel (local) -->
  <script src="libs/react.min.js"></script>
  <script src="libs/react-dom.min.js"></script>
  <script src="libs/babel.min.js"></script>
</head>

<body>
  <div id="root"></div>

  <!-- Particles (local, loaded before use) -->
  <script src="libs/particles.min.js"></script>

  <!-- App code uses Babel for JSX -->
  <script type="text/babel">
    function App() {
      return <div>Hello</div>;
    }
    const root = ReactDOM.createRoot(document.getElementById('root'));
    root.render(<App />);
  </script>
</body>
```

### Loading Order (Critical)

1. **Tailwind** → first (so utility classes resolve during render)
2. **Tailwind config** → immediately after Tailwind
3. **React** → before ReactDOM
4. **ReactDOM** → before Babel
5. **Babel** → before any `<script type="text/babel">` blocks
6. **Particles.js** → before particles initialization code

### ❌ NEVER Do This

```html
<!-- BANNED: CDN references in production HTML -->
<script src="https://cdn.tailwindcss.com"></script>
<script src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script src="https://cdn.jsdelivr.net/particles.js/2.0.0/particles.min.js"></script>
```

---

## 🏷️ Logos

### Standard Logos

| File | Size | Use |
|------|------|-----|
| `logos/TEHS LOGO TRANSPARENT.png` | 10 KB | Header logo, apple-touch-icon |
| `logos/IB DP LOGO TRANSPARENT.png` | 30 KB | IB programme branding |
| `logos/tehs_logo.png` | 21 KB | Favicon |

### Logo Usage Pattern

```html
<head>
  <link rel="icon" type="image/png" sizes="32x32" href="logos/tehs_logo.png" />
  <link rel="shortcut icon" href="logos/TEHS LOGO TRANSPARENT.png" />
  <link rel="apple-touch-icon" href="logos/TEHS LOGO TRANSPARENT.png" />
</head>
```

---

## 🚀 Setting Up a New Project

### Quick Setup (Copy from existing project)

The fastest way to add local dependencies to a new project is to copy the folders from an existing one:

```powershell
# From the project root, copy fonts and libs from students/
Copy-Item -Recurse "students/fonts" "new-project/fonts"
Copy-Item -Recurse "students/libs" "new-project/libs"
Copy-Item -Recurse "students/logos" "new-project/logos"
```

### Manual Setup (Download fresh)

If starting from scratch, download each file and save to the correct folder:

```powershell
# Create folders
mkdir fonts, libs, logos

# Download fonts
Invoke-WebRequest -Uri "https://github.com/nicholasgasior/gfonts/raw/master/fonts/source-sans-3/SourceSans3-VariableFont_wght.ttf" -OutFile "fonts/SourceSans3.ttf"
# simkai.ttf must be sourced from a Windows installation (C:\Windows\Fonts\simkai.ttf)

# Download libs
Invoke-WebRequest -Uri "https://cdn.tailwindcss.com" -OutFile "libs/tailwind.js"
Invoke-WebRequest -Uri "https://unpkg.com/react@18/umd/react.production.min.js" -OutFile "libs/react.min.js"
Invoke-WebRequest -Uri "https://unpkg.com/react-dom@18/umd/react-dom.production.min.js" -OutFile "libs/react-dom.min.js"
Invoke-WebRequest -Uri "https://unpkg.com/@babel/standalone/babel.min.js" -OutFile "libs/babel.min.js"
Invoke-WebRequest -Uri "https://cdn.jsdelivr.net/particles.js/2.0.0/particles.min.js" -OutFile "libs/particles.min.js"
```

---

## 📐 Optional Libraries

If a project needs additional libraries, download and add them to `libs/`:

| Library | When Needed | Download Source |
|---------|-------------|----------------|
| **Chart.js** | Data dashboards | `cdn.jsdelivr.net/npm/chart.js` |
| **THREE.js** | 3D graphics | `unpkg.com/three/build/three.min.js` |
| **Matter.js** | 2D physics | `unpkg.com/matter-js/build/matter.min.js` |
| **D3.js** | Data visualization | `cdn.jsdelivr.net/npm/d3` |

---

## ✅ Verification Checklist

Before deploying, verify:

- [ ] All `<script src="...">` paths are relative (no `https://`)
- [ ] All `@font-face` `src` URLs are relative (no `https://`)
- [ ] All `<link>` icon paths are relative
- [ ] `fonts/` folder contains both `.ttf` files
- [ ] `libs/` folder contains all 5 required `.js` files
- [ ] `logos/` folder contains TEHS and IB DP logos
- [ ] Page loads completely with network disconnected (offline test)
- [ ] `font-display: swap` is set on all `@font-face` rules

---

## 🔗 Related Skills

- `@[skills/user-profile]` — Font preferences and overall architecture
- `@[skills/cloudflare-china-deployment]` — Deploying local assets to Cloudflare Pages
- `@[skills/clean-code]` — Code quality standards

---

**Last Updated:** 2026-03-06

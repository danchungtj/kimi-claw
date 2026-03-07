---
name: Save-As Button Pattern
description: Implements a "Save As" button for single-file HTML projects, allowing students to save their work from deployed websites when USB drives are blocked on school computers. Uses File System Access API with Blob fallback.
trigger: "save-as button", "save as button", "add save functionality"
priority: P1
---

# Save-As Button Pattern

> **Purpose:** Enables students to save their single-file HTML projects directly from the deployed website when they cannot use USB drives on school computers. This pattern is used across all AI coding class projects.

---

## 🎯 Use Case

### Problem
- School computers block USB drives
- Students cannot save work from school computers to take home
- Projects are deployed to class website (e.g., tjaihackathon.org)
- Students need to retrieve their own work from the deployed site

### Solution
- Add a "Save As" button to every project
- Button saves the entire HTML file (including all inline code)
- Uses modern File System Access API with traditional Blob fallback
- Works on all browsers (Chrome, Safari, Firefox)

---

## 📋 Implementation Requirements

When the user says **"Create a save-as button"** or **"Add save functionality"**, implement the following:

### 1. Core Functionality

**Precise Logic:**
- Use **File System Access API** (`showSaveFilePicker`) as primary method
- Provide **Blob + anchor download** as fallback for unsupported browsers
- Capture entire HTML document using `document.documentElement.outerHTML`
- Default filename: `project.html` (or context-appropriate name)
- Default file extension: `.html`
- Include error handling and user notifications
- Button should be clearly visible with appropriate icon

### 2. Button Placement Strategy

**Placement depends on project type:**

| Project Type | Placement | Reasoning |
|--------------|-----------|-----------|
| **Games (Canvas/WebGL)** | Lower-right corner (fixed position) | Doesn't interfere with gameplay |
| **Dashboards/Data Apps** | Top-right corner (with other controls) | Near settings/config area |
| **Simulations (3D/Physics)** | Upper-right corner (fixed position) | Near HUD/control panel |
| **Forms/Tools** | Bottom of form or top-right | Near submit/action buttons |
| **Visualizations** | Top-right or bottom-right | Near control panel |
| **Simple Pages** | Top-right corner | Standard UI convention |

**General Rules:**
- ✅ Place near existing UI controls (HUD, settings, config panel)
- ✅ Use fixed positioning for games/simulations (doesn't scroll)
- ✅ Use absolute/relative positioning for document-based apps
- ✅ Ensure button doesn't cover important content
- ✅ Make button visible but not distracting

---

## 💻 Code Implementation

### Complete Save-As Button Code

```html
<!-- Save-As Button (Add to HTML body) -->
<button id="saveAsBtn" style="position: fixed; top: 10px; right: 10px; z-index: 9999; padding: 10px 15px; background: #4CAF50; color: white; border: none; border-radius: 5px; cursor: pointer; font-family: Arial, sans-serif; font-size: 14px; box-shadow: 0 2px 5px rgba(0,0,0,0.2); display: flex; align-items: center; gap: 8px;">
  <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M8 12L3 7L4.4 5.6L7 8.2V0H9V8.2L11.6 5.6L13 7L8 12Z" fill="white"/>
    <path d="M0 14H16V16H0V14Z" fill="white"/>
  </svg>
  Save As
</button>

<script>
// Save-As Functionality
document.getElementById('saveAsBtn').addEventListener('click', async function() {
  try {
    // Get the complete HTML document
    const htmlContent = getHTMLToSave();
    
    // Try modern File System Access API first
    if ('showSaveFilePicker' in window) {
      try {
        const handle = await window.showSaveFilePicker({
          suggestedName: 'project.html',
          types: [{
            description: 'HTML File',
            accept: { 'text/html': ['.html'] }
          }]
        });
        
        const writable = await handle.createWritable();
        await writable.write(htmlContent);
        await writable.close();
        
        alert('✅ File saved successfully!');
        return;
      } catch (err) {
        if (err.name === 'AbortError') {
          // User cancelled, do nothing
          return;
        }
        // Fall through to blob method
        console.warn('File System Access API failed, using fallback:', err);
      }
    }
    
    // Fallback: Traditional Blob download method
    const blob = new Blob([htmlContent], { type: 'text/html' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'project.html';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    
    alert('✅ File downloaded successfully!');
    
  } catch (error) {
    console.error('Save failed:', error);
    alert('❌ Failed to save file. Please try again.');
  }
});

// Function to capture the complete HTML document
function getHTMLToSave() {
  return document.documentElement.outerHTML;
}
</script>
```

---

## 🎨 Button Style Variations

### 1. Minimal Style (Games/Simulations)
```html
<button id="saveAsBtn" style="position: fixed; bottom: 20px; right: 20px; z-index: 9999; padding: 8px 12px; background: rgba(0,0,0,0.7); color: white; border: 1px solid rgba(255,255,255,0.3); border-radius: 4px; cursor: pointer; font-size: 12px; backdrop-filter: blur(10px);">
  💾 Save
</button>
```

### 2. Icon-Only (Compact)
```html
<button id="saveAsBtn" title="Save As" style="position: fixed; top: 10px; right: 10px; z-index: 9999; width: 40px; height: 40px; background: #4CAF50; color: white; border: none; border-radius: 50%; cursor: pointer; box-shadow: 0 2px 5px rgba(0,0,0,0.2); display: flex; align-items: center; justify-content: center;">
  💾
</button>
```

### 3. Dashboard Style (Integrated with Controls)
```html
<button id="saveAsBtn" style="padding: 10px 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: none; border-radius: 8px; cursor: pointer; font-size: 14px; font-weight: 600; box-shadow: 0 4px 15px rgba(0,0,0,0.2); transition: transform 0.2s;">
  <svg width="16" height="16" viewBox="0 0 16 16" fill="white" style="vertical-align: middle; margin-right: 8px;">
    <path d="M8 12L3 7L4.4 5.6L7 8.2V0H9V8.2L11.6 5.6L13 7L8 12Z"/>
    <path d="M0 14H16V16H0V14Z"/>
  </svg>
  Save Project
</button>
```

---

## 🔧 Customization Options

### Dynamic Filename (Based on Project)

```javascript
// For games
const filename = 'my-game.html';

// For simulations
const filename = 'solar-system-simulation.html';

// For dashboards
const filename = 'data-dashboard.html';

// Use in showSaveFilePicker
const handle = await window.showSaveFilePicker({
  suggestedName: filename,
  types: [{
    description: 'HTML File',
    accept: { 'text/html': ['.html'] }
  }]
});
```

### Add Timestamp to Filename

```javascript
function getTimestampedFilename(baseName) {
  const now = new Date();
  const timestamp = now.toISOString().replace(/[:.]/g, '-').slice(0, -5);
  return `${baseName}-${timestamp}.html`;
}

// Usage
suggestedName: getTimestampedFilename('project')
// Result: project-2026-01-27T15-51-32.html
```

### Custom Button Position (Per Project Type)

```javascript
// Function to position button based on project type
function positionSaveButton(projectType) {
  const btn = document.getElementById('saveAsBtn');
  
  const positions = {
    'game': 'position: fixed; bottom: 20px; right: 20px;',
    'dashboard': 'position: absolute; top: 20px; right: 20px;',
    'simulation': 'position: fixed; top: 20px; right: 20px;',
    'form': 'position: relative; margin: 20px auto; display: block;'
  };
  
  btn.style.cssText += positions[projectType] || positions.simulation;
}

// Usage
positionSaveButton('game');
```

---

## 📱 Browser Compatibility

| Browser | File System Access API | Blob Fallback |
|---------|------------------------|---------------|
| **Chrome 86+** | ✅ Yes | ✅ Yes |
| **Edge 86+** | ✅ Yes | ✅ Yes |
| **Safari 15.2+** | ⚠️ Limited | ✅ Yes |
| **Firefox** | ❌ No | ✅ Yes |
| **Mobile Chrome** | ⚠️ Limited | ✅ Yes |
| **Mobile Safari** | ❌ No | ✅ Yes |

**Note:** The implementation automatically falls back to Blob download on unsupported browsers.

---

## 🎓 Student Instructions

### How to Use the Save-As Button

1. **Visit your project** on the class website (e.g., https://tjaihackathon.org/projects/your-project)
2. **Click the "Save As" button** (usually in the top-right or bottom-right corner)
3. **Choose a location** on your computer (Desktop, Documents, etc.)
4. **Name your file** (e.g., `my-project.html`)
5. **Click "Save"**
6. **Open the saved file** in your browser to verify it works

### Troubleshooting

**Q: The button doesn't appear**  
**A:** Refresh the page (Ctrl+R or Cmd+R)

**Q: Save dialog doesn't open**  
**A:** Your browser will automatically download the file to your Downloads folder

**Q: File won't open after saving**  
**A:** Make sure the file has `.html` extension. Rename if needed.

**Q: Some features don't work after saving**  
**A:** If the project uses external resources (images, APIs), they may not work offline

---

## 🚀 Implementation Workflow

### When User Says: "Create a save-as button"

**Step 1: Identify Project Type**
- Game (Canvas/WebGL) → Bottom-right, fixed position
- Dashboard/Data App → Top-right, with controls
- Simulation (3D/Physics) → Top-right, fixed position
- Form/Tool → Near submit button
- Visualization → Top-right or bottom-right

**Step 2: Choose Button Style**
- Minimal (games/simulations)
- Icon-only (compact spaces)
- Full button (dashboards/forms)

**Step 3: Insert Code**
- Add button HTML to appropriate location
- Add save functionality script
- Test in browser

**Step 4: Verify**
- Click button → Save dialog appears
- Save file → File downloads
- Open saved file → Everything works

---

## 📋 Complete Example (Game Project)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>My Game</title>
  <style>
    body { margin: 0; overflow: hidden; }
    canvas { display: block; }
  </style>
</head>
<body>
  <!-- Game Canvas -->
  <canvas id="gameCanvas"></canvas>
  
  <!-- Save-As Button (Bottom-Right for Games) -->
  <button id="saveAsBtn" style="position: fixed; bottom: 20px; right: 20px; z-index: 9999; padding: 8px 12px; background: rgba(0,0,0,0.7); color: white; border: 1px solid rgba(255,255,255,0.3); border-radius: 4px; cursor: pointer; font-size: 12px; backdrop-filter: blur(10px);">
    💾 Save
  </button>

  <script>
    // Game code here...
    
    // Save-As Functionality
    document.getElementById('saveAsBtn').addEventListener('click', async function() {
      try {
        const htmlContent = getHTMLToSave();
        
        if ('showSaveFilePicker' in window) {
          try {
            const handle = await window.showSaveFilePicker({
              suggestedName: 'my-game.html',
              types: [{
                description: 'HTML File',
                accept: { 'text/html': ['.html'] }
              }]
            });
            
            const writable = await handle.createWritable();
            await writable.write(htmlContent);
            await writable.close();
            
            alert('✅ Game saved successfully!');
            return;
          } catch (err) {
            if (err.name === 'AbortError') return;
            console.warn('File System Access API failed, using fallback:', err);
          }
        }
        
        const blob = new Blob([htmlContent], { type: 'text/html' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'my-game.html';
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
        
        alert('✅ Game downloaded successfully!');
        
      } catch (error) {
        console.error('Save failed:', error);
        alert('❌ Failed to save file. Please try again.');
      }
    });

    function getHTMLToSave() {
      return document.documentElement.outerHTML;
    }
  </script>
</body>
</html>
```

---

## 🔗 Related Skills

- `@[skills/frontend-design]` - UI/UX patterns for button placement
- `@[skills/clean-code]` - Code quality standards
- `@[skills/user-profile]` - Student environment and constraints

---

## 📝 Quick Reference

### Trigger Phrases
- "Create a save-as button"
- "Add save functionality"
- "Add a save button"
- "Let students save their work"

### Default Implementation
1. **Button:** Top-right or bottom-right (context-dependent)
2. **Style:** Green button with download icon
3. **Filename:** `project.html` (or context-appropriate)
4. **Method:** File System Access API + Blob fallback
5. **Notification:** Alert on success/failure

---

**Last Updated:** 2026-01-27  
**Priority:** P1 (Common Pattern)  
**Trigger:** `save-as button`, `save as button`, `add save functionality`

# Memory: ESP32 Robotics Learning Roadmap — 2026-05-17

## What Was Researched

- **ESP32 robotics ecosystem**: Arduino IDE setup, L298N motor driver, HC-SR04 ultrasonic sensor, Bluetooth Classic (SerialBT), chassis assembly
- **Barbara Oakley's Learning How to Learn**: 8 principles embedded — chunking, focused/diffuse modes, spaced repetition (1d/3d/7d/14d), interleaving, working memory limits (4 chunks), metaphor/analogy, illusions of competence, Einstellung trap
- **Replicate API models**: Nano Banana Pro (primary, best text), Recraft v4.1 (fallback, vector style), FLUX-schnell (fast but garbled text)

## What Was Created

- **skills/learning-roadmap/SKILL.md** — 4-phase protocol: clarify → research/chunk → present plan + infographics → build HTML
- **.agent/workflows/learn.md** — IDE registration for `/learn` trigger
- **research/esp32-robotics-roadmap.html** — Full dark-theme roadmap with:
  - 6 chunks over 6 weeks (3 hrs/week)
  - Pomodoro study rhythm table
  - Spaced recall schedule
  - 5 ESP32-specific pitfalls
  - Oakley principles applied table
  - Parts list ($21-34 total)
  - Chinese resources (Bilibili, Taobao)
  - Trae IDE + Arduino IDE dual-workflow section
- **4 AI-generated infographics** (Recraft v4.1 on Replicate):
  - chunk-map-v2.webp (311 KB)
  - wiring-diagram-v2.webp (409 KB)
  - bluetooth-flow-v2.webp (357 KB)
  - trae-arduino-workflow.webp (477 KB)

## What Was Learned

- **Recraft v4.1 > FLUX-schnell for educational infographics**: Recraft outputs are 10-15x larger (300-500 KB vs 20-30 KB) with much cleaner lines and better text handling
- **Prompt strategy matters for text**: Nano Banana Pro = explicit quoted text works best. Recraft = minimize text, use visual descriptions (colors, shapes, positions)
- **Tiered approach for text in images**: (1) Nano Banana Pro with quoted labels, (2) Recraft with minimal text, (3) HTML/CSS overlay for perfect text
- **Dual-IDE workflow is valuable**: Trae for writing/thinking/AI help, Arduino IDE for compile/upload/hardware bridge. Same file, both open.
- **Replicate async pattern**: Submit → poll every 15-20s → download when succeeded. PowerShell `Invoke-RestMethod` works well for this.

## Dan's Preferences Revealed

- Wants **text on images** but understands diffusion model limitations
- **Nano Banana Pro is preferred** for educational diagrams
- **Recraft v4.1 acceptable as fallback** when primary fails
- **Never use Silicon Flow** for infographics (Replicate only)
- Wants **Trae IDE integration** in learning materials (dual workflow)
- Expects **memory artifacts after every push**

## Next Steps / Unresolved

- Test Nano Banana Pro on next infographic generation (we used Recraft for all 4 this time)
- Consider adding HTML/CSS text overlay technique for perfect labels
- Localize roadmap for Chinese students (bilingual labels, more Bilibili resources)
- Add interactive elements to roadmap (collapsible chunks already done, could add progress checkboxes)

---
name: Bilibili Video Embedding
description: Standards and patterns for embedding Bilibili videos in teaching pages. Captures the HTTPS fix and premium interactive styling.
---

# Bilibili Video Embedding Skill

**Purpose:** Standardize the embedding of Bilibili videos across all teaching pages to ensure 100% compatibility with local `file://` environments and maintain a premium, interactive aesthetic.

**Use this skill when:**
- Adding new video content to any IB subject page (Chemistry, Physics, English B, etc.).
- Fixing broken video embeds that show as white boxes or "Connection Refused".
- Improving the visual presentation of existing video embeds.

---

## 🚨 The Critical Pitfall: Protocol-Relative URLs

Bilibili's default "Copy Embed Code" provides a protocol-relative URL:
```html
<!-- ❌ WRONG (fails on file://) -->
<iframe src="//player.bilibili.com/player.html?..." ...></iframe>
```

When a page is opened locally (e.g., `file:///E:/...`), the browser attempts to load `file://player.bilibili.com/...`, which does not exist and results in a broken embed.

**THE GOLDEN RULE:** Always explicitly use `https:`.
```html
<!-- ✅ CORRECT (works everywhere) -->
<iframe src="https://player.bilibili.com/player.html?..." ...></iframe>
```

---

## 🎨 Premium Styling Pattern

Videos must be encapsulated in a standardized interactive wrapper to match the project's "Dark Night / Golden Amber" aesthetic.

### Component Structure
```html
<!-- SECTION HEADER (Bilingual) -->
<h4 style="margin-top:2rem;">🎬 Listening Practice Videos (听力练习视频)</h4>

<!-- VIDEO WRAPPER -->
<div style="margin: 1.5rem 0; padding: 1rem; background: #f8fafc; border-radius: 8px; border: 1px solid #e2e8f0;">
    <!-- VIDEO TITLE -->
    <p style="margin: 0 0 0.5rem 0; font-weight: 600; color: #1e3a5f; font-size: 0.9rem;">📺 Video Title Here (视频标题)</p>
    
    <!-- IFRAME -->
    <iframe 
        src="https://player.bilibili.com/player.html?isOutside=true&aid=AID_HERE&bvid=BVID_HERE&p=1&autoplay=0" 
        scrolling="no" border="0" frameborder="no" framespacing="0" allowfullscreen="true" 
        style="width: 560px; height: 315px; max-width: 100%; border-radius: 6px;"></iframe>
</div>
```

### Key Parameters
- `autoplay=0`: **Mandatory.** Never autoplay educational videos.
- `width: 560px`: Standard wide format.
- `max-width: 100%`: Ensures mobile responsiveness.
- `border-radius: 6px`: Softens the iframe edges.
- `background: #f8fafc`: Provides a subtle contrast against the main white page background.

---

## 🛠️ Implementation Workflow (The /bilibili-embed command)

1. **Extract Identifiers:** Find the `aid` and `bvid` from the Bilibili URL or raw embed code.
2. **Standardize Protocol:** Change `//` to `https:`.
3. **Apply Wrapper:** Wrap the `<iframe>` in the `div` with `padding: 1rem` and `background: #f8fafc`.
4. **Header Check:** Ensure there is an `H4` header with an emoji if it's the first video in a section.
5. **Autoplay Check:** Ensure `autoplay=0` is present in the query string.

---

**Last Updated:** 2026-02-20
**Status:** MANDATORY for all video additions.

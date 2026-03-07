---
description: How to embed Bilibili videos with the correct protocol and styling.
---

1. **Verify Identifiers**: 
   - Extract `aid` and `bvid` from the user's provided link or iframe.
   - Example: `BV1ARf3BHEEy`, `aid=116103149781304`.

2. **Compose HTTPS URL**:
   - MUST use `https://player.bilibili.com/player.html?...`
   - APPEND `&autoplay=0` to the query string.
   - APPEND `&isOutside=true` to ensure external visibility.

3. **Apply Premium Wrapper**:
   - Create a `div` with these styles: `margin: 1.5rem 0; padding: 1rem; background: #f8fafc; border-radius: 8px; border: 1px solid #e2e8f0;`.
   - Include a bilingual title `p` tag inside the div.

4. **Verify Header**:
   - If this is the start of a video group, ensure an `H4` header is present.

5. **Final Code Template**:
   ```html
   <div style="margin: 1.5rem 0; padding: 1rem; background: #f8fafc; border-radius: 8px; border: 1px solid #e2e8f0;">
       <p style="margin: 0 0 0.5rem 0; font-weight: 600; color: #1e3a5f; font-size: 0.9rem;">📺 Video Title (视频名称)</p>
       <iframe 
           src="https://player.bilibili.com/player.html?isOutside=true&aid=AID&bvid=BVID&p=1&autoplay=0" 
           scrolling="no" border="0" frameborder="no" framespacing="0" allowfullscreen="true" 
           style="width: 560px; height: 315px; max-width: 100%; border-radius: 6px;"></iframe>
   </div>
   ```

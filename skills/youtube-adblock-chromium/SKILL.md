---
name: "youtube-adblock-chromium"
description: "Step-by-step guide to fixing YouTube ads on Chromium browsers (Edge/Chrome) using uBlock Origin and a userscript. Invoke when user sees YouTube ads on Chromium despite ad blockers, or asks why Firefox/Zen works but Edge/Chrome does not."
---

# YouTube Ad Blocking on Chromium Browsers (Edge, Chrome)

## What This Skill Covers

This document explains why YouTube ads recently started appearing on Chromium browsers such as Microsoft Edge and Google Chrome, why the same setup works on Firefox-based browsers like Zen Browser, and the exact steps to fix it.

Use this skill when:
- YouTube ads are showing on Edge or Chrome even with uBlock Origin enabled.
- You want to understand why Firefox/Zen Browser blocks the ads but Chromium does not.
- You need a reproducible setup to send to another device or person by email.

---

## 1. What Changed (Why Ads Suddenly Appeared)

Starting around June 2025, YouTube rolled out a new anti-adblock measure to a subset of users. The key change is an inline `<script>` that YouTube injects at the top of every watch-page `<head>`:

```javascript
<script id="bc-def" nonce="...">'use strict';
function a(b,c){try{Object.defineProperty(b,c,{writable:!1,configurable:!1})}catch(d){}}
a(window,"fetch");
a(window,"JSON");
a(window.JSON,"stringify");
a(window.JSON,"parse");
a(window,"Array");
a(Array.prototype,"push");
a(Array.prototype,"forEach");
// ...
</script>
```

This script locks important global objects (`fetch`, `JSON.stringify`, `Array.prototype.push`, etc.) by marking them non-writable and non-configurable. Ad blockers normally intercept these globals to strip ad data from YouTube's InnerTube API responses. Once YouTube locks them, uBlock Origin's scriptlets can no longer hook them, so ads slip through.

YouTube also began serving "fake buffering" delays when it detects ad blocking: the main video stream receives a server-side backoff equal to ~80% of the skipped ad duration, causing 4–24 seconds of spinning buffer before the video plays.

Sources:
- uBlock Origin uAssets pinned issue: https://github.com/uBlockOrigin/uAssets/issues/30157
- Technical write-up of the locker script and fake buffering: https://iter.ca/post/yt-adblock/

---

## 2. Why Firefox / Zen Browser Works but Edge / Chrome Does Not

| Factor | Edge / Chrome (Chromium) | Zen Browser / Firefox |
|--------|--------------------------|------------------------|
| Extension API available to uBlock Origin | Manifest V2, but Chromium restricts ad blockers to **scriptlets only** for modifying page JS | Manifest V2 with full **`webRequest` blocking** plus scriptlets |
| Built-in browser blocker | Microsoft Edge has **Tracking Prevention**, which interferes with uBlock Origin scriptlets | Firefox Enhanced Tracking Protection works alongside uBlock without conflict |
| YouTube locker script impact | Scriptlets are the main defense; locking globals breaks them more easily | Network-level blocking provides a second interception path |
| Result | Ads and anti-adblock popups can bypass uBlock | Ads are blocked at the network layer even if page scripts fail |

Zen Browser is Firefox-based, so it benefits from Firefox's stronger extension APIs. Edge is Chromium-based and additionally layers Microsoft's Tracking Prevention on top, which uAssets specifically identifies as breaking YouTube scriptlets.

A further difference is **server-side ad insertion (SSDAI/DAI)**. YouTube can stitch ads directly into the video stream on the server before the browser receives any data. In that case the browser sees a single stream containing both content and ads, and no page-level filter or userscript can separate them. Firefox-based browsers with full `webRequest` blocking have a better chance of rejecting or manipulating the stream URLs, which is one reason the same account may see ads on Chromium but not on Zen.

---

## 3. Prerequisites

Before applying the fix, confirm:

1. **uBlock Origin** is installed (not uBlock Origin Lite). Lite uses Manifest V3 and cannot run the required scriptlets.
2. uBlock Origin is version **1.70.0 or newer**. Older versions do not contain the latest YouTube filters.
3. You are willing to disable other ad blockers on YouTube. Running Adblock Plus, AdGuard, or Edge Tracking Prevention alongside uBlock Origin causes conflicts.

---

## 4. Step-by-Step Fix for Edge / Chrome

Perform these steps in order. Open YouTube in a **new tab** after completing each section to test.

### 4.1 Update uBlock Origin

1. Open `edge://extensions` (Edge) or `chrome://extensions` (Chrome).
2. Enable **Developer mode** if it is not already on.
3. Click **Update** to force all extensions to update.
4. Verify uBlock Origin is at least version **1.70.0**.

### 4.2 Disable Microsoft Edge Tracking Prevention on YouTube

This is the single most important Edge-specific step.

1. Go to any YouTube video.
2. Click the **lock icon** to the left of the address bar.
3. Find **Tracking Prevention** and set it to **Off**.

Alternatively, disable it globally:

1. Edge menu → **Settings**.
2. **Privacy, search, and services**.
3. Under **Tracking prevention**, select **Basic** or click **Exceptions** and add `youtube.com`.

### 4.3 Remove Conflicting Blockers

1. Disable **Adblock Plus**, **AdGuard**, or any other ad-blocking extension.
2. Disable any other userscripts that touch YouTube.
3. In uBlock Origin: Dashboard → **Settings** → **Backup/restore** → **Reset to default settings**.
   - This removes custom filters temporarily. You will re-add only the necessary ones below.
4. Do **not** remove the default filter lists that ship with uBlock Origin.

### 4.4 Update Filter Lists

1. Open uBlock Origin Dashboard.
2. Go to the **Filter lists** tab.
3. Click **Update now** and wait until all lists finish updating.
4. Force the quick-fixes list to refresh by opening this link in a new tab:
   https://ublockorigin.github.io/uAssets/update-lists.html?listkeys=ublock-quick-fixes&manual=1
5. After the page loads, open YouTube in a new tab.

### 4.5 Enable the Experimental Filter List

1. In uBlock Dashboard → **Filter lists**.
2. Scroll to the bottom and check **uBlock filters – Experimental**.
3. Click **Apply changes**.
4. This list helps mitigate the "fake buffering" delay.

### 4.6 Add the `isInlinePlaybackNoAd` Filter

This filter tells YouTube's InnerTube API to serve the video without ads, which also removes the associated fake-buffering backoff.

1. In uBlock Dashboard → **My filters**.
2. Paste exactly:

```
www.youtube.com##+js(trusted-replace-outbound-text, JSON.stringify, 'contentPlaybackContext":{', 'contentPlaybackContext":{"isInlinePlaybackNoAd":true,', condition, 'contentPlaybackContext')
```

3. Click **Apply changes**.

Note: If you get a warning that `trusted-replace-outbound-text` requires trusted permissions, go to Dashboard → Settings → **I am an advanced user**, then set `trustedListPrefixes` to allow `ubo:`.

### 4.7 Install the uAssets Violentmonkey Script (Required on Chromium)

The pinned uAssets fix relies on a userscript that removes YouTube's locker script before it runs. Tampermonkey is **not recommended** because it cannot guarantee synchronous page injection.

1. Install **Violentmonkey** from the Chrome Web Store:
   https://chromewebstore.google.com/detail/violentmonkey/jinjaccalgkegednnccohejagnlnfdag
2. Click the Violentmonkey icon → **Settings** (cog icon).
3. In the left sidebar, choose **Settings**.
4. Scroll to **Advanced** and check **Synchronous page mode**.
5. Go to **Installed scripts** in the left sidebar.
6. Click the **+** icon to create a new script.
7. Replace the default template with the following:

```javascript
// ==UserScript==
// @name YouTube Anti-Adblock Locker Remover
// @namespace UserScripts
// @match https://www.youtube.com/*
// @grant none
// @version 1.0
// @run-at document-start
// ==/UserScript==

const textContentFactory = (() => {
  const out = { createScript: s => s };
  const { trustedTypes: tt } = self;
  if (tt instanceof Object) {
    if (typeof tt.getPropertyType === "function") {
      if (tt.getPropertyType("script", "textContent") === "TrustedScript") {
        return tt.createPolicy("userscript", out);
      }
    }
  }
  return out;
})();

const handleMutations = mutations => {
  for (const mutation of mutations) {
    for (const node of mutation.addedNodes) {
      if (
        node.nodeName === "SCRIPT" &&
        node.textContent.includes('window,"fetch"')
      ) {
        node.textContent = textContentFactory.createScript("");
      }
    }
  }
};

let observer = new MutationObserver(handleMutations);
observer.observe(document, {
  childList: true,
  subtree: true
});

document.addEventListener('DOMContentLoaded', () => {
  observer.disconnect();
  observer = null;
}, { once: true });
```

8. Click **Save**.
9. Click **Settings** at the top left of the script editor.
10. Under **Custom metadata**, set:
    - `@run-at` → `document-start`
    - `@inject-into` → `page`
11. Save again.

### 4.8 Restart the Browser and Test

1. Close all Edge/Chrome windows.
2. Reopen the browser.
3. Open a YouTube video known to have ads.
4. Check for pre-roll ads, mid-roll ads, sidebar sponsored cards, and the "Experiencing interruptions?" popup.

---

## 5. Alternative: Tampermonkey Userscript

If you cannot install Violentmonkey, the following Tampermonkey-compatible script combines the locker-script removal, the `isInlinePlaybackNoAd` injection, and DOM cleanup. It is less reliable than the Violentmonkey approach but often works.

```javascript
// ==UserScript==
// @name         YouTube Ad Cleaner (uAssets-style)
// @namespace    http://tampermonkey.net/
// @version      3.0
// @description  Strip YouTube anti-adblock scripts, ad data from network responses, and DOM ads
// @author       You
// @match        https://www.youtube.com/*
// @match        https://www.youtube-nocookie.com/*
// @grant        none
// @run-at       document-start
// @inject-into  page
// ==/UserScript==

(function() {
    'use strict';

    // Remove YouTube's anti-adblock locker script before it locks globals
    const textContentFactory = (() => {
        const out = { createScript: s => s };
        const { trustedTypes: tt } = self;
        if (tt instanceof Object) {
            if (typeof tt.getPropertyType === 'function') {
                if (tt.getPropertyType('script', 'textContent') === 'TrustedScript') {
                    return tt.createPolicy('userscript', out);
                }
            }
        }
        return out;
    })();

    const handleMutations = mutations => {
        for (const mutation of mutations) {
            for (const node of mutation.addedNodes) {
                if (
                    node.nodeName === 'SCRIPT' &&
                    node.textContent &&
                    node.textContent.includes('window,"fetch"')
                ) {
                    node.textContent = textContentFactory.createScript('');
                }
            }
        }
    };

    const scriptObserver = new MutationObserver(handleMutations);
    scriptObserver.observe(document, { childList: true, subtree: true });
    document.addEventListener('DOMContentLoaded', () => {
        scriptObserver.disconnect();
    }, { once: true });

    // Inject isInlinePlaybackNoAd into InnerTube player requests
    const originalStringify = JSON.stringify;
    JSON.stringify = function(value, replacer, space) {
        let text = originalStringify.apply(this, arguments);
        if (
            typeof text === 'string' &&
            text.includes('contentPlaybackContext') &&
            !text.includes('"isInlinePlaybackNoAd"')
        ) {
            text = text.replace(
                /"contentPlaybackContext":\{/,
                '"contentPlaybackContext":{"isInlinePlaybackNoAd":true,'
            );
        }
        return text;
    };

    // Prune ad objects from common YouTube response keys
    const AD_KEYS = [
        'adPlacements',
        'playerAds',
        'adBreakHeartbeatParams',
        'adServingData',
        'adSlots',
        'adSignalsInfo',
        'adsEngagementPanelContentRenderer'
    ];

    const AD_RENDERERS = new Set([
        'adSlotRenderer',
        'adBreakRenderer',
        'playerLegacyDesktopWatchAdsRenderer',
        'bannerPromoRenderer',
        'inFeedAdLayoutRenderer',
        'displayAdRenderer',
        'videoOverlayAdRenderer',
        'imageOverlayAdRenderer',
        'adsEngagementPanelContentRenderer',
        'shelfRenderer',
        'productShelfRenderer',
        'productRenderer',
        'shoppingItemRenderer',
        'promotedSparklesWebRenderer'
    ]);

    function pruneAds(obj) {
        if (obj === null || typeof obj !== 'object') return obj;
        if (Array.isArray(obj)) {
            return obj
                .filter(item => {
                    if (!item || typeof item !== 'object') return true;
                    const key = Object.keys(item)[0];
                    return !key || !AD_RENDERERS.has(key);
                })
                .map(pruneAds);
        }
        const out = {};
        for (const [k, v] of Object.entries(obj)) {
            if (AD_KEYS.includes(k)) continue;
            if (k === 'auxiliaryUi' && v && v.messageRenderers) {
                delete v.messageRenderers.adBlockMessageRenderer;
                delete v.messageRenderers.engagementPanelPopupViewModel;
            }
            out[k] = pruneAds(v);
        }
        return out;
    }

    function cleanJsonResponse(text) {
        if (typeof text !== 'string') return text;
        const trimmed = text.trim();
        if (!trimmed.startsWith('{') && !trimmed.startsWith('[')) return text;
        try {
            const parsed = JSON.parse(text);
            const cleaned = pruneAds(parsed);
            return JSON.stringify(cleaned);
        } catch (e) {
            return text;
        }
    }

    // Intercept fetch and XHR for InnerTube endpoints
    function interceptFetch() {
        const originalFetch = window.fetch;
        window.fetch = async function(...args) {
            const response = await originalFetch.apply(this, args);
            const url = args[0] && args[0].url ? args[0].url : String(args[0]);
            const isAdSensitive = url.includes('/youtubei/v1/') && /player|next|browse|reel/.test(url);
            if (!isAdSensitive) return response;
            try {
                const cloned = response.clone();
                const text = await cloned.text();
                const cleaned = cleanJsonResponse(text);
                if (cleaned !== text) {
                    return new Response(cleaned, {
                        status: response.status,
                        statusText: response.statusText,
                        headers: response.headers
                    });
                }
            } catch (e) {}
            return response;
        };
    }

    function interceptXHR() {
        const originalOpen = XMLHttpRequest.prototype.open;
        const originalSend = XMLHttpRequest.prototype.send;

        XMLHttpRequest.prototype.open = function(method, url) {
            this._url = url;
            return originalOpen.apply(this, arguments);
        };

        XMLHttpRequest.prototype.send = function(...args) {
            const xhr = this;
            const url = xhr._url || '';
            const isAdSensitive = url.includes('/youtubei/v1/') || url.includes('/watch?') || url.includes('/browse?');

            if (isAdSensitive) {
                const originalOnReady = xhr.onreadystatechange;
                xhr.onreadystatechange = function() {
                    if (xhr.readyState === 4 && xhr.responseText) {
                        try {
                            const cleaned = cleanJsonResponse(xhr.responseText);
                            if (cleaned !== xhr.responseText) {
                                Object.defineProperty(xhr, 'responseText', {
                                    get: function() { return cleaned; },
                                    configurable: true
                                });
                            }
                        } catch (e) {}
                    }
                    if (originalOnReady) originalOnReady.apply(this, arguments);
                };
            }
            return originalSend.apply(xhr, args);
        };
    }

    function interceptYtData() {
        ['ytInitialData', 'ytInitialPlayerResponse', 'ytInitialHomePageResponse'].forEach(name => {
            let cleaned = false;
            Object.defineProperty(window, name, {
                configurable: true,
                enumerable: true,
                get() { return window['__clean_' + name]; },
                set(value) {
                    if (!cleaned && value && typeof value === 'object') {
                        cleaned = true;
                        window['__clean_' + name] = pruneAds(value);
                        return;
                    }
                    window['__clean_' + name] = value;
                }
            });
        });
    }

    function suppressNagConfig() {
        const cfg = window.yt && window.yt.config_;
        if (cfg && cfg.openPopupConfig && cfg.openPopupConfig.supportedPopups) {
            cfg.openPopupConfig.supportedPopups.adBlockMessageViewModel = false;
            cfg.openPopupConfig.supportedPopups.engagementPanelPopupViewModel = false;
            cfg.openPopupConfig.supportedPopups.legalComplianceConfirmDialogViewModel = false;
        }
    }

    function hideAdUI() {
        const selectors = [
            '.ytp-ad-module',
            '.ytp-ad-skip-button-slot',
            '.ytp-ad-skip-button',
            '.ytp-ad-skip-button-modern',
            '.ytp-ad-duration-remaining',
            '.ytp-ad-text',
            '.ytp-ad-preview-container',
            '.ytp-ad-overlay-container',
            '.ytp-ad-progress-list',
            '.ytp-ad-progress',
            '.ytp-ad-player-overlay',
            'ytd-display-ad-renderer',
            'ytd-ad-slot-renderer',
            'ytd-banner-promo-renderer',
            'ytd-statement-banner-renderer',
            'ytd-in-feed-ad-layout-renderer',
            'ytd-engagement-panel-section-list-renderer[target-id="engagement-panel-ads"]',
            'ytd-video-masthead-ad-v3-renderer',
            'ytd-merchandise-shelf-renderer',
            'ytd-shopping-item-renderer',
            'ytd-product-list-renderer',
            'ytd-promoted-sparkles-web-renderer',
            '#player-ads',
            '.ytd-player-legacy-desktop-watch-ads-renderer',
            '.ytd-video-overlay-ad-renderer',
            'ytd-ad-slot-layout-manager'
        ];
        selectors.forEach(sel => {
            document.querySelectorAll(sel).forEach(el => {
                el.style.setProperty('display', 'none', 'important');
                el.style.setProperty('visibility', 'hidden', 'important');
            });
        });
    }

    function forceSkipVideoAd() {
        const player = document.querySelector('.html5-video-player');
        if (!player) return;
        if (typeof player.getAdState === 'function' && player.getAdState() > 0) {
            const video = player.querySelector('video');
            if (video && isFinite(video.duration) && video.currentTime < video.duration - 0.5) {
                video.currentTime = video.duration;
            }
        }
        const skipBtn = document.querySelector('.ytp-ad-skip-button, .ytp-ad-skip-button-modern, .ytp-ad-skip-button-slot');
        if (skipBtn) skipBtn.click();
    }

    function startObserver() {
        hideAdUI();
        suppressNagConfig();
        forceSkipVideoAd();

        const observer = new MutationObserver(() => {
            hideAdUI();
            suppressNagConfig();
            forceSkipVideoAd();
        });

        if (document.body) {
            observer.observe(document.body, { childList: true, subtree: true });
        } else {
            document.addEventListener('DOMContentLoaded', () => {
                observer.observe(document.body, { childList: true, subtree: true });
            });
        }

        setInterval(() => {
            hideAdUI();
            forceSkipVideoAd();
        }, 500);
    }

    interceptFetch();
    interceptXHR();
    interceptYtData();

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', startObserver);
    } else {
        startObserver();
    }
})();
```

To install:

1. Install Tampermonkey from the Chrome Web Store.
2. Click the Tampermonkey icon → **Create a new script**.
3. Paste the code above and save.
4. Set the script to run at `document-start`.

---

## 6. What to Do If Ads Are Still Server-Side Inserted (SSDAI/DAI)

If the player config contains `daiConfig` or `sendSsdaiMissingAdBreakReasons`, YouTube is stitching ads into the stream on the server. Page-level filters and userscripts cannot remove these ads. Try the following in order:

### 6.1 Disable DAI experiment flags

Add to **My filters**:

```
youtube.com##+js(set, yt.config_.EXPERIMENT_FLAGS.web_player_gvi_wexit, false)
youtube.com##+js(set, yt.config_.EXPERIMENT_FLAGS.web_player_ss_dai, false)
youtube.com##+js(set, yt.config_.EXPERIMENT_FLAGS.enable_ssdai, false)
youtube.com##+js(set, yt.config_.EXPERIMENT_FLAGS.html5_server_driven_abr, false)
youtube.com##+js(set, yt.config_.EXPERIMENT_FLAGS.web_player_gvi_wexit_diff, false)
```

These attempt to force YouTube back to a client-side ad path. YouTube may ignore them if the account is hard-bucketed into DAI.

### 6.2 Block DAI manifest parameters

Add to **My filters** (may break playback):

```
||youtube.com/api/manifest/dash/*googlevideo.com$xhr,domain=youtube.com
||googlevideo.com/videoplayback?*dai*$xhr,domain=youtube.com
||googlevideo.com/videoplayback?*oada*$xhr,domain=youtube.com
```

### 6.3 Escape the A/B bucket

DAI is often tied to a Google account or cookie bucket. Try:

- Edge **InPrivate** window with only uBlock Origin
- A different Google account
- Clear all `youtube.com` and `google.com` cookies, then sign in again

### 6.4 Use a Firefox-based browser for YouTube

If none of the above works, the practical fix is to use Zen Browser (or Firefox with uBlock Origin) for YouTube. The Firefox extension API can act on network requests before the ad-stitched stream reaches the player, which Chromium's page-level scriptlets cannot do.

---

## 7. Quick Troubleshooting

| Symptom | Likely Cause | Fix |
|---------|--------------|-----|
| Ads still appear | Edge Tracking Prevention is on | Disable it for YouTube |
| Ads still appear | uBlock Origin outdated | Update to 1.70.0+ |
| Ads still appear | Multiple blockers conflicting | Disable Adblock Plus/AdGuard |
| "Experiencing interruptions?" popup / fake buffering | Missing `isInlinePlaybackNoAd` | Add the filter from section 4.6 |
| uBlock scriptlets not running | YouTube locker script present | Install the Violentmonkey script from section 4.7 |
| Works in Firefox/Zen but not Edge | Chromium API limitations + Edge Tracking Prevention | Apply all Edge-specific steps |
| Ads still appear with DAI config in `ytInitialPlayerResponse` | Server-side ad insertion | Follow section 6 |

---

## 8. Sources and References

- uBlock Origin uAssets YouTube master issue: https://github.com/uBlockOrigin/uAssets/issues/30157
- Technical analysis of fake buffering and `isInlinePlaybackNoAd`: https://iter.ca/post/yt-adblock/
- Peter Lowe blocklist (hostnames only, does not block YouTube in-stream ads): https://pgl.yoyo.org/adservers/
- Zen Browser repository: https://github.com/zen-browser
- Violentmonkey Chrome extension: https://chromewebstore.google.com/detail/violentmonkey/jinjaccalgkegednnccohejagnlnfdag

---

## 9. How to Email This Skill

This file is a standard Markdown file. To send it as an email attachment:

1. Locate the file on disk:
   `<project-root>/skills/youtube-adblock-chromium/SKILL.md`
2. Attach `SKILL.md` to your email.
3. The recipient can read it in any text editor or Markdown viewer.

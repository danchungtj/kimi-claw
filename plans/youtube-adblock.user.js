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

    // -------------------------------------------------------------------------
    // 1. Remove YouTube's anti-adblock <script> that overrides fetch/XHR
    //    This is the technique from uAssets issue #30157 post #2.
    // -------------------------------------------------------------------------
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

    // -------------------------------------------------------------------------
    // 2. Inject isInlinePlaybackNoAd into InnerTube player requests
    // -------------------------------------------------------------------------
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

    // -------------------------------------------------------------------------
    // 3. Prune ad objects from common YouTube response keys
    // -------------------------------------------------------------------------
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

    // -------------------------------------------------------------------------
    // 4. Intercept fetch and XHR for InnerTube endpoints
    // -------------------------------------------------------------------------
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

    // -------------------------------------------------------------------------
    // 5. Hide any ad DOM elements and suppress popups
    // -------------------------------------------------------------------------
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

---
name: "browser-examiner"
description: "Opens Chrome DevTools MCP to inspect built pages, check console/network errors, and verify browser behavior. Invoke only when Dan explicitly asks to examine in browser."
---

# Browser Examiner

## Purpose

Use Chrome DevTools MCP tools to inspect what the agent built in a real browser, including:

- loading a page
- checking console errors
- checking failed network requests
- taking screenshots or DOM snapshots
- interacting with the page to reproduce issues

This skill is for browser examination only. It should not be invoked unless Dan explicitly asks to examine, inspect, or debug in the browser.

## Trigger Rule

Invoke this skill only when Dan explicitly says things like:

- "examine in browser"
- "check this in Chrome"
- "open DevTools"
- "inspect this page in browser"
- "check console errors"

Do not invoke this skill for normal static HTML edits, code-only reviews, or speculative browser checks.

## Tooling

This repo uses the `mcp_Chrome_DevTools_MCP` server already available in Trae.

Useful MCP tools include:

- `new_page`
- `navigate_page`
- `list_pages`
- `resize_page`
- `emulate`
- `take_snapshot`
- `take_screenshot`
- `list_console_messages`
- `get_console_message`
- `list_network_requests`
- `get_network_request`
- `evaluate_script`
- `click`
- `fill`
- `wait_for`

## Mandatory MCP Safety

Before calling any MCP browser tool:

1. Read the MCP tool schema from the local MCP descriptor folder.
2. Confirm the exact argument names.
3. Then call the tool via `run_mcp`.

Do not guess tool arguments from memory.

## Standard Workflow

1. Read the relevant MCP tool descriptors first.
2. Open a new page or select an existing page.
3. Default to a phone-like viewport unless Dan explicitly asks for desktop.
4. Navigate to the target local or remote URL.
5. Wait for the page to settle.
6. Inspect:
   - console messages
   - network failures
   - visible rendering
   - interaction behavior
7. Report concrete findings with browser evidence.

## Mobile Viewport Default

When Dan asks to examine in browser, assume the page should be checked in a phone-sized viewport unless he says otherwise.

Preferred default:

- width: `390`
- height: `844`

This approximates a modern phone in portrait orientation and is a good default for checking narrow-screen layout behavior.

If the MCP tool supports device emulation, prefer that.
If not, use viewport resizing to approximately `390x844`.

Only switch to desktop-sized inspection if Dan explicitly asks for desktop, wide-screen, tablet, or responsive comparison.

## Common Tasks

### Check console errors

- Set phone-like viewport first
- Open page
- Wait for load
- Use `list_console_messages`
- Drill into specific items with `get_console_message`

### Check broken assets or requests

- Set phone-like viewport first
- Open page
- Wait for load
- Use `list_network_requests`
- Inspect failures with `get_network_request`

### Verify layout or rendering

- Set phone-like viewport first
- Open page
- Keep portrait mobile sizing unless Dan asks for another size
- Use `take_snapshot` or `take_screenshot`

### Reproduce UI issues

- Set phone-like viewport first
- Navigate
- Click / fill / press keys
- Watch console and network panels during the interaction

## Output Expectations

When using this skill, report:

- what URL was inspected
- what viewport or device size was used
- whether the page loaded correctly
- console errors, if any
- failed network requests, if any
- visible rendering issues, if any
- exact reproduction steps when applicable

Keep findings concrete and browser-based.

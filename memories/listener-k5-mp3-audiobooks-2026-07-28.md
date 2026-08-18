# Listeneer K5 MP3 Audiobook Manager — Session Memory

**Date:** 2026-07-28
**Session focus:** Downloaded 4 audiobooks, uploaded to K5 device, created skill/workflow/scripts, fixed encoding bugs, discovered MTP storage disappearing pitfall

---

## What Was Done

### 1. Downloaded 4 Audiobooks from archive.org
Downloaded 45 MP3 files (128kbps) across 4 books via `download_4books_direct.ps1`:

| Book | Author | Chapters | Size |
|------|--------|----------|------|
| Nine Unlikely Tales for Children | E. Nesbit | 2 | ~61MB |
| Wonderful Adventures of Nils | Selma Lagerlof | 32 | ~400MB |
| Rootabaga Stories | Carl Sandburg | 8 | ~177MB |
| Frog Prince and Other Tales | Anonymous | 3 | ~17MB |

Source: loyalbooks.com URLs -> archive.org individual 128kbps MP3 files (NOT the pre-made zips which are 64kbps).

### 2. Copied All 4 Books to Listeneer K5 Device
Used `Copy-To-Device.ps1` for each book folder via MTP (COM Shell.Application). All 45 files copied successfully. Plus Black Beauty from the previous session = 5 audiobooks total on device.

### 3. Fixed PowerShell 5 Encoding Bugs
All 3 scripts (Check-Device.ps1, Copy-To-Device.ps1, Delete-SystemFolder.ps1) had Chinese characters (`手机存储`) that PS5 corrupted to mojibake. Fixed by replacing literal Chinese with Unicode escapes:
```powershell
$PhoneStorageName = [char]0x624B + [char]0x673A + [char]0x5B58 + [char]0x50A8
```
Also replaced em-dashes with regular hyphens in Delete-SystemFolder.ps1.

### 4. Created Exploration Scripts
- `Explore-Device.ps1` - Lists all contents 2 levels deep
- `Deep-Explore.ps1` - Full device audit, checks all possible storage names

### 5. Discovered Pitfall: Deleting system Folder Causes MTP Storage to Disappear
After running `Delete-SystemFolder.ps1`, the `手机存储` (Phone Storage) disappeared from MTP. Windows only showed a `Storage` entry with the 7 pre-loaded .lis folders. All copied MP3 folders (Black Beauty, etc.) appeared missing. File Explorer showed no free space.

**Root cause:** Deleting the system folder while device is connected via USB causes the Android MTP layer to lose track of internal storage.

**Fix:** Full power cycle (hold power button OFF, wait 10s, power ON, reconnect USB). A simple USB disconnect/reconnect does NOT fix it.

### 6. Updated Skill, Workflow, README, and Scripts with 6 Pitfalls
Added comprehensive "Known Pitfalls & Pre-empted Fixes" section to SKILL.md:
1. PS5 corrupts Chinese chars in .ps1 files -> Use Unicode escapes
2. Em-dashes/non-ASCII break PS5 parsing -> ASCII-only in scripts
3. archive.org search returns 0 results -> Use mediatype:audio, not collection:librivox; strip author from slug
4. Downloads timeout mid-script -> Re-run (skips files >100KB)
5. 64kbps files play silently -> Always download 128kbps individual files, not zips
6. Deleting system folder causes MTP storage to disappear -> Full power cycle required

Also added:
- Free audiobook download sites table to README.md and WORKFLOW.md
- Troubleshooting quick reference table to WORKFLOW.md (9 rows)
- CRITICAL warning in Delete-SystemFolder.ps1 script output
- Updated flowchart in WORKFLOW.md with full power cycle steps

---

## Files Created/Modified

### Created:
- `listener-K5/scripts/download_4books_direct.ps1` - Direct download script with hardcoded archive.org IDs
- `listener-K5/scripts/Explore-Device.ps1` - 2-level deep device content lister
- `listener-K5/scripts/Deep-Explore.ps1` - Full device audit with storage name detection

### Modified:
- `listener-K5/scripts/Check-Device.ps1` - Unicode escapes for Chinese chars
- `listener-K5/scripts/Copy-To-Device.ps1` - Unicode escapes for Chinese chars
- `listener-K5/scripts/Delete-SystemFolder.ps1` - Unicode escapes + CRITICAL power cycle warning
- `.trae/skills/listener-k5-mp3/SKILL.md` - Added 6 pitfalls, updated MTP notes, added critical warning
- `listener-K5/WORKFLOW.md` - Added sites table, updated flowchart step 7, added troubleshooting table
- `listener-K5/README.md` - Added sites table, updated step 7 with power cycle instructions

---

## Key Decisions

1. **Use Unicode escapes, not UTF-8 BOM** - PS5 on this system reads .ps1 files as Windows-1252. Rather than relying on BOM (which some editors strip), use `[char]0x624B` escapes. More robust across all encoding scenarios.

2. **Hardcoded archive.org IDs over search** - The `Download-Audiobook.ps1` search query (collection:librivox + full slug as title) is too restrictive. For future batch downloads, manually find IDs and create a direct download script.

3. **Full power cycle, not USB reconnect** - After deleting system folder, the device must be fully powered off and on. USB reconnect alone doesn't refresh the MTP storage view.

---

## Current State of Device

As of end of session (after power cycle recovery):
- `手机存储` is back and accessible via MTP
- All 5 audiobook folders present: Black Beauty, nine-unlikely-tales, wonderful-adventures-of-nils, rootabaga-stories, frog-prince-and-other-tales
- `system` folder rebuilt by device on boot
- Original pre-loaded content (狮子老爸西游记 .lis files) intact
- All 22 folders, 7 files at root level

---

## Lessons Learned

1. **PS5 encoding is the #1 script killer** - Always check for non-ASCII characters in .ps1 files before running. Use `Select-String -Pattern '[^\x00-\x7F]'` to find them.

2. **Deleting system folder is risky** - Only do it as a last resort. The device usually finds new files on its own after a simple reboot. The system folder deletion can cause MTP to lose the storage entirely.

3. **archive.org search is unreliable** - The API search with collection:librivox returns 0 results for many books. Manual ID lookup is more reliable.

4. **Downloads need patience** - archive.org connections drop frequently. The skip-existing-files design in download scripts is essential. Expect 2-4 re-runs for 30+ chapter books.

5. **128kbps is mandatory** - The K5 will not play 64kbps files. Always verify bitrate before copying to device.

---

## Next Steps / Unresolved

- **Verify audiobook playback on device** - Dan needs to test that all 5 books play correctly on the K5
- **Consider organizing books into subfolders** - Currently all at root level. Could group under an "Audiobooks" folder for cleaner navigation
- **Download-Audiobook.ps1 search fix** - The general-purpose download script still has the broken search query. Should fix it with mediatype:audio and author stripping for future single-book downloads
- **Storage space** - ~870MB of MP3s on the device. Monitor free space before adding more books

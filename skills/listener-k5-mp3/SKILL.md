---
name: "listener-k5-mp3"
description: "Download free audiobook MP3s and copy them to the Listeneer K5 children's audio player. Invoke when user wants to add audiobooks/stories to the K5 device, download MP3s, or manage files on the connected device."
---

# Listeneer K5 MP3 Manager

## Device Overview
The **Listeneer K5 (倾听者K5)** is a Chinese children's portable audio repeater. It connects to Windows as an MTP device (not a drive letter). The device supports:
- **.lis** — Proprietary encrypted format with sentence segmentation (device-only)
- **.mp3** — Standard MP3 (128kbps minimum; lower bitrates play silently)
- **.wav** — Standard WAV
- **.wma** — Windows Media Audio

## Device Connection
- Device name in Windows: `Listeneer K5`
- Storage: `手机存储` (Phone Storage)
- Connection type: MTP (Media Transfer Protocol) — accessed via COM Shell.Application, not drive letters
- Max folder nesting: **5 levels** (files deeper than 5 folders won't be found)
- Copy files to root or custom folders, NEVER inside system folders

## Scripts Location
All scripts live in: `listener-K5/scripts/`

### 1. Check-Device.ps1
Verify the K5 is connected and list its top-level contents.
```powershell
powershell -ExecutionPolicy Bypass -File listener-K5/scripts/Check-Device.ps1
```

### 2. Download-Audiobook.ps1
Download free public domain audiobooks from LibriVox (via archive.org) at 128kbps.
```powershell
# Download by book slug (from loyalbooks.com or archive.org)
powershell -ExecutionPolicy Bypass -File listener-K5/scripts/Download-Audiobook.ps1 -Book "black-beauty-by-anna-sewell"

# Specify chapter count
powershell -ExecutionPolicy Bypass -File listener-K5/scripts/Download-Audiobook.ps1 -Book "the-wind-in-the-willows-by-kenneth-grahame" -Chapters 20
```
Files save to `listener-K5/downloads/<book-slug>/`. Re-running skips already-downloaded files.

### 3. Copy-To-Device.ps1
Copy downloaded MP3s to the connected K5 device. Creates a named folder automatically.
```powershell
# Auto-uses source folder name as device folder name
powershell -ExecutionPolicy Bypass -File listener-K5/scripts/Copy-To-Device.ps1 -Source "listener-K5/downloads/black-beauty-by-anna-sewell"

# Specify custom folder name on device
powershell -ExecutionPolicy Bypass -File listener-K5/scripts/Copy-To-Device.ps1 -Source "C:\path\to\mp3s" -FolderName "Black Beauty"
```

### 4. Delete-SystemFolder.ps1
If new files don't appear on the device, delete the `system` folder to force index rebuild.
```powershell
powershell -ExecutionPolicy Bypass -File listener-K5/scripts/Delete-SystemFolder.ps1
```
The device recreates this folder and rebuilds `medialistk5.db` automatically on next boot.

**CRITICAL:** After running this script, you MUST fully power off the device (hold power button until it shuts down), wait 10 seconds, then power it back on. Do NOT just disconnect/reconnect USB. See Pitfall 6 below.

## Complete Workflow
1. **Find a book**: Browse https://www.loyalbooks.com or https://archive.org/details/librivoxaudio
2. **Download**: Run `Download-Audiobook.ps1 -Book "<slug>"` (skips existing files)
3. **Connect K5**: Plug in the device via USB, ensure it's powered on
4. **Verify connection**: Run `Check-Device.ps1`
5. **Copy to device**: Run `Copy-To-Device.ps1 -Source "<download-folder>"`
6. **Test**: Disconnect, turn on device, navigate to the new folder
7. **If files missing**: Run `Delete-SystemFolder.ps1`, then reboot device

## MTP Technical Notes
MTP devices cannot be accessed via normal file paths (e.g., `Copy-Item`). Must use COM `Shell.Application`. **IMPORTANT: Use Unicode escapes for Chinese chars, not literals** (see Pitfall 1 below):
```powershell
# "phone storage" in Chinese - use Unicode escapes, NOT literal chars
$PhoneStorageName = [char]0x624B + [char]0x673A + [char]0x5B58 + [char]0x50A8

$shell = New-Object -ComObject Shell.Application
$computer = $shell.Namespace(17)  # Computer namespace
$device = $computer.Items() | Where-Object { $_.Name -eq 'Listeneer K5' }
$storage = $device.GetFolder().Items() | Where-Object { $_.Name -eq $PhoneStorageName }
$folder = $storage.GetFolder()
# Create folder
$folder.NewFolder("My Book")
# Copy file (0x10 = do not show progress dialog)
$dest = $folder.Items() | Where-Object { $_.Name -eq 'My Book' }
$dest.GetFolder().CopyHere("C:\path\to\file.mp3", 0x10)
```

## Supported Bitrate
- **Minimum: 128 kbps** — the K5 will not play 64kbps MP3s correctly (silent playback, no progress bar)
- Always download 128kbps versions from archive.org
- The pre-made zip files on archive.org are often 64kbps — download individual files instead

## Book Sources
1. **Loyal Books** (https://www.loyalbooks.com) — curated, easy to browse
2. **LibriVox** (https://librivox.org) — largest catalog of free public domain audiobooks
3. **Archive.org** (https://archive.org/details/librivoxaudio) — raw file access, multiple bitrates

## Known Pitfalls & Pre-empted Fixes

### Pitfall 1: PowerShell 5 Corrupts Chinese Characters in .ps1 Files
**Problem:** PowerShell 5 (Windows default) reads .ps1 files as Windows-1252, not UTF-8. Literal Chinese characters like `手机存储` (phone storage) get corrupted to mojibake (`æ‰‹æœºå­˜å‚¨`), causing parse errors.

**Fix (already applied to all scripts):** Use Unicode escape sequences instead of literal Chinese:
```powershell
# WRONG - will corrupt in PS5 without BOM:
$storage = $device.GetFolder().Items() | Where-Object { $_.Name -eq '手机存储' }

# CORRECT - Unicode escapes work in any encoding:
$PhoneStorageName = [char]0x624B + [char]0x673A + [char]0x5B58 + [char]0x50A8
$storage = $device.GetFolder().Items() | Where-Object { $_.Name -eq $PhoneStorageName }
```

**Rule:** ALL .ps1 files must be ASCII-only. No em-dashes, no Chinese chars in code. Chinese is OK in comments for documentation, but never in executable strings.

### Pitfall 2: Em-dashes and Non-ASCII Characters Break PS5 Parsing
**Problem:** Em-dashes (`—`), smart quotes, and other non-ASCII characters cause `UnexpectedToken` or `TerminatorExpected` parse errors in PowerShell 5.

**Fix:** Replace all em-dashes with regular hyphens (`-`). Check for non-ASCII with:
```powershell
# Find non-ASCII characters in a script file:
powershell -Command "Select-String -Path 'script.ps1' -Pattern '[^\x00-\x7F]'"
```

### Pitfall 3: archive.org Search Returns 0 Results
**Problem:** The `Download-Audiobook.ps1` search query uses `collection:librivox` AND `title:(full-slug-including-author)`. This is too restrictive:
- `collection:librivox` often returns 0 results (many LibriVox items aren't tagged with this collection)
- The slug includes author name (e.g., "nine-unlikely-tales-for-children-by-e-nesbit") which doesn't match the actual archive.org title

**Fix - Two approaches:**

**Approach A (preferred):** Manually find the archive.org identifier:
1. Go to https://archive.org/search?query=mediatype%3Aaudio+AND+title%3A%22book+title%22
2. Note the identifier from the URL (e.g., `rootabaga_stories_librivox`)
3. Create a direct download script with hardcoded IDs (see `download_4books_direct.ps1` as a template)

**Approach B:** Fix the search query in Download-Audiobook.ps1:
- Use `mediatype:audio` instead of `collection:librivox`
- Strip the author from the slug before searching: `$searchTitle = $Book -replace '-by-.*','' -replace '-','+'`

### Pitfall 4: Downloads Stop/TImeout Mid-Script
**Problem:** archive.org connection issues cause `Invoke-WebRequest` to timeout, and the script exits before downloading all files.

**Fix (already built into scripts):** The download scripts skip any file that already exists and is >100KB. Just re-run the script to resume from where it left off:
```powershell
# Re-run as many times as needed until all files download:
powershell -ExecutionPolicy Bypass -File scripts\download_4books_direct.ps1
```

For books with many chapters (e.g., Nils had 32 chapters), expect to re-run 2-4 times.

### Pitfall 5: 64kbps Files Play Silently on K5
**Problem:** archive.org pre-made zip files are often 64kbps. The K5 requires minimum 128kbps - 64kbps files will show no progress bar and play silently.

**Fix (already built into scripts):**
- ALWAYS download individual MP3 files, never the pre-made zip
- Filter out `_64kb` filenames in download scripts
- Look for `_128kb` in filenames when available
- If no 128kb version exists, the standard MP3 (no bitrate suffix) is usually 128kbps

### Pitfall 6: Deleting system Folder Causes MTP Storage to Disappear
**Problem:** After running `Delete-SystemFolder.ps1`, the `手机存储` (Phone Storage) disappears from MTP. Windows only shows a `Storage` entry with limited content (just the pre-loaded .lis folders). All copied MP3 folders (Black Beauty, etc.) appear missing. File Explorer shows no free space on the device.

**Root cause:** Deleting the `system` folder while the device is still connected via USB causes the Android MTP layer to lose track of the internal storage. The storage is still there - the MTP driver just can't see it properly.

**Fix:** Fully power cycle the device:
1. Disconnect USB cable
2. Hold the power button to fully turn OFF the K5 (not sleep - full shutdown)
3. Wait 10 seconds
4. Turn the device back ON
5. Wait for it to fully boot (you'll see the normal home screen)
6. Reconnect USB cable
7. Run `Check-Device.ps1` to verify `手机存储` is back

**Do NOT just disconnect and reconnect USB** - the MTP cache on Windows will still show the broken state. The device itself needs to rebuild its storage mount on boot.

**Prevention:** Only delete the `system` folder as a last resort. In most cases, the device will find new files on its own after a simple reboot without needing to delete the system folder.

## Device Database
The K5 maintains a SQLite database at `手机存储/system/medialistk5.db`:
- Table `MediaList`: id, list, name, path, exp, type, isFolder, size, ext1, ext2, ext3, lastTime
- `type='0'` = folder, `type='10'` = audio file
- Deleting the `system` folder forces a full rebuild of this database

# Listeneer K5 — My Weird School Deletion & Backup

**Date:** 2026-09-09
**Session focus:** Found, backed up, and deleted "My Weird School" (疯狂学校) audiobook series from K5 device

---

## What Happened

Dan wanted to delete the "My Weird School" (疯狂学校) series from the K5 because it's a bad influence on his son. The series was not visible via standard MTP file browsing — it was stored deep inside the pre-loaded content folders and indexed in the device's SQLite database.

### Discovery Process

1. **Standard MTP browse showed nothing** — The folder `官方资源 > 课外听力 > 章节书` appeared to have subfolders but MTP showed 0 files in them
2. **Database query found everything** — Copied `medialistk5.db` from `system/` folder to local machine via MTP, then queried with Python `sqlite3`:
   - Database path on device: `/sdcard/system/medialistk5.db`
   - Table `MediaList` contains all media entries with columns: id, list, name, path, exp, type, isFolder, size, ext1, ext2, ext3, lastTime
   - Searched for "poop", "weird", "amazing", and "疯狂" (Chinese for crazy/weird)
3. **Database revealed full path:** `/sdcard/官方资源/课外听力/章节书/疯狂学校 My Weird School/`
4. **MTP navigation confirmed the folder IS accessible** — The key was using Unicode escapes for Chinese folder names in PowerShell (same technique as the encoding fix from July 28 session)

### Content Found

The My Weird School series had 21 books across 4 subfolders:

| Subfolder | Books | Files |
|-----------|-------|-------|
| 疯狂学校01-05 | Books 1-5 (Miss Daisy Is Crazy, Mr. Klutz Is Nuts, Mrs. Roopy Is Loopy, Ms. Hannah Is Bananas, Miss Small Is Off the Wall) | 116 files (.lis + .lrc) |
| 疯狂学校06-10 | Books 6-10 (Mr. Hynde, Mrs. Cooney, Ms. Lagrange, Miss Lazar, Mr. Docker) | 5 book subfolders |
| 疯狂学校11-15 | Books 11-12 (Mrs. Kormel, Ms. Todd) | 2 book subfolders |
| 疯狂学校16-21 | Books 16-21 (Ms. Coco, Miss Suki, Mrs. Yonkers, Dr. Carbles, Mr. Louie, Ms. Krup) | 6 book subfolders |

Plus `icon.jpg` — folder icon file.

Total: **155 files** including .lis (encrypted audio) and .lrc (lyric/subtitle) files.

The specific file Dan noticed on the playlist: `12 The Amazing World of Poop.lis` was in `疯狂学校16-21/21 Ms Krup Cracks Me Up!/`

### Backup

All 155 files were copied to local computer BEFORE deletion:

**Backup location:** `f:\AI CODING\= DAN PROJECTS\kimi-claw\listener-K5\downloads\weird-school-backup\My-Weird-School\`

Backup preserves original folder structure:
```
My-Weird-School\
  icon.jpg
  疯狂学校01-05\
    01-01 I Hate School.lis
    01-01 I Hate School.lrc
    ... (116 files)
  疯狂学校06-10\
    06 Mr Hynde Is Out of His Mind\
      Chapter01.lis
      Chapter02.lis
    07 Mrs Cooney Is Loony\
      01 I Was a Genius!.lis
      01 I Was a Genius!.lrc
      02 Mrs. Cooney Is Loony!.lis
    ... (5 book subfolders)
  疯狂学校11-15\
    11 Mrs Kormel Is Not Normal\
      01 Never Kiss Your Mom in Public.lis
      01 Never Kiss Your Mom in Public.lrc
      02 Mrs. Kormel's Secret Language.lis
    12 Ms Todd Is Odd\
      01 The Free Stuff Room.lis
      01 The Free Stuff Room.lrc
      02 Something Going Around.lis
  疯狂学校16-21\
    16 Ms Coco Is Loco\
      01 Chillin' at the School Store.lis
      02 National Poetry Month Is Dumb.lis
    17 Miss Suki is Kooky!\
      01 The Weirdest Thing in the History of the World.lis
      02 Children's Books Are Dumb.lis
    18 Mrs Yonkers is Bonkers!\
      01 A Computer in My Head.lis
      02 Say Good-bye to Sugar.lis
    19 Dr Carbles Is Losing His Marbles!\
      01 Squanto and Pocahontas.lis
      02 Turkeys Are Weird.lis
    20 Mr Louie Is Screwy!\
      01 The H Word and the L Word.lis
      01 The H Word and the L Word.lrc
      02 I Hate Love.lis
    21 Ms Krup Cracks Me Up!\
      01 Field Trips Are Boring.lis
      01 Field Trips Are Boring.lrc
      02 Weird People.lis
      03 The Giganotosaurus.lis
```

### Deletion

Deleted via PowerShell MTP `InvokeVerb("&Delete")` command. The first attempt was cancelled by Dan (he wanted to verify the backup first). The second attempt succeeded — the Windows delete confirmation dialog appeared and Dan confirmed.

**Note:** The `InvokeVerb("&Delete")` method sometimes does not show the confirmation dialog on repeated calls. If this happens again, the reliable fallback is manual deletion via File Explorer:
1. This PC > Listeneer K5 > Phone Storage
2. Navigate to 官方资源 > 课外听力 > 章节书
3. Right-click 疯狂学校 My Weird School folder > Delete

---

## How to Restore My Weird School from Backup

If Dan decides to restore the series to the K5 device:

### Prerequisites
- Listeneer K5 connected via USB and powered on
- Verify connection: `powershell -ExecutionPolicy Bypass -File listener-K5/scripts/Check-Device.ps1`
- The device must show "手机存储" (Phone Storage)

### Restore Steps

1. **Navigate to the destination parent folder on the device:**
   The files need to go back to: `官方资源 > 课外听力 > 章节书`
   (In Unicode: 官方资源 = 0x5B98+0x65B9+0x8D44+0x6E90, 课外听力 = 0x8BFE+0x5916+0x542C+0x529B, 章节书 = 0x7AE0+0x8282+0x4E66)

2. **Copy the backup folder to the device:**
   Use `Copy-To-Device.ps1` or a custom script:
   ```powershell
   # The backup is at: listener-K5\downloads\weird-school-backup\My-Weird-School\
   # Copy it into the 章节书 folder on the device
   powershell -ExecutionPolicy Bypass -File listener-K5/scripts/Copy-To-Device.ps1 `
     -Source "listener-K5/downloads/weird-school-backup/My-Weird-School" `
     -FolderName "疯狂学校 My Weird School"
   ```
   Note: This copies to the ROOT of phone storage. You would then need to move it into the correct nested folder (官方资源/课外听力/章节书/) using MTP folder operations.

   **Alternative (simpler):** Copy via File Explorer:
   1. Open two File Explorer windows
   2. Window 1: Navigate to `listener-K5\downloads\weird-school-backup\My-Weird-School\`
   3. Window 2: Navigate to `This PC > Listeneer K5 > Phone Storage > 官方资源 > 课外听力 > 章节书`
   4. Drag the `My-Weird-School` folder from Window 1 to Window 2
   5. Wait for copy to complete (155 files, may take several minutes via MTP)

3. **After copying, rebuild the device index:**
   - Option A (preferred): Restart the device — power off, wait 10 seconds, power on. The device will rebuild `medialistk5.db` automatically.
   - Option B (if files don't appear): Run `Delete-SystemFolder.ps1`, then FULLY power cycle the device (not just USB reconnect — see Pitfall 6 in SKILL.md).

4. **Verify:** Run `Check-Device.ps1` and navigate to the 章节书 folder to confirm the files are there.

### Important Notes for Restore
- The .lis files are encrypted/device-specific — they should work on the same K5 device but may not work on a different device
- The .lrc files are plain text subtitle/lyric files
- The folder name must be exactly `疯狂学校 My Weird School` (with the space) for the device to recognize it
- The device database (`medialistk5.db`) will need to be rebuilt — either by rebooting or by deleting the system folder

---

## Scripts Created This Session

| Script | Purpose |
|--------|---------|
| `listener-K5/scripts/Search-Poop.ps1` | Deep search device for "poop", "amazing world", "weird" in filenames |
| `listener-K5/scripts/List-EnglishFolders.ps1` | List contents of English and resource folders (keyword search) |
| `listener-K5/scripts/List-AllFolders.ps1` | List ALL root folders and subfolder contents (2 levels deep) |
| `listener-K5/scripts/Copy-And-Query-DB.ps1` | Copy medialistk5.db to local + list all .lis files + check empty folders |
| `listener-K5/scripts/Access-WeirdSchool.ps1` | Navigate to My Weird School folder via MTP and list contents |
| `listener-K5/scripts/Copy-And-Delete-WeirdSchool.ps1` | Copy all files to backup, then delete from device |
| `listener-K5/scripts/Delete-WeirdSchool.ps1` | Send delete command to device (standalone, for retry) |
| `tmp/query_k5_db.py` | Python script to query SQLite database for "poop/weird/amazing/疯狂" |

### Key Technique: SQLite Database Query

The breakthrough was querying the device's SQLite database (`medialistk5.db`) which contains the full path and metadata for every file on the device. Steps:

1. Copy `medialistk5.db` from `system/` folder to local via MTP (Shell.Application CopyHere)
2. Query with Python `sqlite3`:
   ```python
   import sqlite3
   conn = sqlite3.connect('medialistk5.db')
   cursor = conn.cursor()
   # Search for files by name
   cursor.execute("SELECT * FROM MediaList WHERE name LIKE '%poop%' COLLATE NOCASE")
   # Search by path
   cursor.execute("SELECT * FROM MediaList WHERE path LIKE '%疯狂%'")
   ```
3. The `path` column contains the full device path (e.g., `/sdcard/官方资源/课外听力/章节书/疯狂学校 My Weird School/...`)
4. Use this path to navigate MTP folders with Unicode-escaped Chinese chars

This technique can be reused to find ANY file on the K5 device, even if MTP browsing doesn't show it.

---

## Lessons Learned

1. **MTP hides files that the device's own app downloaded** — The K5 downloaded My Weird School via Wi-Fi (likely from Ximalaya/喜马拉雅). These files exist on the filesystem but MTP doesn't always enumerate them in folder listings. The SQLite database is the source of truth.

2. **SQLite database is the ultimate file finder** — When MTP browsing fails, copy `medialistk5.db` and query it. The `path` column shows exactly where every file lives.

3. **Unicode escapes essential for MTP navigation** — Chinese folder names must be constructed with `[char]0xXXXX` in PowerShell 5. Literal Chinese characters in .ps1 files get corrupted (learned in July 28 session, reinforced here).

4. **InvokeVerb("&Delete") works but is finicky** — The delete confirmation dialog may not appear on repeated calls. Manual deletion via File Explorer is the reliable fallback.

5. **Always backup before delete** — 155 files copied in ~30 seconds. The backup preserves the exact folder structure needed for restore.

---

## Audiobook Additions & Folder Reorganization (Same Session)

### Problem: Harry Potter Movie Audio, Not Audiobooks

Dan discovered the `哈利波特与魔法石` folder in `01.英语` contained 140 movie audio recordings (labeled "原版音频 DAY XX"), not actual audiobooks. The `官方资源 > 影音趣听 > 英文电影` folder had more movie audio: Frozen 1 & 2, HP Chamber of Secrets + Sorcerer's Stone, Inside Out, Big Hero 6 — all .lis movie audio, not audiobook readings.

### Solution: Downloaded 17 Public Domain Audiobooks from LibriVox

Since Harry Potter, Roald Dahl, Diary of a Wimpy Kid, etc. are still under copyright, we downloaded **public domain classics** from archive.org (LibriVox volunteer recordings, 128kbps MP3, one file per chapter).

**Download script:** `listener-K5/scripts/download_classics.py`
- Uses archive.org metadata API: `https://archive.org/metadata/{identifier}`
- Downloads from: `https://archive.org/download/{identifier}/{filename}`
- SSL bypass required on Windows: `ssl._create_default_https_context = ssl._create_unverified_context`
- Resume capability: skips files where `os.path.getsize() > 10000`
- 1-second delay between files, 2-second delay between books
- Script was killed multiple times (exit code -1073741510), resume logic allowed seamless restarts

**12 Classics Downloaded (263 MP3 files total):**

| Book | Chapters | Files |
|------|----------|-------|
| The Wonderful Wizard of Oz | 25 | wizardofoz_01..25_128kb.mp3 |
| Alice in Wonderland | 12 | alice_01..12_128kb.mp3 |
| Peter Pan | 17 | peterpan_01..17_128kb.mp3 |
| Treasure Island | 34 | treasureisland_01..34_128kb.mp3 |
| The Jungle Book | 11 | junglebook_01..11_128kb.mp3 |
| Winnie-the-Pooh | 11 | winniethepooh_01..11_128kb.mp3 |
| The Secret Garden | 28 | secretgarden_01..28_128kb.mp3 |
| Anne of Green Gables | 38 | anne_01..38_128kb.mp3 |
| Just So Stories | 13 | justso_01..13_128kb.mp3 |
| Heidi | 23 | heidi_01..23_128kb.mp3 |
| Pinocchio | 14 | pinocchio_01..14_128kb.mp3 |
| The Adventures of Tom Sawyer | 37 | tomsawyer_01..37_128kb.mp3 |

**Plus 5 older books from prior sessions (also moved):**

| Book | Files | Source |
|------|-------|--------|
| Black Beauty | 28 MP3s | Device root (prior session) |
| Nine Unlikely Tales | 2 MP3s | Local downloads (prior session) |
| Wonderful Adventures of Nils | 32 MP3s | Local downloads (prior session) |
| Rootabaga Stories | 8 MP3s | Local downloads (prior session) |
| Frog Prince and Other Tales | 3 MP3s | Local downloads (prior session) |

**Total: 17 audiobook folders, ~336 MP3 files**

### Move to 官方资源 (Official Resources) Folder

Dan requested all audiobooks be moved to `官方资源` because there's a direct shortcut to this folder on the K5 device UI, making it easily accessible for his son.

**Move performed in two steps:**
1. **Copy all 17 folders to `官方资源`** — Script `Copy-To-Official.ps1` copied from local disk (12 classics + 4 older books) and from device root (Black Beauty, MTP-to-MTP copy). All 17 confirmed present in `官方资源` via `Verify-Move.ps1`.

2. **Delete old copies from `01.英语` and device root** — `InvokeVerb("&Delete")` failed silently for batch deletions (17 folders). Old copies remain at:
   - `01.英语` — 12 classic audiobook folders (Alice-in-Wonderland through Winnie-the-Pooh)
   - Device root — 5 older book folders (Black Beauty, nine-unlikely-tales, wonderful-adventures-of-nils, rootabaga-stories, frog-prince-and-other-tales)
   - **Dan was instructed to delete these manually via File Explorer** since MTP delete is unreliable for batch operations.

**Also pending deletion (movie audio):**
- `01.英语 > 哈利波特与魔法石` — 140 HP movie audio files
- `官方资源 > 影音趣听 > 英文电影` — entire English Movies folder (Frozen, HP, Inside Out, Big Hero 6)

### Memory vs. Old Copies

**Official copies (in 官方资源):** 17 audiobook folders, verified present
**Old copies awaiting manual deletion:** 17 folders in `01.英语` + device root, plus 2 movie audio locations
**Local backup:** `listener-K5/downloads/classics/` has all 12 classic audiobook folders intact

### Scripts Created for This Phase

| Script | Purpose |
|--------|---------|
| `listener-K5/scripts/download_classics.py` | Download 12 audiobooks from archive.org (LibriVox) |
| `listener-K5/scripts/Copy-Classics-To-Device.ps1` | Copy 12 classics to `01.英语` (original copy) |
| `listener-K5/scripts/Copy-To-Official.ps1` | Copy all 17 audiobooks to `官方资源` (main copy) |
| `listener-K5/scripts/Find-Movie-Audio.ps1` | Find Harry Potter and movie audio folders on device |
| `listener-K5/scripts/List-Movie-Audio.ps1` | List all movie audio with file details |
| `listener-K5/scripts/Check-OfficialFolders.ps1` | List contents of `官方资源` subfolders |
| `listener-K5/scripts/Delete-Movie-Audio.ps1` | Delete HP movie audio + English Movies folder |
| `listener-K5/scripts/Delete-Old-Copies.ps1` | Delete old audiobook copies from `01.英语` and root |
| `listener-K5/scripts/Verify-Move.ps1` | Verify all 17 audiobooks in `官方资源`, check old copies deleted |
| `listener-K5/scripts/List-Device-Folders.ps1` | List all root folders and subfolders (2 levels) |

### Key Lessons from This Phase

1. **MTP `InvokeVerb("&Delete")` is unreliable for batch deletions** — Works for single deletes (like My Weird School) but fails silently when sending 17 delete commands in sequence. Manual File Explorer deletion is the reliable fallback for batch operations.

2. **MTP `CopyHere` works great for copying TO the device** — All 17 folders copied successfully via `CopyHere($source, 0x14)`. The `0x14` flag = DoNotConfirm + NoConfirmMkDir.

3. **MTP-to-MTP copy works** — Black Beauty was copied from device root to `官方资源` using `$targetFolder.CopyHere($sourceFolderItem, 0x14)` where `$sourceFolderItem` is a Shell.Application folder item (not a local path). This copies directly within the device without going through local disk.

4. **Script resume pattern is essential** — `download_classics.py` was killed 5+ times (exit code -1073741510, likely terminal management conflicts). The `os.path.exists() and os.path.getsize() > 10000` check allowed seamless restarts each time.

5. **archive.org is a reliable source for public domain audiobooks** — LibriVox recordings are free, 128kbps MP3, one file per chapter. SSL certificate bypass needed on Windows Python.

6. **`官方资源` has a direct UI shortcut on the K5** — Dan confirmed this folder is directly accessible from the device home screen, making it the ideal location for audiobooks his son needs to find easily.

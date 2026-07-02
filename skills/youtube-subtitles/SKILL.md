---
name: "youtube-subtitles"
description: "Extracts YouTube/video subtitles with the repo-local yt-dlp setup. Invoke when a user wants transcripts, captions, or subtitle files from videos or channels."
---

# YouTube Subtitles

## Purpose

Use the repo-local `yt-dlp` installation to list available subtitles or download subtitle files for research workflows.

This skill is for subtitle extraction first, not full media archiving.

## When To Use

- When a user wants subtitles or transcripts from a YouTube video.
- When a user wants to inspect whether captions exist before researching a channel.
- When a user wants caption files saved locally for later searching.

## What `yt-dlp` Is

`yt-dlp` is an open-source command-line tool for extracting video metadata, subtitles, and media from YouTube and many other sites.

In this repo, it is installed locally into `.venv` so agents do not need a global install.

## Local Setup

The local install lives in:

- `.venv`

Bootstrap from the repo root if needed:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip yt-dlp
```

## Canonical Entry Point

Use the committed wrapper:

```powershell
python scripts/yt_subtitles.py <url> --output-dir tmp/yt-subs
```

## Common Commands

### List available subtitles

```powershell
python scripts/yt_subtitles.py https://www.youtube.com/watch?v=VIDEO_ID --list-subs
```

### Download English auto-captions as `.srt`

```powershell
python scripts/yt_subtitles.py https://www.youtube.com/watch?v=VIDEO_ID `
  --output-dir tmp/yt-subs `
  --lang en-orig
```

### Download manual subtitles if they exist

```powershell
python scripts/yt_subtitles.py https://www.youtube.com/watch?v=VIDEO_ID `
  --output-dir tmp/yt-subs `
  --lang en `
  --manual-subs
```

## Notes

- The wrapper uses `--skip-download`, so it fetches subtitles without downloading the video.
- Some videos do not expose captions. If `--list-subs` shows nothing useful, do not invent transcript content.
- Auto-captions are often good enough for research, but they can contain recognition errors.

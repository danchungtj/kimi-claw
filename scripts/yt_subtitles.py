#!/usr/bin/env python3
"""
Extract subtitles from YouTube and similar video URLs using the repo-local yt-dlp install.

Usage:
    python scripts/yt_subtitles.py <url> --output-dir tmp/yt-subs
    python scripts/yt_subtitles.py <url1> <url2> --output-dir tmp/yt-subs --list-subs
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
VENV_PYTHON = REPO_ROOT / ".venv" / "Scripts" / "python.exe"


def log(message: str) -> None:
    print(f"[yt-subtitles] {message}", file=sys.stderr)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract subtitles with the repo-local yt-dlp installation."
    )
    parser.add_argument("urls", nargs="+", help="One or more video or playlist URLs")
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="Where subtitle files should be written. Required unless --list-subs is used.",
    )
    parser.add_argument(
        "--lang",
        default="en-orig",
        help="Subtitle language code(s) for yt-dlp --sub-langs (default: en-orig).",
    )
    parser.add_argument(
        "--format",
        default="srt",
        help="Subtitle format for yt-dlp --convert-subs (default: srt).",
    )
    parser.add_argument(
        "--list-subs",
        action="store_true",
        help="List available subtitles instead of downloading them.",
    )
    parser.add_argument(
        "--manual-subs",
        action="store_true",
        help="Prefer manual subtitles instead of auto-generated subtitles.",
    )
    return parser.parse_args()


def ensure_local_install() -> bool:
    if VENV_PYTHON.exists():
        return True
    log("Repo-local yt-dlp install was not found.")
    log("Bootstrap it from the repo root with:")
    log(r"  python -m venv .venv")
    log(r"  .\.venv\Scripts\python.exe -m pip install --upgrade pip yt-dlp")
    return False


def build_command(args: argparse.Namespace) -> list[str]:
    command = [str(VENV_PYTHON), "-m", "yt_dlp", "--no-update"]
    if args.list_subs:
        command.append("--list-subs")
    else:
        if args.output_dir is None:
            raise ValueError("--output-dir is required unless --list-subs is used.")

        args.output_dir.mkdir(parents=True, exist_ok=True)
        template = str(args.output_dir / "%(id)s.%(ext)s")
        command.extend(
            [
                "--skip-download",
                "--sub-langs",
                args.lang,
                "--convert-subs",
                args.format,
                "-o",
                template,
            ]
        )
        if args.manual_subs:
            command.append("--write-subs")
        else:
            command.append("--write-auto-subs")

    command.extend(args.urls)
    return command


def print_saved_files(output_dir: Path, extension: str) -> None:
    files = sorted(output_dir.glob(f"*.{extension}"))
    if not files:
        log(f"No .{extension} files were written.")
        return
    for path in files:
        print(path)


def main() -> int:
    args = parse_args()

    if not ensure_local_install():
        return 1

    try:
        command = build_command(args)
    except ValueError as exc:
        log(str(exc))
        return 1

    result = subprocess.run(command, text=True, capture_output=True)
    if result.stdout:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="", file=sys.stderr)

    if result.returncode != 0:
        log(f"yt-dlp exited with code {result.returncode}.")
        return result.returncode

    if not args.list_subs and args.output_dir is not None:
        print_saved_files(args.output_dir, args.format)

    return 0


if __name__ == "__main__":
    sys.exit(main())

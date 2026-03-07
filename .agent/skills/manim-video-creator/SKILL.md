

---
name: manim-video-creator
description: Creates animated videos using Manim (Mathematical Animation Engine). This skill is used for (1) explanatory videos and visualizations, (2) presentation videos, (3) logo animations, (4) infographics, (5) educational content, (6) 3D animations, and (7) visualizing algorithms and data structures. Supports 2D/3D scenes, LaTeX math expressions, graphs, TTS narration, BGM, etc.
---

# Manim Video Creator

Create animated videos with TTS narration and BGM using the Manim Community library.

---

## Mandatory Pre-Creation Hearing

**Important**: Before starting video creation, you must use the `AskUserQuestion` tool to confirm the following information.

### Hearing Items

```
Confirm the following using AskUserQuestion:

1. Video Type
   - Explanatory/Educational Video (Paper explanation, tutorial, etc.)
   - Presentation Video
   - Logo Animation
   - Infographic/Data Visualization
   - Algorithm/Code Visualization
   - Other

2. Creation Scope
   - Manim video only (no audio)
   - Manim video + Script
   - Full version (Manim + TTS narration + BGM)

3. Narration Voice (for Full version)
   - Japanese Female (ja-JP-NanamiNeural) - Recommended
   - Japanese Male (ja-JP-KeitaNeural)
   - English Female (en-US-JennyNeural)
   - English Male (en-US-GuyNeural)

4. BGM Type (for Full version)
   - Auto-generated (Ambient) - Royalty-free
   - No BGM
   - Add external BGM later

5. Platform/Aspect Ratio
   - YouTube (16:9, 1920x1080) - Recommended
   - YouTube Shorts/TikTok (9:16, 1080x1920)
   - Instagram Post (1:1, 1080x1080)
   - Custom
```

---

## Workflow Overview

### Stage 1: Manim Video Creation
1. Create the narration script first and measure the length of each segment.
2. Design the Manim scene timing based on calculations.
3. Create the scene script (explicitly state start/end times for each section in comments).
4. Preview rendering at low quality -> Check timing.
5. Final rendering at high quality.

### Stage 2: Audio Generation
1. Generate narration audio using edge-tts.
2. Place each segment with precise timestamps.

### Stage 3: Audio & Video Composition
1. Generate or prepare BGM.
2. Mix narration and BGM (Recommended BGM volume: -18dB).
3. Compose video and audio using ffmpeg.

---

## Important: Best Practices for Timing Synchronization

### Narration-First Design

To prevent mismatch between video and narration, **create the narration script first**, and design the video timing based on its length.

```python
# Step 1: Create narration script and measure length of each segment
NARRATIONS = [
    "First narration.",  # Measured result: 3.5 seconds
    "Second narration.",  # Measured result: 4.2 seconds
]

# Step 2: Design timing configuration
"""
Timing Configuration:
- Section 1: 0.0 - 4.0 seconds (Narration 1 + margin)
- Section 2: 4.0 - 9.0 seconds (Narration 2 + margin)
"""

# Step 3: Reflect in scene
class MyScene(Scene):
    """
    Timing Configuration (Narration Synced):
    - Section 1: 0.0 - 4.0 seconds
    - Section 2: 4.0 - 9.0 seconds
    """
    def construct(self):
        self.section1()  # 4 seconds
        self.section2()  # 5 seconds

    def section1(self):
        """Section 1: 0.0 - 4.0 seconds
        Narration (0.5s start, 3.5s): First narration.
        """
        # 0.0-1.5s: Display title
        self.play(Write(title), run_time=1.5)
        # 1.5-4.0s: Wait (wait for narration to finish)
        self.wait(2.5)
        # Total: 4.0 seconds
```

### Animation Time Calculation Formula

```python
# Basic formula
Wait Time = Narration End Time - Current Cumulative Animation Time

# Example: If narration ends at 8.5 seconds and current animation is at 6 seconds
self.wait(8.5 - 6.0)  # = Wait 2.5 seconds
```

### Scene Documentation Format

Please explicitly state the following information in comments for each section:

```python
def show_section(self):
    """Section Name: Start Time - End Time (Duration)
    Narration 1 (start sec, length): Text...
    Narration 2 (start sec, length): Text...
    """
    # Timestamp comments
    # 0.0-1.0s: Animation description
    self.play(...)
    # 1.0-3.0s: Wait
    self.wait(2)
    # Cumulative: 3.0 seconds
```

---

## Quick Start

### Project Setup
```bash
# Create project with uv
uv init --python 3.12 my-animation
cd my-animation
uv add manim

# For audio processing (Full version)
uv add edge-tts pydub

# Install system dependency packages
# macOS
brew install pkg-config cairo pango ffmpeg
brew install --cask mactex  # For LaTeX support

# Linux (Ubuntu/Debian)
# sudo apt-get install libcairo2-dev libpango1.0-dev ffmpeg texlive-full

# Windows
# 1. Install MiKTeX: https://miktex.org/download
# 2. Install FFmpeg: https://ffmpeg.org/download.html
# 3. Add paths to environment variables

# Verify installation
uv run manim checkhealth
```

### Basic Scene Structure
```python
from manim import *

# Japanese font settings
config.font = "Hiragino Sans"  # macOS
# config.font = "Noto Sans CJK JP"  # Linux
# config.font = "Yu Gothic"  # Windows

# Dark mode background (Recommended)
config.background_color = "#1a1a2e"

# Color palette
PRIMARY = "#4fc3f7"
SECONDARY = "#81c784"
ACCENT = "#ffb74d"
HIGHLIGHT = "#f06292"

class MyScene(Scene):
    def construct(self):
        title = Text("Title", font_size=48, color=PRIMARY)
        self.play(Write(title))
        self.wait(2)
```

### Rendering Commands
```bash
# Low quality preview (Fast) - For development/timing check
uv run manim -ql scene.py MyScene --disable_caching

# High quality - For final output
uv run manim -qh scene.py MyScene --disable_caching

# 4K quality
uv run manim -qk scene.py MyScene
```

---

## Scene Composition by Video Genre

### 1. Explainer/Educational Video (Paper explanation, etc.)

```python
class ExplainerScene(Scene):
    """
    Timing Configuration:
    - Title: 0-8s
    - Section 1: 8-25s
    - Section 2: 25-45s
    - Summary: 45-55s
    - Ending: 55-65s
    """
    def construct(self):
        self.show_title()
        self.show_section1()
        self.show_section2()
        self.show_summary()
        self.show_ending()

    def show_title(self):
        """Title: 0-8s
        Narration (0.5s, 7s): Title description...
        """
        title = Text("Title", font_size=72, color=PRIMARY, weight=BOLD)
        subtitle = Text("Subtitle", font_size=32, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.5)

        # 0.0-1.5s: Title
        self.play(Write(title), run_time=1.5)
        # 1.5-2.5s: Subtitle
        self.play(FadeIn(subtitle), run_time=1)
        # 2.5-7.0s: Wait
        self.wait(4.5)
        # 7.0-8.0s: Transition
        self.play(FadeOut(title), FadeOut(subtitle), run_time=1)

    def show_section1(self):
        """Section 1: 8-25s"""
        section_title = Text("Section 1", font_size=42, color=ACCENT)
        section_title.to_edge(UP, buff=0.5)
        self.play(Write(section_title), run_time=1)
        # ... Section content
        self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=1)

    def show_summary(self):
        """Summary section"""
        title = Text("Summary", font_size=42, color=ACCENT)
        title.to_edge(UP, buff=0.5)

        points = VGroup(
            Text("• Point 1", font_size=26),
            Text("• Point 2", font_size=26),
            Text("• Point 3", font_size=26),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        points.next_to(title, DOWN, buff=0.8)
        points.shift(LEFT * 2)

        self.play(Write(title))
        for point in points:
            self.play(FadeIn(point, shift=RIGHT * 0.3), run_time=0.8)
            self.wait(1.5)

    def show_ending(self):
        """Ending"""
        self.play(*[FadeOut(mob) for mob in self.mobjects])
        thanks = Text("Thank you for watching", font_size=32, color=GRAY)
        self.play(Write(thanks))
        self.wait(3)
```

### 2. Presentation Video

```python
class PresentationScene(Scene):
    """Presentation video in slide format"""
    def construct(self):
        self.slide_title("Presentation Title", "Presenter Name")
        self.slide_bullets("Overview", ["Point 1", "Point 2", "Point 3"])
        self.slide_diagram()

    def slide_title(self, title, author):
        t = Text(title, font_size=56, color=PRIMARY)
        a = Text(author, font_size=28, color=GRAY)
        a.next_to(t, DOWN, buff=0.5)
        self.play(Write(t), FadeIn(a))
        self.wait(2)
        self.play(FadeOut(t), FadeOut(a))

    def slide_bullets(self, title, bullets):
        t = Text(title, font_size=42, color=ACCENT).to_edge(UP)
        items = VGroup(*[
            Text(f"• {b}", font_size=28) for b in bullets
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        items.next_to(t, DOWN, buff=0.8).shift(LEFT * 2)

        self.play(Write(t))
        for item in items:
            self.play(FadeIn(item, shift=RIGHT * 0.5))
            self.wait(1)
        self.wait(1)
        self.play(*[FadeOut(mob) for mob in self.mobjects])
```

### 3. Logo Animation

```python
class LogoAnimation(Scene):
    def construct(self):
        circle = Circle(radius=1.5, color=BLUE, fill_opacity=0.8)
        text = Text("LOGO", font_size=48, color=WHITE)

        self.play(GrowFromCenter(circle), run_time=1)
        self.play(Write(text), run_time=0.8)
        self.play(
            circle.animate.scale(1.1),
            text.animate.scale(1.1),
            rate_func=there_and_back,
            run_time=0.5
        )
        self.wait(1)
```

### 4. Flowchart / Cycle Diagram

```python
class CycleFlowScene(Scene):
    """Cycle diagram (Thought→Action→Observation, etc.)"""
    def construct(self):
        # Create boxes
        box1 = RoundedRectangle(width=3, height=1.2, corner_radius=0.15,
                                fill_color=PRIMARY, fill_opacity=0.3,
                                stroke_color=PRIMARY, stroke_width=2)
        box1.shift(UP * 1.5)
        label1 = Text("Step 1", font_size=22, color=PRIMARY)
        label1.move_to(box1.get_center())

        box2 = RoundedRectangle(width=3, height=1.2, corner_radius=0.15,
                                fill_color=SECONDARY, fill_opacity=0.3,
                                stroke_color=SECONDARY, stroke_width=2)
        box2.shift(RIGHT * 3 + DOWN * 0.8)
        label2 = Text("Step 2", font_size=22, color=SECONDARY)
        label2.move_to(box2.get_center())

        box3 = RoundedRectangle(width=3, height=1.2, corner_radius=0.15,
                                fill_color=ACCENT, fill_opacity=0.3,
                                stroke_color=ACCENT, stroke_width=2)
        box3.shift(LEFT * 3 + DOWN * 0.8)
        label3 = Text("Step 3", font_size=22, color=ACCENT)
        label3.move_to(box3.get_center())

        # Arrows
        arrow1 = Arrow(box1.get_right() + DOWN * 0.2, box2.get_top(), color=WHITE, buff=0.1)
        arrow2 = Arrow(box2.get_left(), box3.get_right(), color=WHITE, buff=0.1)
        arrow3 = Arrow(box3.get_top() + RIGHT * 0.3, box1.get_left() + DOWN * 0.2, color=WHITE, buff=0.1)

        # Animate in sequence
        self.play(Create(box1), Write(label1), run_time=1)
        self.play(Create(arrow1), run_time=0.5)
        self.play(Create(box2), Write(label2), run_time=1)
        self.play(Create(arrow2), run_time=0.5)
        self.play(Create(box3), Write(label3), run_time=1)
        self.play(Create(arrow3), run_time=0.5)
        self.wait(2)
```

---

## TTS Narration

### Available Voices

| Language | Voice ID | Gender | Characteristics |
|----------|----------|--------|------------------|
| Japanese | ja-JP-NanamiNeural | Female | Clear and easy to listen to (Recommended) |
| Japanese | ja-JP-KeitaNeural | Male | Calm voice |
| English | en-US-JennyNeural | Female | Natural |
| English | en-US-GuyNeural | Male | Professional |
| English | en-US-AriaNeural | Female | Energetic |
| Chinese | zh-CN-XiaoxiaoNeural | Female | Standard |
| Korean | ko-KR-SunHiNeural | Female | Standard |

### Measuring Narration Length

```python
# measure_audio.py
import asyncio
import edge_tts
from pydub import AudioSegment
import os

VOICE = "ja-JP-NanamiNeural"  # Or selected voice

NARRATIONS = [
    "First narration.",
    "Second narration.",
]

async def measure_duration(text: str, index: int) -> float:
    temp_path = f"temp_{index}.mp3"
    communicate = edge_tts.Communicate(text, VOICE, rate="+0%")
    await communicate.save(temp_path)

    audio = AudioSegment.from_mp3(temp_path)
    duration = len(audio) / 1000.0

    os.remove(temp_path)
    return duration

async def main():
    print("Measuring narration audio length:")
    print("=" * 50)
    total = 0
    for i, text in enumerate(NARRATIONS):
        duration = await measure_duration(text, i)
        total += duration
        print(f"{i+1}. [{duration:.2f}s] {text[:30]}...")
    print("=" * 50)
    print(f"Total: {total:.2f} seconds")

asyncio.run(main())
```

### Timestamped Audio Generation

```python
# generate_audio.py
import asyncio
import edge_tts
from pydub import AudioSegment
import os

VOICE = "ja-JP-NanamiNeural"

# (start seconds, text)
NARRATIONS = [
    (0.5, "First narration."),
    (8.5, "Second narration."),
    (16.0, "Third narration."),
]

async def generate_audio_segment(text: str, output_path: str):
    communicate = edge_tts.Communicate(text, VOICE, rate="+0%")
    await communicate.save(output_path)

async def main():
    audio_dir = "audio_segments"
    os.makedirs(audio_dir, exist_ok=True)

    # Specify total video duration
    video_duration_ms = 120 * 1000
    final_audio = AudioSegment.silent(duration=video_duration_ms)

    print("Generating narration...")
    for i, (start_time, text) in enumerate(NARRATIONS):
        segment_path = f"{audio_dir}/segment_{i:02d}.mp3"
        print(f"  {i+1}/{len(NARRATIONS)}: [{start_time:.1f}s] {text[:30]}...")
        await generate_audio_segment(text, segment_path)

        segment = AudioSegment.from_mp3(segment_path)
        start_ms = int(start_time * 1000)
        final_audio = final_audio.overlay(segment, position=start_ms)

    final_audio.export("narration.mp3", format="mp3")
    print("Completed: narration.mp3")

    # Cleanup
    for i in range(len(NARRATIONS)):
        os.remove(f"{audio_dir}/segment_{i:02d}.mp3")
    os.rmdir(audio_dir)

asyncio.run(main())
```

---

## BGM Generation / Addition

### Auto-Generated BGM (Royalty-Free)

You can generate ambient BGM using only pydub, without external downloads.

```python
# generate_bgm.py
import math
import struct
import wave
import os
from pydub import AudioSegment

def generate_ambient_chord(frequencies, duration_ms, sample_rate=44100, amplitude=0.15):
    """Synthesize multiple frequencies to create an ambient chord"""
    n_samples = int(sample_rate * duration_ms / 1000)
    samples = []

    for i in range(n_samples):
        t = i / sample_rate
        value = 0
        for freq in frequencies:
            phase_mod = 0.002 * math.sin(2 * math.pi * 0.1 * t)
            value += amplitude * math.sin(2 * math.pi * freq * t * (1 + phase_mod))
        samples.append(value / len(frequencies))

    return samples

def apply_envelope(samples, attack_ms, decay_ms, sustain_level, release_ms, sample_rate=44100):
    """Apply ADSR Envelope"""
    n_samples = len(samples)
    attack_samples = int(sample_rate * attack_ms / 1000)
    decay_samples = int(sample_rate * decay_ms / 1000)
    release_samples = int(sample_rate * release_ms / 1000)

    result = []
    for i, sample in enumerate(samples):
        if i < attack_samples:
            envelope = i / attack_samples
        elif i < attack_samples + decay_samples:
            decay_progress = (i - attack_samples) / decay_samples
            envelope = 1.0 - (1.0 - sustain_level) * decay_progress
        elif i > n_samples - release_samples:
            release_progress = (i - (n_samples - release_samples)) / release_samples
            envelope = sustain_level * (1.0 - release_progress)
        else:
            envelope = sustain_level
        result.append(sample * envelope)

    return result

def samples_to_wav(samples, filename, sample_rate=44100):
    """Write samples to WAV file"""
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)

        for sample in samples:
            sample = max(-1.0, min(1.0, sample))
            packed = struct.pack('h', int(sample * 32767))
            wav_file.writeframes(packed)

def generate_ambient_bgm(duration_seconds=130, output_path="bgm.mp3"):
    """Generate ambient BGM"""
    print("Generating ambient BGM...")

    sample_rate = 44100
    duration_ms = duration_seconds * 1000

    # C Major chord progression
    chord_progressions = [
        [130.81, 164.81, 196.00],  # C E G
        [146.83, 174.61, 220.00],  # D F A
        [164.81, 196.00, 246.94],  # E G B
        [130.81, 164.81, 196.00],  # C E G
    ]

    chord_duration_ms = 8000
    all_samples = []

    for i in range(int(duration_ms / chord_duration_ms) + 1):
        chord = chord_progressions[i % len(chord_progressions)]
        samples = generate_ambient_chord(chord, chord_duration_ms, sample_rate, amplitude=0.12)
        samples = apply_envelope(samples, 2000, 1000, 0.7, 2000, sample_rate)
        all_samples.extend(samples)

    all_samples = all_samples[:int(sample_rate * duration_seconds)]

    # Add base drone
    print("  Adding base drone...")
    drone_freq = 65.41  # C2
    for i in range(len(all_samples)):
        t = i / sample_rate
        drone = 0.08 * math.sin(2 * math.pi * drone_freq * t)
        drone += 0.04 * math.sin(2 * math.pi * drone_freq * 1.5 * t)
        all_samples[i] += drone

    # Fade in/out
    print("  Applying fades...")
    fade_in_samples = int(sample_rate * 3)
    fade_out_samples = int(sample_rate * 5)

    for i in range(fade_in_samples):
        all_samples[i] *= i / fade_in_samples

    for i in range(fade_out_samples):
        idx = len(all_samples) - fade_out_samples + i
        all_samples[idx] *= (fade_out_samples - i) / fade_out_samples

    # Write to WAV
    temp_wav = "temp_bgm.wav"
    samples_to_wav(all_samples, temp_wav, sample_rate)

    # Convert to MP3
    audio = AudioSegment.from_wav(temp_wav)
    audio.export(output_path, format="mp3", bitrate="128k")

    os.remove(temp_wav)
    print(f"BGM generation complete: {output_path}")

if __name__ == "__main__":
    generate_ambient_bgm(130, "bgm.mp3")
```

### Combining Narration and BGM

```python
# combine_final.py
from pydub import AudioSegment
import subprocess
import os

def combine_audio_and_video():
    """Combine narration and BGM, then merge with video"""
    print("Processing audio...")

    narration = AudioSegment.from_mp3("narration.mp3")
    bgm = AudioSegment.from_mp3("bgm.mp3")

    # Adjust BGM length to match narration
    if len(bgm) < len(narration):
        while len(bgm) < len(narration):
            bgm = bgm + bgm
    bgm = bgm[:len(narration)]

    # Adjust BGM volume (Recommended -18dB)
    bgm = bgm - 18

    # Fade in/out
    bgm = bgm.fade_in(3000).fade_out(4000)

    # Overlay
    combined = narration.overlay(bgm)
    combined.export("combined_audio.mp3", format="mp3", bitrate="192k")

    # Combine with video
    subprocess.run([
        "ffmpeg", "-i", "media/videos/scene/1080p60/MyScene.mp4",
        "-i", "combined_audio.mp3",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-map", "0:v:0", "-map", "1:a:0",
        "-shortest", "-y", "final_output.mp4"
    ])

    os.remove("combined_audio.mp3")
    print("Completed: final_output.mp4")

if __name__ == "__main__":
    combine_audio_and_video()
```

---

## Concatenating Ending Video

### Directory Structure and Search Priority

> **Important**: Ending videos are auto-detected. You do not need to ask the user for the path.

Ending videos are auto-detected in the following **priority order**:

| Priority | Location | Path |
|----------|----------|------|
| 1 | Project Directory | `./endings/{aspect_dir}/ending.mp4` |
| 2 | Plugin Directory | `${CLAUDE_PLUGIN_ROOT}/endings/{aspect_dir}/ending.mp4` |

*Note: `{aspect_dir}` will be one of `16_9`, `9_16`, or `1_1` depending on the video aspect ratio.*

#### 1. Project Directory (Priority)

If there is a project-specific ending video:

```
./                          # Current manim project directory
└── endings/
    ├── 16_9/
    │   └── ending.mp4
    ├── 9_16/
    │   └── ending.mp4
    └── 1_1/
        └── ending.mp4
```

#### 2. Plugin Directory (Fallback)

If there is no project-specific ending video, use the common ending video:

```
${CLAUDE_PLUGIN_ROOT}/
└── endings/
    ├── 16_9/    # For YouTube (1920x1080)
    │   └── ending.mp4
    ├── 9_16/    # For Shorts/TikTok (1080x1920)
    │   └── ending.mp4
    └── 1_1/     # For Instagram (1080x1080)
        └── ending.mp4
```

### CLAUDE_PLUGIN_ROOT Environment Variable

`CLAUDE_PLUGIN_ROOT` is an environment variable automatically set by Claude Code, pointing to the plugin's root directory.

```bash
# Check environment variable
echo $CLAUDE_PLUGIN_ROOT

# Example: ~/.claude/plugins/marketplaces/manim-video-creator/plugins/manim-video-creator
```

**Note:**
- If a project-specific ending exists, place it in `./endings/`
- Common endings are placed in `${CLAUDE_PLUGIN_ROOT}/endings/`
- If neither exists, output the video without an ending

### Ending Video Concatenation Script

```python
# concat_ending.py
import subprocess
import os
import sys

def get_video_dimensions(video_path):
    """Get video width and height"""
    result = subprocess.run([
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height",
        "-of", "csv=p=0",
        video_path
    ], capture_output=True, text=True)
    width, height = map(int, result.stdout.strip().split(','))
    return width, height

def get_aspect_ratio_dir(width, height):
    """Return directory name based on aspect ratio"""
    if width > height:
        return "16_9"
    elif width < height:
        return "9_16"
    else:
        return "1_1"

def find_ending_video(aspect_dir, plugin_root=None):
    """Search for ending video (Project priority, Plugin fallback)

    Args:
        aspect_dir: Aspect ratio directory name (16_9, 9_16, 1_1)
        plugin_root: Plugin root directory

    Returns:
        Path to ending video, or None if not found
    """
    # 1. Prioritize project directory
    project_ending = os.path.join(".", "endings", aspect_dir, "ending.mp4")
    if os.path.exists(project_ending):
        print(f"Using project ending video: {project_ending}")
        return project_ending

    # 2. Fallback to plugin directory
    if plugin_root is None:
        plugin_root = os.environ.get("CLAUDE_PLUGIN_ROOT", ".")

    plugin_ending = os.path.join(plugin_root, "endings", aspect_dir, "ending.mp4")
    if os.path.exists(plugin_ending):
        print(f"Using plugin ending video: {plugin_ending}")
        return plugin_ending

    # Not found in either
    print(f"Warning: Ending video not found")
    print(f"  - Project: {project_ending}")
    print(f"  - Plugin: {plugin_ending}")
    return None

def concat_with_ending(main_video, plugin_root=None):
    """Concatenate main video and ending video

    Args:
        main_video: Path to main video
        plugin_root: Plugin root directory (defaults to env var if not specified)
    """
    width, height = get_video_dimensions(main_video)
    aspect_dir = get_aspect_ratio_dir(width, height)

    # Search for ending video (Project priority)
    ending_path = find_ending_video(aspect_dir, plugin_root)

    if ending_path is None:
        print("Continuing without ending video")
        return main_video

    # Create concat list
    with open("concat_list.txt", "w") as f:
        f.write(f"file '{os.path.abspath(main_video)}'\n")
        f.write(f"file '{os.path.abspath(ending_path)}'\n")

    output_path = main_video.replace(".mp4", "_with_ending.mp4")

    # Concatenate videos (fast if same codec)
    subprocess.run([
        "ffmpeg", "-f", "concat", "-safe", "0",
        "-i", "concat_list.txt",
        "-c", "copy", "-y", output_path
    ])

    os.remove("concat_list.txt")
    print(f"Completed: {output_path}")
    return output_path

if __name__ == "__main__":
    main_video = sys.argv[1] if len(sys.argv) > 1 else "final_output.mp4"
    concat_with_ending(main_video)
```

### Notes

- Match the codec, resolution, and frame rate of the main and ending videos.
- If mismatched, re-encoding is required:

```bash
ffmpeg -f concat -safe 0 -i concat_list.txt \
  -c:v libx264 -preset medium -crf 18 \
  -c:a aac -b:a 192k \
  -y final_with_ending.mp4
```

---

## Design Guidelines

### Recommended Color Palette

```python
# Dark mode (Recommended)
config.background_color = "#1a1a2e"
PRIMARY = "#4fc3f7"      # Light blue
SECONDARY = "#81c784"    # Green
ACCENT = "#ffb74d"       # Orange
HIGHLIGHT = "#f06292"    # Pink
TEXT_COLOR = WHITE

# Light mode
config.background_color = WHITE
PRIMARY = "#2563eb"
SECONDARY = "#16a34a"
ACCENT = "#f59e0b"
HIGHLIGHT = "#ec4899"
TEXT_COLOR = "#1f2937"
```

### Font Settings

```python
# Japanese fonts (OS specific)
config.font = "Hiragino Sans"     # macOS
# config.font = "Noto Sans CJK JP"  # Linux
# config.font = "Yu Gothic"         # Windows

# Recommended font sizes
# Main title: 48-72
# Section title: 36-42
# Body text: 22-28
# Captions: 18-22
```

---

## Platform-Specific Settings

| Platform | Resolution | Aspect Ratio | Max Length |
|----------|------------|--------------|------------|
| YouTube | 1920x1080 | 16:9 | Unlimited |
| YouTube Shorts | 1080x1920 | 9:16 | 60s |
| TikTok | 1080x1920 | 9:16 | 10m |
| Instagram Reels | 1080x1920 | 9:16 | 90s |
| Instagram Post | 1080x1080 | 1:1 | 60s |
| Twitter/X | 1920x1080 | 16:9 | 2m 20s |

---

## Post-Creation Notes

### Important Copyright Notices

After video creation is complete, you must convey the following important notices to the user:

```
【Important Notes Regarding Video Usage】

1. Regarding BGM
   - If "Auto-generated BGM" was used:
     → This BGM is royalty-free. It can be used freely for commercial or non-commercial purposes.

   - If external BGM is used:
     → Please be sure to check the terms of use
     → Even on free BGM sites, there may be conditions such as "Credit required" or "Commercial use prohibited"
     → Recommended Free BGM Sites:
       - DOVA-SYNDROME (https://dova-s.jp/)
       - Amacha Music (https://amachamusic.chagasi.com/)
       - YouTube Audio Library

2. Regarding TTS Narration
   - Audio generated via edge-tts follows Microsoft's Terms of Use.
   - For commercial use, please consider a paid plan for Azure Speech Services.

3. Regarding Content
   - In the case of paper explanations, etc., please cite the source.
   - If using copyrighted works of others, please follow copyright laws.

4. Recommended Credit Example
   "Animation: Manim Community
    BGM: [BGM Source]
    Narration: Microsoft Edge TTS"
```

---

## Templates

- **Scene Template**: [scene_template.py](templates/scene_template.py)
- **Audio Measurement**: [measure_audio.py](templates/measure_audio.py)
- **Audio Generation**: [generate_audio.py](templates/generate_audio.py)

## References

- **Animations**: [animations.md](references/animations.md)
- **Mobjects**: [mobjects.md](references/mobjects.md)
- **Text & Math**: [text-and-math.md](references/text-and-math.md)
- **3D Scenes**: [3d-scenes.md](references/3d-scenes.md)
- **Graphing**: [graphing.md](references/graphing.md)

## Troubleshooting

### Audio and video are out of sync
1. Create the narration script first and measure the length of each segment.
2. Design the video timing based on the measurement results.
3. Track the cumulative time of each section in comments.
4. Adjust wait() times to synchronize.

### Text is cut off at the screen edge
- Reduce font_size (48 or below recommended for Japanese).
- Adjust buff values to ensure margins.
- Adjust position with shift().

### Rendering is slow
- Use the `-ql` option (low quality) during development.
- Use `-qh` only for the final output.
- Use `--disable_caching` to avoid cache issues.
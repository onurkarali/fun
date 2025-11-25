# Fun Scripts

A collection of scripts for testing ideas, exploring algorithms, and computational experiments.

## Scripts

### merge-av.sh

Merge separate audio and video files into a single file using ffmpeg.

**Dependencies:** ffmpeg (`brew install ffmpeg`)

**Usage:**
```bash
# Basic merge
./merge-av.sh video.mp4 audio.mp4

# Specify output file
./merge-av.sh video.mp4 audio.mp4 combined.mp4

# With options
./merge-av.sh -y -c video.mp4 audio.mp4 output.mp4
```

**Options:**
| Option | Description |
|--------|-------------|
| `-h, --help` | Show help message |
| `-o, --output` | Specify output file |
| `-y, --yes` | Overwrite without asking |
| `-c, --copy-audio` | Copy audio without re-encoding (faster) |
| `-q, --quiet` | Suppress ffmpeg output |

**Batch processing example:**
```bash
# Process multiple files
for video in *_video.mp4; do
    audio="${video/_video/_audio}"
    ./merge-av.sh "$video" "$audio" "${video/_video/}"
done
```

### antipode_finder.py

Python script for finding antipodal points on Earth.

**Usage:**
```bash
python antipode_finder.py
```

---

## General Usage

Each script is self-contained. Run with:

```bash
# Shell scripts
./script_name.sh [arguments]

# Python scripts
python script_name.py
```

Dependencies are noted at the top of each script.

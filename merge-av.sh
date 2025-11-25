#!/bin/bash
#
# merge-av.sh - Merge separate audio and video files into a single file
#
# Dependencies: ffmpeg (install via: brew install ffmpeg)
#

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

print_usage() {
    echo "Usage: merge-av.sh [OPTIONS] <video_file> <audio_file> [output_file]"
    echo ""
    echo "Merge separate audio and video files into a single file."
    echo ""
    echo "Arguments:"
    echo "  video_file    Path to the video file (no audio or with audio to replace)"
    echo "  audio_file    Path to the audio file"
    echo "  output_file   (Optional) Output filename. Default: video_merged.mp4"
    echo ""
    echo "Options:"
    echo "  -h, --help       Show this help message"
    echo "  -o, --output     Specify output file"
    echo "  -y, --yes        Overwrite output file without asking"
    echo "  -c, --copy-audio Copy audio stream without re-encoding (faster, but may not work with all formats)"
    echo "  -q, --quiet      Suppress ffmpeg output"
    echo ""
    echo "Examples:"
    echo "  # Basic merge"
    echo "  merge-av.sh video.mp4 audio.mp4"
    echo ""
    echo "  # Specify output file"
    echo "  merge-av.sh video.mp4 audio.mp4 combined.mp4"
    echo "  merge-av.sh -o combined.mp4 video.mp4 audio.mp4"
    echo ""
    echo "  # Copy audio without re-encoding (faster)"
    echo "  merge-av.sh -c video.mp4 audio.aac"
    echo ""
    echo "  # Batch processing (use with find/xargs or a loop)"
    echo "  for v in *_video.mp4; do"
    echo "    a=\"\${v/_video/_audio}\""
    echo "    merge-av.sh \"\$v\" \"\$a\" \"\${v/_video/}\""
    echo "  done"
}

# Check if ffmpeg is installed
check_ffmpeg() {
    if ! command -v ffmpeg &> /dev/null; then
        echo -e "${RED}Error: ffmpeg is not installed.${NC}"
        echo "Install it with: brew install ffmpeg"
        exit 1
    fi
}

# Default options
OVERWRITE=""
COPY_AUDIO=false
QUIET=""
OUTPUT_FILE=""

# Parse options
while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            print_usage
            exit 0
            ;;
        -y|--yes)
            OVERWRITE="-y"
            shift
            ;;
        -c|--copy-audio)
            COPY_AUDIO=true
            shift
            ;;
        -q|--quiet)
            QUIET="-loglevel error"
            shift
            ;;
        -o|--output)
            OUTPUT_FILE="$2"
            shift 2
            ;;
        -*)
            echo -e "${RED}Unknown option: $1${NC}"
            print_usage
            exit 1
            ;;
        *)
            break
            ;;
    esac
done

# Check arguments
if [[ $# -lt 2 ]]; then
    echo -e "${RED}Error: Missing required arguments.${NC}"
    print_usage
    exit 1
fi

VIDEO_FILE="$1"
AUDIO_FILE="$2"

# Set output file
if [[ -n "$OUTPUT_FILE" ]]; then
    OUTPUT="$OUTPUT_FILE"
elif [[ -n "$3" ]]; then
    OUTPUT="$3"
else
    # Generate default output name from video file
    VIDEO_DIR=$(dirname "$VIDEO_FILE")
    VIDEO_BASE=$(basename "$VIDEO_FILE")
    VIDEO_NAME="${VIDEO_BASE%.*}"
    OUTPUT="${VIDEO_DIR}/${VIDEO_NAME}_merged.mp4"
fi

# Validate input files
if [[ ! -f "$VIDEO_FILE" ]]; then
    echo -e "${RED}Error: Video file not found: $VIDEO_FILE${NC}"
    exit 1
fi

if [[ ! -f "$AUDIO_FILE" ]]; then
    echo -e "${RED}Error: Audio file not found: $AUDIO_FILE${NC}"
    exit 1
fi

# Check ffmpeg
check_ffmpeg

# Set audio codec
if $COPY_AUDIO; then
    AUDIO_CODEC="-c:a copy"
else
    AUDIO_CODEC="-c:a aac"
fi

# Run ffmpeg
echo -e "${GREEN}Merging:${NC}"
echo "  Video: $VIDEO_FILE"
echo "  Audio: $AUDIO_FILE"
echo "  Output: $OUTPUT"
echo ""

ffmpeg $OVERWRITE $QUIET -i "$VIDEO_FILE" -i "$AUDIO_FILE" \
    -c:v copy $AUDIO_CODEC \
    -map 0:v:0 -map 1:a:0 \
    "$OUTPUT"

echo ""
echo -e "${GREEN}Done!${NC} Output saved to: $OUTPUT"

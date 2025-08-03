#!/usr/bin/env python3
import os
import subprocess
from pathlib import Path

video_dir = Path("./static/videos")
corrupted = []
valid = []

for video_file in video_dir.glob("*.mp4"):
    # Check file size
    size = video_file.stat().st_size
    
    # Try to probe the video
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(video_file)],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0 and result.stdout.strip():
            duration = float(result.stdout.strip())
            valid.append({
                "file": video_file.name,
                "size": size,
                "duration": duration
            })
        else:
            corrupted.append({
                "file": video_file.name,
                "size": size,
                "error": result.stderr
            })
    except Exception as e:
        corrupted.append({
            "file": video_file.name,
            "size": size,
            "error": str(e)
        })

print(f"\nValid videos ({len(valid)}):")
for v in valid:
    print(f"  - {v['file']}: {v['size']} bytes, {v['duration']}s")

print(f"\nCorrupted videos ({len(corrupted)}):")
for c in corrupted:
    print(f"  - {c['file']}: {c['size']} bytes")
    if c['error']:
        print(f"    Error: {c['error'][:100]}...")

# Delete corrupted videos
if corrupted:
    print("\nDeleting corrupted videos...")
    for c in corrupted:
        file_path = video_dir / c['file']
        file_path.unlink()
        print(f"  Deleted: {c['file']}")
"""Mock renderer for testing without Manim installed"""
import os
import subprocess
from pathlib import Path
from app.core.config import settings


def create_test_video(output_path: Path):
    """Create a placeholder video file"""
    # Create parent directory if it doesn't exist
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Copy a pre-existing test video or create a minimal MP4 file
    # For now, we'll create an empty file as a placeholder
    try:
        # Check if we have a sample video
        sample_video = Path(__file__).parent / "sample_video.mp4"
        if sample_video.exists():
            import shutil
            shutil.copy(sample_video, output_path)
        else:
            # Create a minimal valid MP4 file (just a placeholder)
            # This is a minimal MP4 header that most players will recognize
            mp4_header = bytes([
                0x00, 0x00, 0x00, 0x20, 0x66, 0x74, 0x79, 0x70,
                0x69, 0x73, 0x6F, 0x6D, 0x00, 0x00, 0x02, 0x00,
                0x69, 0x73, 0x6F, 0x6D, 0x69, 0x73, 0x6F, 0x32,
                0x61, 0x76, 0x63, 0x31, 0x6D, 0x70, 0x34, 0x31
            ])
            with open(output_path, 'wb') as f:
                f.write(mp4_header)
                # Add some padding to make it look like a video file
                f.write(b'\x00' * 1024)
        
        return True
    except Exception as e:
        print(f"Error creating test video: {e}")
        return False
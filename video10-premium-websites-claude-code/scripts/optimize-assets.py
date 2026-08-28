"""
Asset Optimization Script for Premium Websites

Implements the performance optimization techniques from the video:
1. Extract video frames into lighter images for scroll-tied animations
2. Compress images
3. Generate responsive image sizes
4. Create preload hints for critical assets

Usage:
    python optimize-assets.py <assets-dir>
    python optimize-assets.py ./site/assets
"""

import sys
import os
import subprocess
import shutil
from pathlib import Path


def check_ffmpeg():
    """Check if ffmpeg is available for video processing."""
    if shutil.which("ffmpeg"):
        return True
    print("[WARN] ffmpeg not found. Install it for video frame extraction.")
    print("       winget install ffmpeg")
    return False


def extract_video_frames(video_path: Path, output_dir: Path, fps: int = 10):
    """
    Extract frames from a video for scroll-tied animation.
    This replaces heavy video elements with lighter image sequences
    that can be efficiently tied to scroll position.
    """
    if not check_ffmpeg():
        return []

    frames_dir = output_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    cmd = [
        "ffmpeg", "-i", str(video_path),
        "-vf", f"fps={fps},scale=1280:-1",
        "-q:v", "3",
        str(frames_dir / "frame_%04d.jpg"),
        "-y"
    ]

    print(f"[INFO] Extracting frames from {video_path.name} at {fps} fps...")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"[ERROR] Frame extraction failed: {result.stderr[:200]}")
        return []

    frames = sorted(frames_dir.glob("frame_*.jpg"))
    print(f"[OK] Extracted {len(frames)} frames to {frames_dir}")
    return frames


def compress_images(assets_dir: Path):
    """
    Compress images in the assets directory.
    Uses Python's Pillow if available, otherwise prints guidance.
    """
    try:
        from PIL import Image
    except ImportError:
        print("[WARN] Pillow not installed. Install with: pip install Pillow")
        print("       Skipping image compression.")
        return

    image_exts = {".jpg", ".jpeg", ".png", ".webp"}
    compressed_dir = assets_dir / "compressed"
    compressed_dir.mkdir(exist_ok=True)

    count = 0
    for img_path in assets_dir.iterdir():
        if img_path.suffix.lower() in image_exts and img_path.is_file():
            img = Image.open(img_path)

            # Resize if larger than 1920px wide
            if img.width > 1920:
                ratio = 1920 / img.width
                new_size = (1920, int(img.height * ratio))
                img = img.resize(new_size, Image.LANCZOS)

            # Save as WebP for smaller size, keep JPEG as fallback
            webp_path = compressed_dir / f"{img_path.stem}.webp"
            img.save(webp_path, "WEBP", quality=80)

            # Also save compressed JPEG
            jpg_path = compressed_dir / f"{img_path.stem}.jpg"
            if img.mode == "RGBA":
                img = img.convert("RGB")
            img.save(jpg_path, "JPEG", quality=85, optimize=True)

            original_size = img_path.stat().st_size / 1024
            webp_size = webp_path.stat().st_size / 1024
            print(f"[OK] {img_path.name}: {original_size:.0f}KB -> {webp_size:.0f}KB (WebP)")
            count += 1

    if count == 0:
        print("[INFO] No images found to compress.")
    else:
        print(f"[OK] Compressed {count} images. Output in {compressed_dir}")


def generate_preload_tags(assets_dir: Path) -> str:
    """
    Generate HTML <link rel="preload"> tags for critical assets.
    These should go in the <head> of the HTML file.
    """
    preloads = []

    # Preload hero video
    for video in assets_dir.glob("hero-bg.*"):
        if video.suffix in {".mp4", ".webm"}:
            preloads.append(f'<link rel="preload" as="video" href="assets/{video.name}">')

    # Preload hero fallback image
    for img in assets_dir.glob("hero-fallback.*"):
        preloads.append(f'<link rel="preload" as="image" href="assets/{img.name}">')

    # Preload first few scroll frames if they exist
    frames_dir = assets_dir / "frames"
    if frames_dir.exists():
        for frame in sorted(frames_dir.glob("frame_*.jpg"))[:5]:
            preloads.append(f'<link rel="preload" as="image" href="assets/frames/{frame.name}">')

    if preloads:
        result = "<!-- Critical Asset Preloads -->\n" + "\n".join(preloads)
        print("\n[INFO] Add these preload tags to your <head>:\n")
        print(result)
        return result
    else:
        print("[INFO] No critical assets found to preload.")
        return ""


def generate_scroll_animation_js(frames_dir: Path) -> str:
    """
    Generate JavaScript for scroll-tied frame animation.
    This replaces heavy video elements with efficient image sequences.
    """
    frames = sorted(frames_dir.glob("frame_*.jpg"))
    if not frames:
        return ""

    frame_paths = [f"'assets/frames/{f.name}'" for f in frames]

    js = f"""
// Scroll-tied frame animation (auto-generated)
// Replaces heavy video with lightweight image sequence
(function() {{
  const frames = [{', '.join(frame_paths)}];
  const container = document.getElementById('scroll-animation-target');
  if (!container) return;

  // Preload all frames
  const images = frames.map(src => {{
    const img = new Image();
    img.src = src;
    return img;
  }});

  // Create canvas for rendering
  const canvas = document.createElement('canvas');
  canvas.width = 1280;
  canvas.height = 720;
  canvas.style.width = '100%';
  canvas.style.height = 'auto';
  container.appendChild(canvas);
  const ctx = canvas.getContext('2d');

  // Tie to scroll position
  let currentFrame = 0;
  function updateFrame() {{
    const rect = container.getBoundingClientRect();
    const scrollProgress = Math.max(0, Math.min(1,
      (window.innerHeight - rect.top) / (window.innerHeight + rect.height)
    ));
    const frameIndex = Math.floor(scrollProgress * (frames.length - 1));

    if (frameIndex !== currentFrame && images[frameIndex].complete) {{
      currentFrame = frameIndex;
      ctx.drawImage(images[frameIndex], 0, 0, canvas.width, canvas.height);
    }}
  }}

  let ticking = false;
  window.addEventListener('scroll', () => {{
    if (!ticking) {{
      window.requestAnimationFrame(() => {{
        updateFrame();
        ticking = false;
      }});
      ticking = true;
    }}
  }});

  // Draw first frame
  images[0].onload = () => ctx.drawImage(images[0], 0, 0, canvas.width, canvas.height);
}})();
"""

    output_path = frames_dir.parent.parent / "scroll-animation.js"
    output_path.write_text(js)
    print(f"[OK] Generated scroll animation script: {output_path}")
    return js


def main():
    if len(sys.argv) < 2:
        print("Usage: python optimize-assets.py <assets-directory>")
        print("Example: python optimize-assets.py ./site/assets")
        sys.exit(1)

    assets_dir = Path(sys.argv[1]).resolve()

    if not assets_dir.exists():
        print(f"[ERROR] Directory not found: {assets_dir}")
        sys.exit(1)

    print("=" * 60)
    print("  Premium Website Asset Optimizer")
    print("=" * 60)
    print(f"\nAssets directory: {assets_dir}\n")

    # Step 1: Extract video frames
    print("\n--- Video Frame Extraction ---")
    for video in assets_dir.glob("*.mp4"):
        extract_video_frames(video, assets_dir)

    # Step 2: Compress images
    print("\n--- Image Compression ---")
    compress_images(assets_dir)

    # Step 3: Generate preload tags
    print("\n--- Preload Tags ---")
    generate_preload_tags(assets_dir)

    # Step 4: Generate scroll animation JS if frames exist
    frames_dir = assets_dir / "frames"
    if frames_dir.exists() and list(frames_dir.glob("frame_*.jpg")):
        print("\n--- Scroll Animation Script ---")
        generate_scroll_animation_js(frames_dir)

    print("\n" + "=" * 60)
    print("  Optimization complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()

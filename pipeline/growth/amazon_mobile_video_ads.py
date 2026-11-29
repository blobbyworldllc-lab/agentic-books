"""Amazon Sponsored Video Ads & Mobile Video Campaign Engine.

Prepares and packages 3D animated character video ads for Amazon Search Video placement
(Sponsored Brands Video / Sponsored Products Video) to achieve maximum mobile CTR and conversions.
"""
import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime, timezone

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_ROOT))

VIDEOS_DIR = REPO_ROOT / "docs" / "videos"
MANIFEST_PATH = REPO_ROOT / "pipeline" / "growth" / "video_ads_manifest.json"

VIDEO_AD_SPECS = {
    "asin": "B0HPZ647J6",
    "book_title": "Pip's Christmas Countdown",
    "campaign_type": "Sponsored Brands Video",
    "headline": "Count Down to Christmas with Pip! 25 Bedtime Rhymes & 50 Big Pages",
    "primary_mobile_video": "pip_3d_coloring_amazon_pure_soothing.mp4",
    "secondary_mobile_video": "pip_sledding_amazon_short.mp4",
    "target_keywords": [
        {"keyword": "toddler christmas coloring book", "match_type": "broad", "bid": 0.65},
        {"keyword": "christmas countdown book kids", "match_type": "broad", "bid": 0.70},
        {"keyword": "advent calendar coloring book", "match_type": "broad", "bid": 0.65}
    ],
    "creative_assets": {
        "mobile_vertical_9x16": {
            "file": "pip_3d_coloring_amazon_pure_soothing.mp4",
            "url": "https://raw.githubusercontent.com/blobbyworldllc-lab/agentic-books/main/docs/videos/pip_3d_coloring_amazon_pure_soothing.mp4",
            "resolution": "1080x1920",
            "duration_sec": 9.5,
            "audio": "pure soothing chimes (no voiceover)"
        },
        "sledding_action_9x16": {
            "file": "pip_sledding_amazon_short.mp4",
            "url": "https://raw.githubusercontent.com/blobbyworldllc-lab/agentic-books/main/docs/videos/pip_sledding_amazon_short.mp4",
            "resolution": "1080x1920",
            "duration_sec": 9.5,
            "audio": "pure soothing chimes (no voiceover)"
        }
    }
}

def generate_video_manifest():
    manifest = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "status": "READY_FOR_AMAZON_VIDEO_INJECTION",
        "specs": VIDEO_AD_SPECS,
        "notes": "Engineered for auto-playing search video placement on mobile Amazon search feeds."
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest

if __name__ == "__main__":
    manifest = generate_video_manifest()
    print("=== Amazon Mobile Video Ads Manifest Generated ===")
    print(f"Primary Video: {VIDEO_AD_SPECS['primary_mobile_video']}")
    print(f"Target Keywords: {len(VIDEO_AD_SPECS['target_keywords'])}")
    print(f"Saved: {MANIFEST_PATH}")

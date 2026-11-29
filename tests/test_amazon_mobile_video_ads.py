import sys
from pathlib import Path
REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

import pytest
from pipeline.growth.amazon_mobile_video_ads import (
    VIDEO_AD_SPECS,
    generate_video_manifest
)

def test_video_ad_specs():
    assert VIDEO_AD_SPECS["asin"] == "B0HPZ647J6"
    assert len(VIDEO_AD_SPECS["target_keywords"]) == 3
    assert "pip_3d_coloring_amazon_pure_soothing.mp4" in VIDEO_AD_SPECS["primary_mobile_video"]

def test_generate_video_manifest(tmp_path):
    manifest = generate_video_manifest()
    assert manifest["status"] == "READY_FOR_AMAZON_VIDEO_INJECTION"
    assert "specs" in manifest

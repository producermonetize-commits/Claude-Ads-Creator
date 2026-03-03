"""Configuration settings for HVAC Ads Agent."""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
SKILL_DOCS_PATH = PROJECT_ROOT

# Skill document paths
PAID_ADS_SKILL_PATH = PROJECT_ROOT / "PAID-ADS-SKILL.md"
IMAGE_PROMPT_SKILL_PATH = PROJECT_ROOT / "IMAGE-PROMPT-SKILL.md"

# API Configuration (placeholders - set via environment variables)
WAVESPEED_API_KEY = os.environ.get("WAVESPEED_API_KEY", "")
NANOBANANA_API_KEY = os.environ.get("NANOBANANA_API_KEY", "")
IMAGE_GENERATOR = os.environ.get("IMAGE_GENERATOR", "wavespeed")  # wavespeed or nanobanana

# GHL Integration (placeholder)
GHL_API_KEY = os.environ.get("GHL_API_KEY", "")
GHL_LOCATION_ID = os.environ.get("GHL_LOCATION_ID", "")

# Default settings
DEFAULT_ARCHETYPE = "relief_shot"
DEFAULT_PLATFORM = "google"
DEFAULT_AUDIT_OUTPUT_FORMAT = "markdown"

# Image quality thresholds
MIN_IMAGE_QUALITY_SCORE = 6
TARGET_IMAGE_QUALITY_SCORE = 8

# HVAC service categories
HVAC_SERVICES = [
    "ac_repair",
    "ac_installation",
    "heating_repair",
    "heating_installation",
    "furnace_repair",
    "furnace_installation",
    "duct_cleaning",
    "maintenance",
    "emergency_service",
    "air_quality",
]

# Seasonal adjustments
SEASONAL_PROMPTS = {
    "summer": {
        "add": "bright sunlight, summer heat visible, hot day",
        "avoid": "fireplaces, sweaters, winter scene"
    },
    "winter": {
        "add": "snowy exterior, warm interior glow, winter evening",
        "avoid": "fans, bright sun, summer scene"
    },
    "spring": {
        "add": "open windows, fresh air feel, natural daylight",
        "avoid": "extreme temp references"
    },
    "fall": {
        "add": "amber light, transitional weather, comfortable interior",
        "avoid": "snow, extreme heat"
    }
}

# City location visual cues
LOCATION_VISUAL_CUES = {
    "phoenix": "desert landscape visible, adobe-style home, intense bright sun",
    "dallas": "Texas suburban home, wide driveway, Southern home style",
    "atlanta": "green trees outside, brick home exterior, humid summer feel",
    "default": ""
}

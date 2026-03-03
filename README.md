# HVAC Ads Manager Agent

Autonomous HVAC ads manager agent that executes ad management tasks using PAID-ADS-SKILL and IMAGE-PROMPT-SKILL frameworks, with GHL scheduling integration and image generation capabilities.

## Features

- **Skill Router** - Parses user requests and routes to appropriate skill frameworks
- **Ad Audit Engine** - Executes platform-specific audits using the 190-check framework from PAID-ADS-SKILL
- **Image Prompt Generator** - Generates HVAC-specific image prompts using IMAGE-PROMPT-SKILL archetypes
- **GHL Scheduler** - Placeholder integration for GoHighLevel scheduling (API pending)
- **Image Generator** - WaveSpeed/NanoBanana API stub for image generation (API pending)
- **Skill Document Manager** - Reads and manages skill markdown files

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

```bash
python -m agent.hvac_ads_agent
```

### Python API

```python
from agent import HVACAdsAgent

agent = HVACAdsAgent()

# Run an audit
result = agent.process_request('audit my google ads')
print(result['report'])

# Generate an image prompt
result = agent.process_request('generate image for ac repair in phoenix')
print(result['prompt'])

# Get weekly optimization tasks
result = agent.process_request('weekly optimization')
print(result['schedule'])

# Get budget recommendations
result = agent.process_request('how should I allocate my budget')
```

## Available Commands

| Command | Description |
|---------|-------------|
| `audit my [platform] ads` | Run a comprehensive ad account audit |
| `generate image for [service]` | Generate an HVAC ad image prompt |
| `why is my CPA going up` | Diagnose CPA/performance issues |
| `check my pixel/tracking` | Audit tracking setup |
| `budget strategy` | Get budget allocation recommendations |
| `weekly optimization` | Get weekly optimization schedule |
| `competitor research` | Get competitor analysis framework |

## Environment Variables

- `WAVESPEED_API_KEY` - WaveSpeed API key for image generation
- `NANOBANANA_API_KEY` - NanoBanana API key for image generation  
- `GHL_API_KEY` - GoHighLevel API key for scheduling
- `GHL_LOCATION_ID` - GoHighLevel location ID

## Project Structure

```
Claude-Ads-Creator/
├── agent/
│   ├── __init__.py
│   ├── config.py              # Configuration settings
│   ├── skill_router.py        # Routes requests to skill frameworks
│   ├── skill_document_manager.py  # Reads/manages skill documents
│   ├── ad_audit_engine.py     # Platform-specific audit execution
│   ├── image_prompt_generator.py  # HVAC image prompt generation
│   ├── ghl_scheduler.py       # GHL scheduling integration (stub)
│   ├── image_generator.py     # WaveSpeed/NanoBanana (stub)
│   └── hvac_ads_agent.py      # Main agent orchestrator
├── PAID-ADS-SKILL.md          # Multi-platform ad audit frameworks
├── IMAGE-PROMPT-SKILL.md      # HVAC image prompt engineering guide
└── requirements.txt           # Python dependencies
```

## HVAC Services Supported

- AC Repair / Installation
- Heating Repair / Installation
- Furnace Repair / Installation
- Duct Cleaning
- Maintenance / Tune-up
- Emergency Service
- Air Quality

## Image Archetypes

1. **Relief Shot** - Family in comfortable home (emergency services)
2. **Trusted Technician** - Professional HVAC technician portrait
3. **Urgency/Problem** - Problem awareness scenes
4. **Cozy Home** - Winter comfort (heating services)
5. **Before/After** - Split composition transformation
6. **Social Proof** - 5-star review close-ups

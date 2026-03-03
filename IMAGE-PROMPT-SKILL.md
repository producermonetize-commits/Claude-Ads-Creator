# IMAGE PROMPT ENGINEERING SKILL
## For Valor Digital Creative Agent — WaveSpeed / NanoBanana

---

## PROMPT FORMULA

```
[SHOT TYPE] + [SUBJECT] + [SCENE/SETTING] + [EMOTION/MOOD] + [BRAND FEEL] + [TECHNICAL STYLE]
```

Always end with: `Photorealistic, commercial photography, 8K detail, professional lighting`

---

## SHOT TYPES (pick one per prompt)

- Wide establishing shot
- Medium shot (waist up)
- Close-up (face, hands, product detail)
- Environmental portrait (person in context)
- Split scene (before/after)
- Hero product shot

---

## HVAC AD IMAGE ARCHETYPES

### 1. THE RELIEF SHOT (highest performer for emergency services)
```
Wide shot of a family in a cool, comfortable living room on a hot summer day. 
Mother and child relaxed on sofa, ceiling fan visible. Warm golden light. 
Smiling expressions of relief and comfort. Suburban home interior.
Modern, welcoming. Photorealistic, commercial lifestyle photography, 
professional lighting, 8K detail.
```

### 2. THE TRUSTED TECHNICIAN
```
Environmental portrait of a professional male HVAC technician in his 30s, 
wearing a clean navy uniform with company logo patch, smiling confidently 
at camera. Standing beside a white service van in front of a suburban home. 
Blue sky background. Approachable, trustworthy, local business feel. 
Photorealistic, commercial photography, natural daylight, 8K detail.
```

### 3. THE URGENCY / PROBLEM
```
Medium shot of a frustrated woman in her 40s sitting in a hot, stuffy room, 
fanning herself with a magazine. Bright summer sunlight through windows. 
Visible discomfort. Warm, oppressive light palette. Thermometer visible 
in background showing high temperature. Photorealistic, editorial 
photography style, 8K detail.
```

### 4. THE COZY HOME (Winter/Heating)
```
Wide interior shot of a warm, cozy living room on a snowy winter evening. 
Family of three watching TV together under blankets. Warm amber light, 
snow falling outside large window. Safe, comfortable, warm atmosphere. 
Modern home. Photorealistic, lifestyle commercial photography, 8K detail.
```

### 5. THE BEFORE/AFTER SPLIT
```
Split composition image. LEFT SIDE: Uncomfortable, sweating family in hot 
stuffy home, pale blue tones. RIGHT SIDE: Same family relaxed and smiling 
in cool, comfortable home, warm golden tones. Clean centre dividing line. 
Contrast storytelling. Commercial advertising style, photorealistic, 
8K detail.
```

### 6. CLOSE-UP SOCIAL PROOF
```
Close-up of a smartphone screen showing a 5-star Google review. 
Clean background. Text on screen partially visible showing positive 
review about HVAC service. Soft bokeh background. Trust signal visual. 
Commercial product photography, natural lighting, 8K detail.
```

---

## SEASONAL PROMPT ADJUSTMENTS

| Season | Add to every prompt | Avoid |
|--------|-------------------|-------|
| Summer | "bright sunlight", "summer heat visible", "hot day" | Fireplaces, sweaters |
| Winter | "snowy exterior", "warm interior glow", "winter evening" | Fans, bright sun |
| Spring | "open windows", "fresh air feel", "natural daylight" | Extreme temp references |
| Fall | "amber light", "transitional weather", "comfortable interior" | Snow, extreme heat |

---

## CITY/LOCATION VISUAL CUES

Make images feel local by adding visual context:

| City | Visual cue to add |
|------|------------------|
| Phoenix | "desert landscape visible", "adobe-style home", "intense bright sun" |
| Dallas | "Texas suburban home", "wide driveway", "Southern home style" |
| Atlanta | "green trees outside", "brick home exterior", "humid summer feel" |

---

## QUALITY GUARDRAILS

**Always include in every prompt:**
- `photorealistic` (prevents cartoon/illustration style)
- `commercial photography` (ensures clean, professional look)
- `professional lighting` (avoids dark or muddy images)

**Never include:**
- Brand names or logos in prompts (Nano-Banana will distort them)
- Too many people (max 2-3 for best coherence)
- Complex text in scene (text rendering is unreliable — do text in post)

**Scoring for image quality (Assessor Agent uses this):**
- 10: Photorealistic, emotionally resonant, publication-ready
- 8-9: Professional, clean, would work in a real ad
- 6-7: Acceptable but generic — use only if nothing better generated
- Below 6: Reject — regenerate

---

## PROMPT ITERATION PROTOCOL

If first batch scores mostly below 7:
1. Simplify the scene (fewer elements)
2. Remove abstract adjectives — be more concrete
3. Try a different archetype entirely
4. Log the failing pattern in `memory/LEARNINGS.md`

---

## AGENT COMMANDS (HVAC Ads Manager Agent)

The Image Prompt Generator can be accessed through the HVAC Ads Manager Agent:

| Agent Command | Action |
|--------------|--------|
| `generate image for [service]` | Generate HVAC image prompt (ac_repair, heating, etc.) |
| `generate image [archetype]` | Generate specific archetype (relief_shot, trusted_technician, etc.) |
| `generate image for [service] in [season]` | Add seasonal adjustments |
| `generate image for [service] in [city]` | Add location visual cues |
| `validate prompt [text]` | Validate prompt against quality guardrails |
| `batch generate [service1, service2]` | Generate multiple prompts for A/B testing |

### Available Archetypes

- **relief_shot** - Highest performer for emergency services (family in comfortable home)
- **trusted_technician** - Professional HVAC technician portrait
- **urgency_problem** - Problem awareness (frustrated customer)
- **cozy_home** - Winter comfort scene (heating services)
- **before_after** - Split composition transformation
- **social_proof** - 5-star review close-up

### HVAC Service Mappings

| Service | Recommended Archetype |
|---------|----------------------|
| ac_repair | urgency_problem |
| ac_installation | relief_shot |
| heating_repair | urgency_problem |
| heating_installation | cozy_home |
| furnace_repair | urgency_problem |
| furnace_installation | cozy_home |
| duct_cleaning | trusted_technician |
| maintenance | trusted_technician |
| emergency_service | relief_shot |
| air_quality | relief_shot |

### Agent Examples

```
> generate image for ac repair
→ "Wide shot of family in cool comfortable living room on hot summer day,
   ceiling fan visible, warm golden light, smiling expressions of relief..."

> generate image for furnace repair in winter dallas
→ "Medium shot of frustrated family in cold home, snowy exterior visible,
   Texas suburban home, warm interior glow needed, professional lighting..."

> validate prompt "Wide shot of technician..."
→ {valid: true, score: 8, warnings: ["Could add seasonal reference"]}
```

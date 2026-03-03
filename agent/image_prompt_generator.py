"""Image Prompt Generator - Generates HVAC-specific image prompts using IMAGE-PROMPT-SKILL archetypes."""

from typing import Dict, List, Optional

from .skill_document_manager import SkillDocumentManager
from . import config


class ImagePromptGenerator:
    """Generates HVAC-specific image prompts using archetypes from IMAGE-PROMPT-SKILL."""
    
    # Archetype templates
    ARCHETYPES = {
        "relief_shot": {
            "name": "The Relief Shot",
            "description": "Highest performer for emergency services - family in comfortable home",
            "shot_type": "Wide shot",
            "subject": "family in a cool, comfortable living room",
            "scene": "on a hot summer day, ceiling fan visible, warm golden light",
            "emotion": "smiling expressions of relief and comfort",
            "brand_feel": "suburban home interior, modern, welcoming"
        },
        "trusted_technician": {
            "name": "The Trusted Technician",
            "description": "Professional HVAC technician portrait",
            "shot_type": "Environmental portrait",
            "subject": "professional male HVAC technician in his 30s",
            "scene": "wearing a clean navy uniform with company logo patch, standing beside a white service van",
            "emotion": "smiling confidently at camera, approachable, trustworthy",
            "brand_feel": "local business feel, blue sky background"
        },
        "urgency_problem": {
            "name": "The Urgency / Problem",
            "description": "Problem awareness - frustrated customer in uncomfortable situation",
            "shot_type": "Medium shot",
            "subject": "frustrated woman in her 40s",
            "scene": "sitting in a hot, stuffy room, fanning herself, bright summer sunlight through windows",
            "emotion": "visible discomfort, warm oppressive light palette",
            "brand_feel": "thermometer visible in background showing high temperature"
        },
        "cozy_home": {
            "name": "The Cozy Home (Winter/Heating)",
            "description": "Winter comfort scene for heating services",
            "shot_type": "Wide interior shot",
            "subject": "family of three",
            "scene": "watching TV together under blankets on a snowy winter evening",
            "emotion": "safe, comfortable, warm atmosphere",
            "brand_feel": "warm amber light, snow falling outside large window, modern home"
        },
        "before_after": {
            "name": "The Before/After Split",
            "description": "Split composition showing transformation",
            "shot_type": "Split composition",
            "subject": "same family",
            "scene": "LEFT: uncomfortable in hot stuffy home, pale blue tones. RIGHT: relaxed and smiling in cool home, warm golden tones",
            "emotion": "contrast storytelling - discomfort to comfort",
            "brand_feel": "clean centre dividing line"
        },
        "social_proof": {
            "name": "Close-up Social Proof",
            "description": "5-star review close-up for trust signals",
            "shot_type": "Close-up",
            "subject": "smartphone screen showing a 5-star Google review",
            "scene": "clean background, soft bokeh, text on screen partially visible",
            "emotion": "trust signal visual",
            "brand_feel": "positive review about HVAC service"
        }
    }
    
    def __init__(self, skill_doc_manager: Optional[SkillDocumentManager] = None):
        """Initialize the image prompt generator.
        
        Args:
            skill_doc_manager: Optional SkillDocumentManager instance
        """
        self.skill_doc_manager = skill_doc_manager or SkillDocumentManager()
    
    def generate_prompt(
        self,
        archetype: str = "relief_shot",
        season: Optional[str] = None,
        location: Optional[str] = None,
        service: Optional[str] = None,
        customizations: Optional[Dict] = None
    ) -> str:
        """Generate an HVAC-specific image prompt.
        
        Args:
            archetype: Archetype name (relief_shot, trusted_technician, etc.)
            season: Season (summer, winter, spring, fall)
            location: City/location (phoenix, dallas, atlanta, etc.)
            service: HVAC service type
            customizations: Additional custom prompt elements
            
        Returns:
            Generated image prompt string
        """
        # Get archetype template
        template = self.ARCHETYPES.get(archetype.lower().replace(" ", "_"))
        if not template:
            template = self.ARCHETYPES["relief_shot"]  # Default
        
        # Build prompt components
        prompt_parts = []
        
        # Shot type
        prompt_parts.append(template["shot_type"])
        
        # Subject
        prompt_parts.append(template["subject"])
        
        # Scene with seasonal adjustments
        scene = template["scene"]
        if season:
            seasonal = config.SEASONAL_PROMPTS.get(season.lower())
            if seasonal:
                scene = f"{scene}, {seasonal['add']}"
        
        # Location cues
        if location:
            location_cue = config.LOCATION_VISUAL_CUES.get(location.lower())
            if location_cue:
                scene = f"{scene}, {location_cue}"
        
        prompt_parts.append(scene)
        
        # Emotion
        prompt_parts.append(template["emotion"])
        
        # Brand feel
        prompt_parts.append(template["brand_feel"])
        
        # Add customizations
        if customizations:
            for key, value in customizations.items():
                prompt_parts.append(f"{key}: {value}")
        
        # Add technical style (always include)
        prompt_parts.append("Photorealistic, commercial photography, professional lighting, 8K detail")
        
        return ", ".join(prompt_parts)
    
    def generate_service_prompt(
        self,
        service: str,
        season: Optional[str] = None,
        location: Optional[str] = None,
        style: str = "problem_solution"
    ) -> str:
        """Generate a prompt tailored to a specific HVAC service.
        
        Args:
            service: HVAC service type (ac_repair, furnace_repair, etc.)
            season: Optional season
            location: Optional location
            style: Prompt style (problem_solution, relief, technician, social_proof)
            
        Returns:
            Generated image prompt
        """
        # Map services to archetypes
        service_archetype_map = {
            "ac_repair": "urgency_problem",
            "ac_installation": "relief_shot",
            "heating_repair": "urgency_problem",
            "heating_installation": "cozy_home",
            "furnace_repair": "urgency_problem",
            "furnace_installation": "cozy_home",
            "duct_cleaning": "trusted_technician",
            "maintenance": "trusted_technician",
            "emergency_service": "relief_shot",
            "air_quality": "relief_shot",
        }
        
        archetype = service_archetype_map.get(service.lower(), "relief_shot")
        
        # Determine season if not provided
        if not season:
            season = self._infer_season_from_service(service)
        
        return self.generate_prompt(
            archetype=archetype,
            season=season,
            location=location,
            service=service
        )
    
    def _infer_season_from_service(self, service: str) -> Optional[str]:
        """Infer appropriate season from service type."""
        season_map = {
            "ac_repair": "summer",
            "ac_installation": "summer",
            "heating_repair": "winter",
            "heating_installation": "winter",
            "furnace_repair": "winter",
            "furnace_installation": "winter",
            "maintenance": "spring",
        }
        return season_map.get(service.lower())
    
    def generate_batch(
        self,
        services: List[str],
        season: Optional[str] = None,
        location: Optional[str] = None
    ) -> List[Dict]:
        """Generate multiple prompts for A/B testing.
        
        Args:
            services: List of HVAC services
            season: Optional season
            location: Optional location
            
        Returns:
            List of prompt dictionaries with metadata
        """
        prompts = []
        
        for i, service in enumerate(services):
            # Cycle through archetypes for variety
            archetype_list = list(self.ARCHETYPES.keys())
            archetype = archetype_list[i % len(archetype_list)]
            
            prompt = self.generate_service_prompt(
                service=service,
                season=season,
                location=location,
                style="problem_solution"
            )
            
            prompts.append({
                "id": f"prompt_{i+1}",
                "service": service,
                "archetype": archetype,
                "archetype_name": self.ARCHETYPES[archetype]["name"],
                "prompt": prompt,
                "season": season,
                "location": location
            })
        
        return prompts
    
    def get_archetype_info(self, archetype: Optional[str] = None) -> Dict:
        """Get archetype information.
        
        Args:
            archetype: Optional specific archetype name
            
        Returns:
            Archetype info dictionary or all archetypes
        """
        if archetype:
            return self.ARCHETYPES.get(archetype.lower().replace(" ", "_"), {})
        return self.ARCHETYPES
    
    def get_quality_score_criteria(self) -> Dict:
        """Get image quality scoring criteria from skill document."""
        return {
            "score_10": "Photorealistic, emotionally resonant, publication-ready",
            "score_8_9": "Professional, clean, would work in a real ad",
            "score_6_7": "Acceptable but generic — use only if nothing better generated",
            "below_6": "Reject — regenerate"
        }
    
    def validate_prompt(self, prompt: str) -> Dict:
        """Validate a prompt against quality guardrails.
        
        Args:
            prompt: Image prompt string
            
        Returns:
            Validation results
        """
        guardrails = self.skill_doc_manager.get_quality_guardrails()
        
        issues = []
        warnings = []
        
        # Check for required elements
        for required in guardrails["always_include"]:
            if required.lower() not in prompt.lower():
                issues.append(f"Missing required element: {required}")
        
        # Check for prohibited elements
        for prohibited in guardrails["never_include"]:
            if prohibited.lower() in prompt.lower():
                issues.append(f"Contains prohibited element: {prohibited}")
        
        # Warnings for potential improvements
        if "summer" in prompt.lower() and "hot" not in prompt.lower():
            warnings.append("Summer prompt may benefit from 'hot day' reference")
        
        if "winter" in prompt.lower() and "snow" not in prompt.lower():
            warnings.append("Winter prompt may benefit from snow visual")
        
        return {
            "valid": len(issues) == 0,
            "issues": issues,
            "warnings": warnings,
            "score": max(0, 10 - len(issues) * 2 - len(warnings))
        }

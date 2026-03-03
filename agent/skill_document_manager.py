"""Skill Document Manager - Reads and manages skill markdown files."""

import re
from pathlib import Path
from typing import Dict, List, Optional

from . import config


class SkillDocumentManager:
    """Manages skill document parsing and command extraction."""

    def __init__(self, paid_ads_path: Optional[Path] = None, image_prompt_path: Optional[Path] = None):
        """Initialize the skill document manager.
        
        Args:
            paid_ads_path: Path to PAID-ADS-SKILL.md
            image_prompt_path: Path to IMAGE-PROMPT-SKILL.md
        """
        self.paid_ads_path = paid_ads_path or config.PAID_ADS_SKILL_PATH
        self.image_prompt_path = image_prompt_path or config.IMAGE_PROMPT_SKILL_PATH
        self._paid_ads_content: Optional[str] = None
        self._image_prompt_content: Optional[str] = None

    def load_paid_ads_skill(self) -> str:
        """Load PAID-ADS-SKILL.md content."""
        if self._paid_ads_content is None:
            with open(self.paid_ads_path, 'r', encoding='utf-8') as f:
                self._paid_ads_content = f.read()
        return self._paid_ads_content

    def load_image_prompt_skill(self) -> str:
        """Load IMAGE-PROMPT-SKILL.md content."""
        if self._image_prompt_content is None:
            with open(self.image_prompt_path, 'r', encoding='utf-8') as f:
                self._image_prompt_content = f.read()
        return self._image_prompt_content

    def extract_command_mappings(self) -> Dict[str, str]:
        """Extract command mappings from PAID-ADS-SKILL.md.
        
        Returns:
            Dictionary mapping user inputs to skill sections
        """
        content = self.load_paid_ads_skill()
        
        # Find the COMMANDS REFERENCE table
        commands = {}
        in_commands_section = False
        
        for line in content.split('\n'):
            if 'COMMANDS REFERENCE' in line:
                in_commands_section = True
                continue
            if in_commands_section:
                if line.startswith('|') and '---' not in line:
                    parts = [p.strip() for p in line.split('|')]
                    if len(parts) >= 3 and parts[1] and parts[2]:
                        user_input = parts[1].strip('"')
                        skill_section = parts[2].strip()
                        commands[user_input] = skill_section
                elif line.strip() == '*' or line.startswith('#'):
                    break
                    
        return commands

    def extract_audit_checklist(self, platform: str) -> List[str]:
        """Extract audit checklist items for a specific platform.
        
        Args:
            platform: Platform name (google, meta, linkedin, tiktok)
            
        Returns:
            List of checklist items
        """
        content = self.load_paid_ads_skill()
        
        # Define platform section headers
        platform_headers = {
            "google": "## PART 2 — GOOGLE ADS AUDIT",
            "meta": "## PART 3 — META ADS AUDIT",
            "linkedin": "## PART 5 — LINKEDIN ADS AUDIT",
            "tiktok": "## PART 6 — TIKTOK ADS AUDIT",
        }
        
        header = platform_headers.get(platform.lower())
        if not header:
            return []
        
        # Extract section content
        lines = content.split('\n')
        in_section = False
        checklist = []
        
        for line in lines:
            if header in line:
                in_section = True
                continue
            if in_section:
                if line.startswith('## PART') or line.startswith('# 🎯'):
                    break
                if line.strip().startswith('- [ ]'):
                    checklist.append(line.strip())
                    
        return checklist

    def extract_archetypes(self) -> Dict[str, str]:
        """Extract HVAC image archetypes from IMAGE-PROMPT-SKILL.md.
        
        Returns:
            Dictionary mapping archetype names to prompt templates
        """
        content = self.load_image_prompt_skill()
        
        archetypes = {}
        current_archetype = None
        current_prompt = []
        in_archetypes = False
        
        for line in content.split('\n'):
            if 'HVAC AD IMAGE ARCHETYPES' in line:
                in_archetypes = True
                continue
            if in_archetypes:
                if line.startswith('### '):
                    if current_archetype and current_prompt:
                        archetypes[current_archetype] = '\n'.join(current_prompt).strip()
                    current_archetype = line.replace('### ', '').strip()
                    current_prompt = []
                elif current_archetype and line.strip():
                    if line.startswith('```'):
                        continue
                    current_prompt.append(line.strip())
                    
        # Save last archetype
        if current_archetype and current_prompt:
            archetypes[current_archetype] = '\n'.join(current_prompt).strip()
            
        return archetypes

    def extract_seasonal_adjustments(self) -> Dict[str, Dict[str, str]]:
        """Extract seasonal prompt adjustments from IMAGE-PROMPT-SKILL.md.
        
        Returns:
            Dictionary with seasonal adjustments
        """
        content = self.load_image_prompt_skill()
        
        # Use config as the source of truth for seasonal adjustments
        return config.SEASONAL_PROMPTS

    def extract_location_cues(self) -> Dict[str, str]:
        """Extract location visual cues from IMAGE-PROMPT-SKILL.md.
        
        Returns:
            Dictionary mapping cities to visual cues
        """
        # Use config as the source of truth for location cues
        return config.LOCATION_VISUAL_CUES

    def get_quality_guardrails(self) -> Dict[str, any]:
        """Extract quality guardrails from IMAGE-PROMPT-SKILL.md.
        
        Returns:
            Dictionary with quality requirements
        """
        return {
            "always_include": ["photorealistic", "commercial photography", "professional lighting"],
            "never_include": ["brand names or logos", "too many people (max 2-3)", "complex text in scene"],
            "min_quality_score": config.MIN_IMAGE_QUALITY_SCORE,
            "target_quality_score": config.TARGET_IMAGE_QUALITY_SCORE,
        }

    def extract_prompt_formula(self) -> str:
        """Extract the base prompt formula from IMAGE-PROMPT-SKILL.md.
        
        Returns:
            The prompt formula string
        """
        content = self.load_image_prompt_skill()
        
        for line in content.split('\n'):
            if 'PROMPT FORMULA' in line:
                continue
            if line.strip().startswith('[') and '+' in line:
                return line.strip()
                
        return "[SHOT TYPE] + [SUBJECT] + [SCENE/SETTING] + [EMOTION/MOOD] + [BRAND FEEL] + [TECHNICAL STYLE]"

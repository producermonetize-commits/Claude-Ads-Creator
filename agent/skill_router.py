"""Skill Router - Routes user requests to appropriate skill frameworks."""

import re
from typing import Dict, List, Optional, Tuple

from .skill_document_manager import SkillDocumentManager


class SkillRouter:
    """Routes user requests to the appropriate skill framework."""

    # Intent patterns mapped to skill sections
    INTENT_PATTERNS = {
        # Ad Audit intents
        "audit": ["audit", "review", "analyze", "check", "diagnose", "assess"],
        "platform_audit": ["google ads", "meta ads", "facebook ads", "linkedin ads", "tiktok ads"],
        
        # Performance analysis
        "cpa_issues": ["cpa", "cost per acquisition", "cost going up", "high cost", "expensive"],
        "learning_phase": ["learning phase", "learning limited", "learning"],
        "breakdown_effect": ["breakdown effect", "creative fatigue", "fatigue"],
        
        # Ad copy
        "ad_copy": ["ad copy", "write ad", "create ad", "ad text", "copywriting"],
        "score_ad": ["score this ad", "rate my ad", "evaluate ad", "assess this ad"],
        
        # Tracking
        "tracking": ["pixel", "tracking", "capi", "events", "ios 14"],
        
        # Strategy
        "budget": ["budget", "spend", "allocation", "bidding"],
        "strategy": ["strategy", "media plan", "campaign setup"],
        
        # HVAC specific
        "hvac": ["hvac", "heating", "cooling", "ac repair", "furnace", "air conditioning"],
        "local_service": ["local service", "local business", "near me"],
        
        # Competitor research
        "competitor": ["competitor", "ad library", "competitor research"],
        
        # Optimization
        "optimization": ["optimize", "optimization", "improve", "weekly", "routine"],
        
        # Image generation - must be before score_ad to catch "generate" first
        "image_generate": ["generate", "create image", "make image", "image prompt", "create picture"],
        "image_audit": ["score image", "assess image", "image quality"],
    }

    def __init__(self, skill_doc_manager: Optional[SkillDocumentManager] = None):
        """Initialize the skill router.
        
        Args:
            skill_doc_manager: Optional SkillDocumentManager instance
        """
        self.skill_doc_manager = skill_doc_manager or SkillDocumentManager()
        self._command_mappings = None

    @property
    def command_mappings(self) -> Dict[str, str]:
        """Get command mappings from skill document."""
        if self._command_mappings is None:
            self._command_mappings = self.skill_doc_manager.extract_command_mappings()
        return self._command_mappings

    def parse_intent(self, user_input: str) -> Tuple[str, List[str], Dict[str, str]]:
        """Parse user input to determine intent and extract entities.
        
        Args:
            user_input: Raw user input string
            
        Returns:
            Tuple of (primary_intent, entities, context)
        """
        user_input_lower = user_input.lower()
        
        # Detect primary intent
        primary_intent = self._detect_primary_intent(user_input_lower)
        
        # Extract entities
        entities = self._extract_entities(user_input_lower)
        
        # Build context
        context = {
            "original_input": user_input,
            "platform": self._detect_platform(user_input_lower),
            "hvac_service": self._detect_hvac_service(user_input_lower),
            "season": self._detect_season(user_input_lower),
            "location": self._detect_location(user_input_lower),
        }
        
        return primary_intent, entities, context

    def _detect_primary_intent(self, user_input: str) -> str:
        """Detect the primary intent from user input.
        
        Priority order: image_generate > score_ad > others
        Uses word boundary matching to avoid partial matches.
        """
        import re
        
        # Priority intents that should be checked first (order matters!)
        priority_intents = ["tracking", "image_generate", "score_ad", "budget", "audit"]
        
        # Check priority intents first
        for intent in priority_intents:
            if intent in self.INTENT_PATTERNS:
                for keyword in self.INTENT_PATTERNS[intent]:
                    # Use word boundary matching for keywords >= 4 chars
                    if len(keyword) >= 4:
                        pattern = r'\b' + re.escape(keyword) + r'\b'
                        if re.search(pattern, user_input, re.IGNORECASE):
                            return intent
                    elif keyword in user_input:
                        return intent
        
        # Then check all other intents
        for intent, keywords in self.INTENT_PATTERNS.items():
            if intent in priority_intents:
                continue
            for keyword in keywords:
                # Use word boundary matching for keywords >= 4 chars
                if len(keyword) >= 4:
                    pattern = r'\b' + re.escape(keyword) + r'\b'
                    if re.search(pattern, user_input, re.IGNORECASE):
                        return intent
                elif keyword in user_input:
                    return intent
        return "unknown"

    def _detect_platform(self, user_input: str) -> Optional[str]:
        """Detect ad platform from user input."""
        platforms = {
            "google": ["google ads", "google", "search ads", "search"],
            "meta": ["meta ads", "facebook ads", "fb ads", "facebook", "instagram ads"],
            "linkedin": ["linkedin ads", "linkedin"],
            "tiktok": ["tiktok ads", "tiktok"],
        }
        
        for platform, keywords in platforms.items():
            for keyword in keywords:
                if keyword in user_input:
                    return platform
        return None

    def _detect_hvac_service(self, user_input: str) -> Optional[str]:
        """Detect HVAC service type from user input."""
        services = {
            "ac_repair": ["ac repair", "a/c repair", "air conditioning repair", "cooling repair"],
            "ac_installation": ["ac install", "a/c install", "ac replacement", "new ac"],
            "heating_repair": ["heating repair", "heat repair", "heater repair"],
            "heating_installation": ["heating install", "heat install", "new furnace"],
            "furnace_repair": ["furnace repair", "furnace fix"],
            "furnace_installation": ["furnace install", "new furnace"],
            "duct_cleaning": ["duct cleaning", "air duct cleaning"],
            "maintenance": ["maintenance", "tune-up", "annual service", "check-up"],
            "emergency_service": ["emergency", "24/7", "same day", "urgent"],
            "air_quality": ["air quality", "indoor air", "purifier", "filter"],
        }
        
        for service, keywords in services.items():
            for keyword in keywords:
                if keyword in user_input:
                    return service
        return None

    def _detect_season(self, user_input: str) -> Optional[str]:
        """Detect season from user input."""
        seasons = {
            "summer": ["summer", "hot", "heat", "ac", "cooling"],
            "winter": ["winter", "cold", "heating", "furnace"],
            "spring": ["spring", "allergy", "tune-up"],
            "fall": ["fall", "autumn", "preparing for winter"],
        }
        
        for season, keywords in seasons.items():
            for keyword in keywords:
                if keyword in user_input:
                    return season
        return None

    def _detect_location(self, user_input: str) -> Optional[str]:
        """Detect location from user input."""
        cities = ["phoenix", "dallas", "atlanta", "houston", "chicago", "denver", "los angeles", "new york"]
        
        for city in cities:
            if city in user_input:
                return city
        return None

    def _extract_entities(self, user_input: str) -> List[str]:
        """Extract key entities from user input."""
        entities = []
        
        # Extract numbers (budgets, percentages, etc.)
        numbers = re.findall(r'\$[\d,]+|[\d,]+%', user_input)
        entities.extend(numbers)
        
        return entities

    def get_skill_section(self, intent: str, context: Dict) -> str:
        """Get the appropriate skill section based on intent and context.
        
        Args:
            intent: Detected user intent
            context: Context dictionary with platform, location, etc.
            
        Returns:
            Skill section name or path to relevant documentation
        """
        # Map intents to skill sections
        intent_to_section = {
            "audit": "Part 1 + platform-specific Part",
            "cpa_issues": "Part 3.2 (Breakdown Effect) + Part 7",
            "learning_phase": "Part 3.1",
            "ad_copy": "Part 4 (scoring framework + hooks)",
            "tracking": "Part 3.4",
            "budget": "Part 7",
            "hvac": "Part 8",
            "competitor": "Part 9",
            "optimization": "Part 10",
            "score_ad": "Part 4",
            "image_generate": "IMAGE-PROMPT-SKILL - HVAC AD IMAGE ARCHETYPES",
        }
        
        section = intent_to_section.get(intent, "Unknown - please clarify your request")
        
        # Add platform context if available
        platform = context.get("platform")
        if platform and intent in ["audit", "cpa_issues", "learning_phase"]:
            if platform == "google":
                section = "Part 1 + Part 2 (Google Ads)"
            elif platform == "meta":
                section = "Part 1 + Part 3 (Meta Ads)"
            elif platform == "linkedin":
                section = "Part 1 + Part 5 (LinkedIn Ads)"
            elif platform == "tiktok":
                section = "Part 1 + Part 6 (TikTok Ads)"
                
        return section

    def route(self, user_input: str) -> Dict:
        """Route user request to appropriate skill framework.
        
        Args:
            user_input: Raw user input string
            
        Returns:
            Dictionary with routing decisions and context
        """
        intent, entities, context = self.parse_intent(user_input)
        skill_section = self.get_skill_section(intent, context)
        
        return {
            "intent": intent,
            "entities": entities,
            "context": context,
            "skill_section": skill_section,
            "requires_audit": intent in ["audit", "cpa_issues", "learning_phase", "tracking"],
            "requires_image_generation": intent in ["image_generate"],
            "requires_ad_copy": intent in ["ad_copy", "score_ad"],
        }

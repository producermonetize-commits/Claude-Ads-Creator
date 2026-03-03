"""HVAC Ads Agent - Main orchestrator for autonomous ad management."""

import json
from typing import Dict, List, Optional
from datetime import datetime

from .skill_router import SkillRouter
from .ad_audit_engine import AdAuditEngine
from .image_prompt_generator import ImagePromptGenerator
from .ghl_scheduler import GHLScheduler
from .image_generator import ImageGenerator, ImageGeneratorEngine
from .skill_document_manager import SkillDocumentManager
from . import config


class HVACAdsAgent:
    """Autonomous HVAC ads manager agent.
    
    Executes ad management tasks using PAID-ADS-SKILL and IMAGE-PROMPT-SKILL
    frameworks, with GHL scheduling integration and image generation capabilities.
    """
    
    def __init__(self, config_override: Optional[Dict] = None):
        """Initialize the HVAC Ads Agent.
        
        Args:
            config_override: Optional configuration overrides
        """
        # Initialize components
        self.skill_doc_manager = SkillDocumentManager()
        self.skill_router = SkillRouter(self.skill_doc_manager)
        self.ad_audit_engine = AdAuditEngine(self.skill_doc_manager)
        self.image_prompt_generator = ImagePromptGenerator(self.skill_doc_manager)
        
        # Initialize with config or overrides
        ghl_api_key = config_override.get("ghl_api_key", config.GHL_API_KEY) if config_override else config.GHL_API_KEY
        ghl_location_id = config_override.get("ghl_location_id", config.GHL_LOCATION_ID) if config_override else config.GHL_LOCATION_ID
        self.ghl_scheduler = GHLScheduler(ghl_api_key, ghl_location_id)
        
        # Image generator
        generator = config_override.get("image_generator", config.IMAGE_GENERATOR) if config_override else config.IMAGE_GENERATOR
        engine = ImageGeneratorEngine.WAVESPEED if generator == "wavespeed" else ImageGeneratorEngine.NANOBANANA
        image_api_key = config_override.get("wavespeed_api_key", config.WAVESPEED_API_KEY) if config_override else config.WAVESPEED_API_KEY
        
        self.image_generator = ImageGenerator(image_api_key, engine)
        
        # Session state
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.conversation_history: List[Dict] = []
    
    def process_request(self, user_input: str) -> Dict:
        """Process a user request and route to appropriate handler.
        
        Args:
            user_input: Raw user input string
            
        Returns:
            Response dictionary
        """
        # Add to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_input,
            "timestamp": datetime.now().isoformat()
        })
        
        # Route the request
        routing = self.skill_router.route(user_input)
        
        # Process based on intent
        response = self._execute_intent(routing, user_input)
        
        # Add to conversation history
        self.conversation_history.append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.now().isoformat()
        })
        
        return response
    
    def _execute_intent(self, routing: Dict, user_input: str) -> Dict:
        """Execute the appropriate action based on routed intent.
        
        Args:
            routing: Routing decision from SkillRouter
            user_input: Original user_input
            
        Returns:
            Execution result
        """
        intent = routing["intent"]
        context = routing["context"]
        
        # Handle different intents - check specific intents before generic requires_*
        if intent == "tracking":
            return self._handle_tracking_audit(routing, user_input)
        
        elif intent == "image_generate":
            return self._handle_image_generation(routing, user_input)
        
        elif intent == "ad_copy":
            return self._handle_ad_copy(routing, user_input)
        
        elif intent == "budget":
            return self._handle_budget_strategy(routing, user_input)
        
        elif intent == "optimization":
            return self._handle_optimization(routing, user_input)
        
        elif intent == "competitor":
            return self._handle_competitor_research(routing, user_input)
        
        elif intent == "audit" or routing.get("requires_audit"):
            return self._handle_audit(routing, user_input)
        
        else:
            return {
                "success": False,
                "message": f"Could not understand request. Try: 'audit my Google ads', 'generate image for AC repair', or 'help'",
                "intent": intent,
                "context": context
            }
    
    def _handle_audit(self, routing: Dict, user_input: str) -> Dict:
        """Handle ad audit requests."""
        platform = routing["context"].get("platform") or "google"
        
        if platform == "google":
            audit_results = self.ad_audit_engine.audit_google_ads()
        elif platform == "meta":
            audit_results = self.ad_audit_engine.audit_meta_ads()
        elif platform == "linkedin":
            audit_results = self.ad_audit_engine.audit_linkedin_ads()
        elif platform == "tiktok":
            audit_results = self.ad_audit_engine.audit_tiktok_ads()
        else:
            # Default to Google
            audit_results = self.ad_audit_engine.audit_google_ads()
        
        # Check if HVAC-specific
        if routing["context"].get("hvac_service"):
            hvac_results = self.ad_audit_engine.audit_hvac_local_service(platform)
            audit_results["hvac_specific"] = hvac_results
        
        # Generate report
        report = self.ad_audit_engine.generate_audit_report(audit_results)
        
        return {
            "success": True,
            "type": "audit",
            "platform": platform,
            "results": audit_results,
            "report": report
        }
    
    def _handle_image_generation(self, routing: Dict, user_input: str) -> Dict:
        """Handle image generation requests."""
        context = routing["context"]
        
        # Determine service, season, location
        service = context.get("hvac_service")
        season = context.get("season")
        location = context.get("location")
        
        # Generate prompt
        if service:
            prompt = self.image_prompt_generator.generate_service_prompt(
                service=service,
                season=season,
                location=location
            )
        else:
            # Default archetype
            prompt = self.image_prompt_generator.generate_prompt(
                archetype="relief_shot",
                season=season,
                location=location
            )
        
        # Validate prompt
        validation = self.image_prompt_generator.validate_prompt(prompt)
        
        # Generate image (if configured)
        generation_result = self.image_generator.generate_hvac_image(
            prompt=prompt,
            archetype=service or "relief_shot"
        )
        
        return {
            "success": True,
            "type": "image_generation",
            "prompt": prompt,
            "validation": validation,
            "generation": generation_result,
            "service": service,
            "season": season,
            "location": location
        }
    
    def _handle_ad_copy(self, routing: Dict, user_input: str) -> Dict:
        """Handle ad copy requests."""
        # This would use Part 4 of PAID-ADS-SKILL for ad copy frameworks
        return {
            "success": True,
            "type": "ad_copy",
            "message": "Ad copy generation",
            "framework": "Part 4 - Ad Copy Scoring Framework",
            "awareness_levels": [
                "Unaware - Lead with pattern interrupt",
                "Problem Aware - Agitate the pain",
                "Solution Aware - Differentiate mechanism",
                "Product Aware - Overcome objection",
                "Most Aware - Loyalty offer"
            ],
            "note": "Provide more details about your business, offer, and target audience for custom ad copy"
        }
    
    def _handle_budget_strategy(self, routing: Dict, user_input: str) -> Dict:
        """Handle budget strategy requests."""
        return {
            "success": True,
            "type": "budget_strategy",
            "framework": "Part 7 - Budget & Bidding Strategy",
            "funnel_allocation": {
                "TOF_awareness": "20%",
                "MOF_consideration": "30%",
                "BOF_conversion": "50%"
            },
            "bidding_decision_tree": "See Part 7 for detailed bidding decision tree",
            "note": "Provide your current CPA, conversion volume, and business goals for personalized recommendations"
        }
    
    def _handle_optimization(self, routing: Dict, user_input: str) -> Dict:
        """Handle optimization requests."""
        return {
            "success": True,
            "type": "optimization",
            "framework": "Part 10 - Weekly Optimization Workflow",
            "schedule": {
                "monday": "Budget pacing, disapproved ads, search terms",
                "wednesday": "CPA review, Learning Phase check, creative performance",
                "friday": "Wasted spend report, negatives, competitor check, weekly summary",
                "monthly": "Creative refresh, audience health, budget reallocation, landing page review"
            },
            "benchmarks": config.PAID_ADS_SKILL_PATH  # Reference to skill doc
        }
    
    def _handle_competitor_research(self, routing: Dict, user_input: str) -> Dict:
        """Handle competitor research requests."""
        return {
            "success": True,
            "type": "competitor_research",
            "framework": "Part 9 - Competitor Research",
            "instructions": [
                "1. Go to facebook.com/ads/library",
                "2. Search competitor brand name",
                "3. Filter to active ads only",
                "4. Record: creative format, hook copy, offer, CTA, duration"
            ],
            "analysis_framework": {
                "columns": ["Competitor", "Top Format", "Dominant Offer", "Hook Theme", "Gap/Opportunity"]
            },
            "insight_rule": "If all competitors use % discount → test dollar amount or free gift"
        }
    
    def _handle_tracking_audit(self, routing: Dict, user_input: str) -> Dict:
        """Handle tracking/pixel audit requests."""
        context = routing["context"]
        platform = context.get("platform", "meta")
        
        return {
            "success": True,
            "type": "tracking_audit",
            "platform": platform,
            "framework": "Part 3.4 - Meta Pixel & CAPI Audit" if platform == "meta" else "Part 2.8 - Google Conversion Tracking",
            "ios_impact": "~80-90% of iOS users opt out of tracking. Without CAPI, you're likely missing 30-60% of conversions.",
            "checks": {
                "pixel_installed": "Verify in Events Manager",
                "capi_implemented": "Server-side CAPI required",
                "deduplication": "event_id set to prevent double-counting",
                "event_match_quality": "Score ≥ 6.0 (aim for 7+)"
            }
        }
    
    def get_help(self) -> Dict:
        """Get help information about available commands."""
        return {
            "success": True,
            "type": "help",
            "available_commands": [
                {"command": "audit my [platform] ads", "description": "Run a comprehensive ad account audit"},
                {"command": "generate image for [service]", "description": "Generate an HVAC ad image prompt"},
                {"command": "why is my CPA going up", "description": "Diagnose CPA/performance issues"},
                {"command": "check my pixel/tracking", "description": "Audit tracking setup"},
                {"command": "budget strategy", "description": "Get budget allocation recommendations"},
                {"command": "HVAC/local service client", "description": "Get HVAC-specific best practices"},
                {"command": "competitor research", "description": "Get competitor analysis framework"},
                {"command": "weekly optimization", "description": "Get weekly optimization schedule"},
                {"command": "score this ad", "description": "Score ad copy using the framework"}
            ],
            "examples": [
                "audit my Google ads",
                "generate image for AC repair",
                "audit my meta ads for an HVAC company",
                "why is my CPA so high"
            ]
        }
    
    def get_session_info(self) -> Dict:
        """Get current session information."""
        return {
            "session_id": self.session_id,
            "started_at": self.conversation_history[0]["timestamp"] if self.conversation_history else None,
            "message_count": len(self.conversation_history),
            "ghl_connected": self.ghl_scheduler.is_connected,
            "image_generator_configured": self.image_generator.is_configured
        }
    
    def run_cli(self):
        """Run the agent in interactive CLI mode."""
        print("=" * 60)
        print("HVAC Ads Manager Agent")
        print("Powered by PAID-ADS-SKILL & IMAGE-PROMPT-SKILL")
        print("=" * 60)
        print()
        print("Type 'help' for available commands, 'quit' to exit")
        print()
        
        while True:
            try:
                user_input = input("> ")
                
                if user_input.lower() in ["quit", "exit", "q"]:
                    print("Goodbye!")
                    break
                
                if user_input.lower() == "help":
                    response = self.get_help()
                    print(json.dumps(response, indent=2))
                    continue
                
                if user_input.lower() == "session":
                    print(json.dumps(self.get_session_info(), indent=2))
                    continue
                
                response = self.process_request(user_input)
                print(json.dumps(response, indent=2))
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")


def main():
    """Main entry point for CLI."""
    agent = HVACAdsAgent()
    agent.run_cli()


if __name__ == "__main__":
    main()

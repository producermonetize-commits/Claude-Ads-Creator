"""Ad Audit Engine - Executes platform-specific audits using PAID-ADS-SKILL frameworks."""

from typing import Dict, List, Optional
from datetime import datetime

from .skill_document_manager import SkillDocumentManager
from . import config


class AuditCategory:
    """Represents an audit category with score and items."""
    
    def __init__(self, name: str, max_score: int = 10):
        self.name = name
        self.max_score = max_score
        self.score = max_score  # Start at max, deduct for issues
        self.items: List[Dict] = []
        self.priority = "Medium"
    
    def add_item(self, item: str, status: str = "unchecked", note: str = ""):
        """Add an audit item.
        
        Args:
            item: Checklist item text
            status: Status (checked, unchecked, issue, n/a)
            note: Additional notes
        """
        self.items.append({
            "item": item,
            "status": status,
            "note": note
        })
    
    def get_score(self) -> float:
        """Calculate category score."""
        if not self.items:
            return self.max_score
        
        checked_count = sum(1 for item in self.items if item["status"] == "checked")
        total_count = sum(1 for item in self.items if item["status"] != "n/a")
        
        if total_count == 0:
            return self.max_score
            
        return (checked_count / total_count) * self.max_score


class AdAuditEngine:
    """Executes platform-specific ad audits using PAID-ADS-SKILL frameworks."""
    
    def __init__(self, skill_doc_manager: Optional[SkillDocumentManager] = None):
        """Initialize the ad audit engine.
        
        Args:
            skill_doc_manager: Optional SkillDocumentManager instance
        """
        self.skill_doc_manager = skill_doc_manager or SkillDocumentManager()
    
    def audit_google_ads(self, account_data: Optional[Dict] = None) -> Dict:
        """Execute a comprehensive Google Ads audit using the 190-check framework.
        
        Args:
            account_data: Optional account data for automated checks
            
        Returns:
            Audit results dictionary
        """
        categories = {
            "Account Structure": AuditCategory("Account Structure", 10),
            "Campaign Settings": AuditCategory("Campaign Settings", 10),
            "Keywords": AuditCategory("Keywords", 10),
            "Ad Copy": AuditCategory("Ad Copy", 10),
            "Extensions": AuditCategory("Extensions", 10),
            "Bidding & Budget": AuditCategory("Bidding & Budget", 10),
            "Audiences": AuditCategory("Audiences", 10),
            "Conversion Tracking": AuditCategory("Conversion Tracking", 10),
        }
        
        # 2.1 Account Structure
        categories["Account Structure"].add_item("Campaign naming convention is consistent and descriptive")
        categories["Account Structure"].add_item("No duplicate keywords across campaigns")
        categories["Account Structure"].add_item("Search, Shopping, Display, YouTube in separate campaigns")
        categories["Account Structure"].add_item("Brand vs. non-brand campaigns separated")
        categories["Account Structure"].add_item("Each campaign has a single, clear objective")
        categories["Account Structure"].add_item("Ad groups contain tightly themed keyword clusters (≤20 keywords)")
        categories["Account Structure"].add_item("Max 3-5 ad groups per campaign")
        
        # 2.2 Campaign Settings
        categories["Campaign Settings"].add_item("Search partners enabled/disabled intentionally")
        categories["Campaign Settings"].add_item("Display network OFF for pure Search campaigns")
        categories["Campaign Settings"].add_item("Location targeting: target only, not presence OR interest")
        categories["Campaign Settings"].add_item("Ad rotation: optimized, not even rotation")
        categories["Campaign Settings"].add_item("Conversion tracking confirmed firing correctly")
        categories["Campaign Settings"].add_item("Attribution model reviewed and set intentionally")
        categories["Campaign Settings"].add_item("Auction insights reviewed monthly")
        
        # 2.3 Keywords
        categories["Keywords"].add_item("Match types are intentional")
        categories["Keywords"].add_item("Search term report reviewed weekly")
        categories["Keywords"].add_item("Negative keyword lists in place")
        categories["Keywords"].add_item("Low-impression keywords paused")
        categories["Keywords"].add_item("Quality Scores < 5 flagged")
        categories["Keywords"].add_item("Keyword cannibalization audit run")
        
        # 2.4 Ad Copy
        categories["Ad Copy"].add_item("≥ 3 Responsive Search Ads (RSAs) per ad group")
        categories["Ad Copy"].add_item("All RSAs rated Good or Excellent")
        categories["Ad Copy"].add_item("Pinning used only when legally required")
        categories["Ad Copy"].add_item("All 15 headline slots filled")
        categories["Ad Copy"].add_item("All 4 description slots filled")
        categories["Ad Copy"].add_item("Top keywords in headline 1 or 2")
        categories["Ad Copy"].add_item("Clear, specific CTA in every description")
        
        # 2.5 Extensions
        categories["Extensions"].add_item("Sitelinks: ≥ 6 active")
        categories["Extensions"].add_item("Callouts: ≥ 8 covering proof points")
        categories["Extensions"].add_item("Structured snippets: ≥ 1")
        categories["Extensions"].add_item("Call extension active")
        categories["Extensions"].add_item("Image extensions in place")
        categories["Extensions"].add_item("Lead form extension considered")
        categories["Extensions"].add_item("Promotion extensions used during sales")
        
        # 2.6 Bidding & Budget
        categories["Bidding & Budget"].add_item("Smart Bidding only when ≥ 30 conversions/month")
        categories["Bidding & Budget"].add_item("Target CPA/ROAS based on actual data")
        categories["Bidding & Budget"].add_item("Budget pacing optimal")
        categories["Bidding & Budget"].add_item("Bid adjustments reviewed quarterly")
        categories["Bidding & Budget"].add_item("Portfolio bid strategies used appropriately")
        
        # 2.7 Audiences
        categories["Audiences"].add_item("Remarketing lists attached to all Search campaigns")
        categories["Audiences"].add_item("Audience bid adjustments set for high-intent")
        categories["Audiences"].add_item("Customer Match list uploaded")
        categories["Audiences"].add_item("Similar audiences reviewed")
        categories["Audiences"].add_item("In-market audiences in Observation mode")
        
        # 2.8 Conversion Tracking
        categories["Conversion Tracking"].add_item("Google tag firing on every page")
        categories["Conversion Tracking"].add_item("Primary conversion action = most valuable")
        categories["Conversion Tracking"].add_item("Micro-conversions in Secondary only")
        categories["Conversion Tracking"].add_item("No duplicate conversion actions")
        categories["Conversion Tracking"].add_item("Import from Google Analytics 4 active")
        categories["Conversion Tracking"].add_item("Enhanced conversions enabled")
        
        return self._compile_audit_results("Google Ads", categories)
    
    def audit_meta_ads(self, account_data: Optional[Dict] = None) -> Dict:
        """Execute a comprehensive Meta Ads audit.
        
        Args:
            account_data: Optional account data for automated checks
            
        Returns:
            Audit results dictionary
        """
        categories = {
            "Learning Phase": AuditCategory("Learning Phase", 10),
            "Campaign Structure": AuditCategory("Campaign Structure", 10),
            "Meta Pixel & CAPI": AuditCategory("Meta Pixel & CAPI", 10),
            "Creative & Fatigue": AuditCategory("Creative & Fatigue", 10),
            "Advantage+ Shopping": AuditCategory("Advantage+ Shopping", 10),
            "Audience Targeting": AuditCategory("Audience Targeting", 10),
        }
        
        # 3.1 Learning Phase
        categories["Learning Phase"].add_item("Budget ≥ $50/day OR ≥ 5–10× target CPA")
        categories["Learning Phase"].add_item("≥ 50 optimization events within 7 days")
        categories["Learning Phase"].add_item("NO edits within first 7 days")
        categories["Learning Phase"].add_item("If Learning Limited: consolidate, raise budget")
        categories["Learning Phase"].add_item("Lifetime or 7-day rolling budget used")
        
        # 3.2 Breakdown Effect
        categories["Learning Phase"].add_item("Early CPA vs. lifetime CPA comparison done")
        categories["Learning Phase"].add_item("Creative performance reviewed after ≥ 500 impressions")
        
        # 3.3 Campaign Structure
        categories["Campaign Structure"].add_item("≤ 3 campaigns per funnel stage")
        categories["Campaign Structure"].add_item("No over-fragmentation")
        categories["Campaign Structure"].add_item("Advantage+ Shopping Campaign (ASC) set up")
        categories["Campaign Structure"].add_item("CBO preferred over ABO")
        categories["Campaign Structure"].add_item("Retargeting excluded from prospecting")
        categories["Campaign Structure"].add_item("Broad targeting tested alongside interest")
        
        # 3.4 Meta Pixel & CAPI
        categories["Meta Pixel & CAPI"].add_item("Pixel fires on all pages")
        categories["Meta Pixel & CAPI"].add_item("CAPI implemented server-side")
        categories["Meta Pixel & CAPI"].add_item("Deduplication event_id set")
        categories["Meta Pixel & CAPI"].add_item("Aggregated Event Measurement configured")
        categories["Meta Pixel & CAPI"].add_item("Domain verified in Business Manager")
        categories["Meta Pixel & CAPI"].add_item("Event Match Quality score ≥ 6.0")
        
        # 3.5 Creative & Fatigue
        categories["Creative & Fatigue"].add_item("Creatives refreshed every 4–6 weeks")
        categories["Creative & Fatigue"].add_item("3–4 different creative angles running")
        categories["Creative & Fatigue"].add_item("Static + video + carousel all tested")
        categories["Creative & Fatigue"].add_item("Meta Ad Library checked monthly")
        
        # 3.6 ASC
        categories["Advantage+ Shopping"].add_item("Budget ≥ $50/day minimum")
        categories["Advantage+ Shopping"].add_item("Existing customer audience configured")
        categories["Advantage+ Shopping"].add_item("New customer budget cap 80–85%")
        categories["Advantage+ Shopping"].add_item("Creative: ≥ 5 assets minimum")
        categories["Advantage+ Shopping"].add_item("Optimize for Purchase")
        
        return self._compile_audit_results("Meta Ads", categories)
    
    def audit_linkedin_ads(self, account_data: Optional[Dict] = None) -> Dict:
        """Execute a LinkedIn Ads audit.
        
        Args:
            account_data: Optional account data for automated checks
            
        Returns:
            Audit results dictionary
        """
        categories = {
            "Audience Targeting": AuditCategory("Audience Targeting", 10),
            "Campaign Setup": AuditCategory("Campaign Setup", 10),
            "Lead Generation": AuditCategory("Lead Generation", 10),
            "Bidding": AuditCategory("Bidding", 10),
        }
        
        # Part 5 - LinkedIn Ads
        categories["Audience Targeting"].add_item("Matched Audiences uploaded")
        categories["Audience Targeting"].add_item("Audience size ≥ 50,000 minimum")
        categories["Audience Targeting"].add_item("Job title + seniority + company size layered")
        categories["Audience Targeting"].add_item("Frequency cap: 4 impressions/member/day max")
        
        categories["Campaign Setup"].add_item("Lead Gen Forms preferred over landing page")
        categories["Campaign Setup"].add_item("Thought Leader Ads tested")
        categories["Campaign Setup"].add_item("Document Ads tested")
        
        categories["Bidding"].add_item("CPM bidding for awareness")
        categories["Bidding"].add_item("Max Delivery for lead gen at scale")
        categories["Bidding"].add_item("Bid: start at suggested +20%")
        
        return self._compile_audit_results("LinkedIn Ads", categories)
    
    def audit_tiktok_ads(self, account_data: Optional[Dict] = None) -> Dict:
        """Execute a TikTok Ads audit.
        
        Args:
            account_data: Optional account data for automated checks
            
        Returns:
            Audit results dictionary
        """
        categories = {
            "Creative": AuditCategory("Creative", 10),
            "Tracking": AuditCategory("Tracking", 10),
            "Campaign Setup": AuditCategory("Campaign Setup", 10),
            "Performance": AuditCategory("Performance", 10),
        }
        
        # Part 6 - TikTok Ads
        categories["Creative"].add_item("Creative is native-feel: vertical, sound-on, fast hook")
        categories["Creative"].add_item("Hook rate target > 25%")
        categories["Creative"].add_item("Hold rate target > 15%")
        categories["Creative"].add_item("Fresh creatives every 7–14 days")
        
        categories["Tracking"].add_item("TikTok Pixel active")
        categories["Tracking"].add_item("Events API active")
        
        categories["Campaign Setup"].add_item("Smart+ campaigns tested")
        categories["Campaign Setup"].add_item("Spark Ads used")
        categories["Campaign Setup"].add_item("TikTok Shop integration considered")
        
        return self._compile_audit_results("TikTok Ads", categories)
    
    def audit_hvac_local_service(self, platform: str = "google", account_data: Optional[Dict] = None) -> Dict:
        """Execute HVAC-specific local service business audit.
        
        Args:
            platform: Ad platform (google, meta)
            account_data: Optional account data
            
        Returns:
            Audit results dictionary
        """
        categories = {
            "Campaign Architecture": AuditCategory("Campaign Architecture", 10),
            "Location Targeting": AuditCategory("Location Targeting", 10),
            "Keyword Strategy": AuditCategory("Keyword Strategy", 10),
            "Ad Extensions": AuditCategory("Ad Extensions", 10),
            "Landing Pages": AuditCategory("Landing Pages", 10),
        }
        
        # Part 8 - Local Service Business Template
        categories["Campaign Architecture"].add_item("Campaign 1: Brand (exact match, low budget)")
        categories["Campaign Architecture"].add_item("Campaign 2: Service Keywords - High Intent")
        categories["Campaign Architecture"].add_item("Campaign 3: Service Keywords - Research")
        categories["Campaign Architecture"].add_item("Campaign 4: Competitor (monitor ROI)")
        categories["Campaign Architecture"].add_item("Campaign 5: Remarketing")
        
        categories["Location Targeting"].add_item("Location radius matches actual service area")
        categories["Location Targeting"].add_item("Ad schedule: peaks Mon-Fri 7am-8pm")
        categories["Location Targeting"].add_item("Emergency keywords 24/7")
        
        categories["Keyword Strategy"].add_item("Seasonal keywords active")
        categories["Keyword Strategy"].add_item("Near me and location-modifier keywords included")
        categories["Keyword Strategy"].add_item("Negative keywords: DIY, how to fix, parts, jobs")
        
        categories["Ad Extensions"].add_item("Call tracking number in ad")
        categories["Ad Extensions"].add_item("Google call extension active")
        categories["Ad Extensions"].add_item("Local Service Ads (Google Guaranteed) set up")
        
        categories["Landing Pages"].add_item("Landing page matches ad exactly")
        
        return self._compile_audit_results(f"{platform.title()} - HVAC Local Service", categories)
    
    def _compile_audit_results(self, platform: str, categories: Dict[str, AuditCategory]) -> Dict:
        """Compile audit results into standard format.
        
        Args:
            platform: Platform name
            categories: Dictionary of audit categories
            
        Returns:
            Compiled audit results
        """
        # Calculate overall score
        total_score = sum(cat.get_score() for cat in categories.values())
        max_possible = sum(cat.max_score for cat in categories.values())
        overall_score = int((total_score / max_possible) * 100) if max_possible > 0 else 0
        
        # Build category scores
        category_scores = []
        critical_issues = []
        quick_wins = []
        
        for name, cat in categories.items():
            score = int(cat.get_score())
            priority = "High" if score < 5 else "Medium" if score < 8 else "Low"
            
            category_scores.append({
                "category": name,
                "score": f"{score}/10",
                "priority": priority
            })
            
            # Identify issues
            if score < 5:
                critical_issues.append({
                    "issue": f"{name} score is {score}/10",
                    "impact": "May significantly impact performance",
                    "fix": f"Review and address {name} checklist items"
                })
            elif score < 8:
                quick_wins.append({
                    "item": f"Improve {name}",
                    "effort": "~1 hour",
                    "impact": f"Could improve score from {score}/10 to higher"
                })
        
        return {
            "platform": platform,
            "period": "Last 30 days",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "overall_health_score": overall_score,
            "categories": category_scores,
            "critical_issues": critical_issues,
            "high_priority": [],
            "quick_wins": quick_wins,
            "30_day_plan": {
                "week_1": "Focus on critical issues",
                "week_2": "Address high priority items",
                "week_3": "Implement quick wins",
                "week_4": "Verify improvements and iterate"
            },
            "90_day_roadmap": {
                "month_1": "Stabilize account health",
                "month_2": "Optimize for performance",
                "month_3": "Scale winning campaigns"
            }
        }
    
    def generate_audit_report(self, audit_results: Dict, format: str = "markdown") -> str:
        """Generate formatted audit report.
        
        Args:
            audit_results: Audit results dictionary
            format: Output format (markdown, json)
            
        Returns:
            Formatted report string
        """
        if format == "json":
            import json
            return json.dumps(audit_results, indent=2)
        
        # Markdown format
        report = []
        report.append(f"# {audit_results['platform']} ACCOUNT AUDIT")
        report.append(f"Account: [name]   Period: {audit_results['period']}   Date: {audit_results['date']}")
        report.append("")
        report.append(f"### OVERALL HEALTH SCORE: {audit_results['overall_health_score']}/100")
        report.append("")
        report.append("| Category              | Score | Priority  |")
        report.append("|-----------------------|-------|-----------|")
        
        for cat in audit_results['categories']:
            report.append(f"| {cat['category']:<21} | {cat['score']:<5} | {cat['priority']:<9} |")
        
        report.append("")
        
        if audit_results['critical_issues']:
            report.append("### 🚨 CRITICAL ISSUES (Fix within 24h)")
            report.append("| Issue | Estimated Waste/Impact | Fix |")
            report.append("|-------|----------------------|-----|")
            for issue in audit_results['critical_issues']:
                report.append(f"| {issue['issue']} | {issue['impact']} | {issue['fix']} |")
            report.append("")
        
        if audit_results['quick_wins']:
            report.append("### ✅ QUICK WINS (< 1 hour each)")
            for win in audit_results['quick_wins']:
                report.append(f"- {win['item']} - {win['effort']}")
            report.append("")
        
        if audit_results['30_day_plan']:
            report.append("### 📅 30-DAY OPTIMIZATION PLAN")
            plan = audit_results['30_day_plan']
            report.append(f"Week 1: {plan.get('week_1', '')} | Week 2: {plan.get('week_2', '')} | Week 3: {plan.get('week_3', '')} | Week 4: {plan.get('week_4', '')}")
            report.append("")
        
        if audit_results['90_day_roadmap']:
            report.append("### 📅 90-DAY STRATEGIC ROADMAP")
            roadmap = audit_results['90_day_roadmap']
            report.append(f"Month 1: {roadmap.get('month_1', '')}")
            report.append(f"Month 2: {roadmap.get('month_2', '')}")
            report.append(f"Month 3: {roadmap.get('month_3', '')}")
        
        return "\n".join(report)

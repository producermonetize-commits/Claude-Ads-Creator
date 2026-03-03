# 🎯 PAID ADS MASTER SKILL
### Consolidated from: AgriciDaniel/claude-ads · mathiaschu/meta-ads-analyzer · labofideas/ads-skills · vickylalwani1995-boop/Claude-meta-ads-skills · amekala/ads-mcp · giorgioliapakis/meta-ads-cli

---

## ACTIVATION TRIGGERS

Use this skill when the user asks to:
- Audit, diagnose, or review any paid ad account (Google, Meta, LinkedIn, TikTok, YouTube, Microsoft)
- Analyze campaign performance, CPA, ROAS, CTR, CPM changes
- Write or score ad copy, hooks, or creative
- Fix Meta Learning Phase or "Learning Limited" issues
- Detect creative fatigue or Breakdown Effect problems
- Build a media plan, budget strategy, or bidding framework
- Research competitor ads via Meta Ad Library
- Audit pixel tracking, CAPI setup, or iOS 14.5+ data loss
- Plan strategy by business type: SaaS, eComm, local service, HVAC, etc.

---

## PART 1 — UNIVERSAL AUDIT FRAMEWORK

### Output Format (use for every audit)
```
## [PLATFORM] ACCOUNT AUDIT
Account: [name]   Period: [date range]   Date: [today]

### OVERALL HEALTH SCORE: [X/100]
| Category              | Score | Priority  |
|-----------------------|-------|-----------|
| Account Structure     | X/10  | High/Med  |
| Campaign Settings     | X/10  | High/Med  |
| Creative & Copy       | X/10  | High/Med  |
| Targeting / Audiences | X/10  | High/Med  |
| Conversion Tracking   | X/10  | High/Med  |
| Budget & Bidding      | X/10  | High/Med  |
| Landing Pages         | X/10  | High/Med  |

### 🚨 CRITICAL ISSUES (Fix within 24h)
| Issue | Estimated Waste/Impact | Fix |
|-------|----------------------|-----|

### ⚠️ HIGH PRIORITY (Fix this week)

### ✅ QUICK WINS (< 1 hour each)

### 📅 30-DAY OPTIMIZATION PLAN
Week 1: | Week 2: | Week 3: | Week 4:

### 📅 90-DAY STRATEGIC ROADMAP
```

---

## PART 2 — GOOGLE ADS AUDIT (190-Check Framework)

### 2.1 Account Structure
- [ ] Campaign naming convention is consistent and descriptive
- [ ] No duplicate keywords across campaigns competing with each other
- [ ] Search, Shopping, Display, YouTube are in separate campaigns
- [ ] Brand vs. non-brand campaigns are separated
- [ ] Each campaign has a single, clear objective
- [ ] Ad groups contain tightly themed keyword clusters (≤20 keywords)
- [ ] Max 3-5 ad groups per campaign for tight control

### 2.2 Campaign Settings
- [ ] Search partners enabled/disabled intentionally (check performance)
- [ ] Display network OFF for pure Search campaigns
- [ ] Location targeting: target only, not "presence OR interest"
- [ ] Ad rotation: optimized, not even rotation (unless A/B testing)
- [ ] Conversion tracking confirmed firing correctly on all campaigns
- [ ] Attribution model reviewed and set intentionally (data-driven preferred)
- [ ] Auction insights reviewed monthly

### 2.3 Keywords
- [ ] Match types are intentional — broad match only with Smart Bidding + strong negatives
- [ ] Search term report reviewed weekly; irrelevant terms excluded
- [ ] Negative keyword lists in place at account AND campaign level
- [ ] Low-impression keywords paused (< 10 impressions in 90 days)
- [ ] Quality Scores < 5 flagged for landing page / ad relevance fix
- [ ] Keyword cannibalization audit run

### 2.4 Ad Copy
- [ ] ≥ 3 Responsive Search Ads (RSAs) per ad group
- [ ] All RSAs rated "Good" or "Excellent" — fix "Poor" immediately
- [ ] Pinning used only when legally required (hurts performance)
- [ ] All 15 headline slots filled; all 4 description slots filled
- [ ] Top keywords appear in headline 1 or 2
- [ ] Clear, specific CTA in every description
- [ ] Unique value proposition visible above the fold

### 2.5 Extensions / Assets
- [ ] Sitelinks: ≥ 6 active, unique destinations, descriptions filled
- [ ] Callouts: ≥ 8 covering proof points, USPs, offers
- [ ] Structured snippets: ≥ 1 relevant to business type
- [ ] Call extension active (especially for local/service businesses)
- [ ] Image extensions in place for brand awareness
- [ ] Lead form extension considered for mobile lead gen
- [ ] Promotion extensions used during sales/seasonal periods

### 2.6 Bidding & Budget
- [ ] Smart Bidding only deployed when ≥ 30 conversions/month per campaign
- [ ] Target CPA/ROAS set based on actual historical data, not guesses
- [ ] Budget is not hitting 100% every day (leaving money on the table) OR
- [ ] Budget is hitting limits AND performance is good → increase or campaign consolidation
- [ ] Bid adjustments for device, location, schedule reviewed quarterly
- [ ] Portfolio bid strategies used for campaigns sharing the same conversion goal

### 2.7 Audiences & Remarketing
- [ ] Remarketing lists attached to all Search campaigns (RLSA)
- [ ] Audience bid adjustments set: +20-50% for high-intent site visitors
- [ ] Customer Match list uploaded and refreshed monthly
- [ ] Similar audiences / Optimized targeting reviewed
- [ ] In-market audiences attached in Observation mode (monitor, don't restrict)

### 2.8 Conversion Tracking
- [ ] Google tag firing on every page (verify in Tag Assistant)
- [ ] Primary conversion action = most valuable action only (usually Purchase or Lead)
- [ ] Micro-conversions (scroll, click) in Secondary only — never Primary
- [ ] No duplicate conversion actions inflating numbers
- [ ] Import from Google Analytics 4 confirmed active
- [ ] Enhanced conversions enabled (email hash matching)

---

## PART 3 — META ADS AUDIT

### 3.1 Learning Phase Diagnostics

**What it is:** The period during which Meta's algorithm explores delivery to find the best audience, placement, and creative combinations. Performance is volatile and typically worse.

**Status meanings:**
| Status | Meaning | Action |
|--------|---------|--------|
| Learning | Normal, collecting 50 optimization events | Do NOT edit — wait |
| Learning Limited | Mathematically unlikely to exit learning | Fix budget or consolidate |
| Active | Learning complete, performance stable | Optimize normally |

**Learning Phase Checklist:**
- [ ] Budget ≥ $50/day OR ≥ 5–10× target CPA per ad set
- [ ] ≥ 50 optimization events within 7 days of launch
- [ ] NO edits to budget, targeting, creative, or bid within first 7 days
- [ ] If "Learning Limited": consolidate ad sets, raise budget, simplify targeting
- [ ] Do NOT use daily budget as the limiter on high-volume campaigns — use lifetime or 7-day rolling budget for smoother delivery

**Key insight:** Every significant edit (new creative swap, targeting change, >20% budget increase) resets the learning clock to zero. Make changes infrequently and deliberately.

### 3.2 Breakdown Effect Diagnosis

**What it is:** A data distortion where early budget allocation to one creative inflates its apparent CPA advantage. The winning asset at low spend often loses its edge at scale because CPM rises with spend concentration.

**Diagnosis steps:**
1. Compare early CPA (first 20% of budget spent) vs. lifetime CPA per creative
2. If early winner now has highest CPA → Breakdown Effect confirmed
3. Reallocate: don't kill the "loser" early — give all assets room to reach statistical significance

**Prevention:**
- [ ] Use Advantage+ Creative where possible — Meta distributes more evenly
- [ ] Review creative performance only after ≥ 500 impressions AND ≥ 50 link clicks
- [ ] Do not kill creatives in first 72 hours based on CPA alone

### 3.3 Campaign Structure Audit
- [ ] ≤ 3 campaigns per funnel stage (TOF / MOF / BOF)
- [ ] No over-fragmentation: every ad set should get ≥ 50 conversions/week to stay out of learning
- [ ] Advantage+ Shopping Campaign (ASC) set up for eCommerce: existing customer cap 0–30%
- [ ] Campaign Budget Optimization (CBO) preferred over ABO for performance campaigns
- [ ] Retargeting audiences excluded from prospecting campaigns
- [ ] Broad targeting tested alongside interest targeting (broad often wins at scale)

### 3.4 Meta Pixel & CAPI Audit

**iOS 14.5+ Impact:** ~80–90% of iOS users opt out of tracking. Without CAPI, you're likely missing 30–60% of conversions.

```
## TRACKING HEALTH SCORECARD
Pixel installed:        [Y/N]  
Events firing:          Purchase / Lead / ViewContent / AddToCart / InitiateCheckout
CAPI implemented:       [Y/N]  
Deduplication key set:  [Y/N]  
Event Match Quality:    [Poor / OK / Good / Great]
Estimated data loss:    [X]%
```

- [ ] Pixel fires on all pages (verify in Events Manager)
- [ ] Conversions API (CAPI) implemented server-side
- [ ] Deduplication event_id set to prevent double-counting
- [ ] Aggregated Event Measurement: 8 events prioritized in correct order
- [ ] Domain verified in Business Manager
- [ ] Event Match Quality score ≥ 6.0 (aim for 7+)
- [ ] Hashed email/phone passed with every event where available

### 3.5 Creative Audit & Fatigue Detection

**Fatigue signals:**
- Frequency > 3.0 for cold audiences
- CTR declining 20%+ week-over-week
- CPM increasing 30%+ without volume change
- Hook rate (3-sec video views ÷ impressions) < 25%

**Creative refresh rules:**
- [ ] Refresh creatives every 4–6 weeks for evergreen campaigns
- [ ] 3–4 completely different creative angles running simultaneously
- [ ] Test: UGC vs. polished vs. demo vs. testimonial vs. problem/agitation
- [ ] Static + video + carousel all tested — don't assume one format wins
- [ ] Check Meta Ad Library for competitor creative patterns monthly

### 3.6 Advantage+ Shopping (ASC) Audit
- [ ] Budget ≥ $50/day minimum; ideally 10× target CPA
- [ ] Existing customer audience: email list + website purchasers (30-day)
- [ ] New customer budget cap: start at 80–85% (existing cap 15–20%)
- [ ] Creative: ≥ 5 assets minimum across formats
- [ ] Not forcing 0% existing customer cap unless purely acquisition-focused
- [ ] Optimize for Purchase, not AddToCart or InitiateCheckout
- [ ] Do not over-constrain with audience exclusions — trust the algorithm

---

## PART 4 — AD COPY SCORING FRAMEWORK

Score every ad across 6 dimensions (1–10 scale). Composite = weighted average.

| Dimension | Weight | What to evaluate |
|-----------|--------|-----------------|
| **1. Hook Strength** | 20% | First line / first 3 seconds. Stops scroll? Matches awareness level? |
| **2. Value Clarity** | 20% | Is the offer / benefit immediately obvious? No jargon. |
| **3. Audience Fit** | 15% | Does it speak in the audience's language? Addresses real pain point? |
| **4. CTA Strength** | 15% | Specific action requested? Creates urgency? Low-friction? |
| **5. Credibility** | 15% | Social proof, numbers, testimonials, guarantees? |
| **6. Visual/Format** | 15% | Does copy work with the creative format? Mobile-optimized? |

### Awareness Level Calibration (Schwartz Framework)
| Stage | Audience knows | Hook approach |
|-------|---------------|---------------|
| Unaware | Doesn't know they have a problem | Lead with pattern interrupt or relatable scenario |
| Problem Aware | Knows the problem, not the solution | Agitate the pain, speak their language |
| Solution Aware | Knows solutions exist, not yours | Differentiate your mechanism |
| Product Aware | Knows your product | Overcome objection, reinforce value |
| Most Aware | Loves you | Loyalty offer, upsell, referral |

### Hook Templates by Awareness Level
- **Unaware:** "Most [niche] owners don't know they're losing $X per [time period]..."
- **Problem Aware:** "Tired of [specific pain]? You're not alone."
- **Solution Aware:** "Unlike [category], [product] does [mechanism] without [trade-off]."
- **Product Aware:** "Still not sure? Here's what [social proof number] customers say."

---

## PART 5 — LINKEDIN ADS AUDIT (B2B Focus)

- [ ] Matched Audiences: upload customer list + website retargeting active
- [ ] Lead Gen Forms preferred over landing page for mobile (2–3× conversion rate)
- [ ] Thought Leader Ads tested (personal brand > company page CTR)
- [ ] Audience size ≥ 50,000 minimum (< 50k = restricted delivery)
- [ ] Job title + seniority + company size layered (not just one dimension)
- [ ] Frequency cap: 4 impressions/member/day maximum
- [ ] Test Document Ads for lead gen (high engagement, underutilized)
- [ ] CPM bidding for awareness; Max Delivery for lead gen at scale
- [ ] Bid: start at suggested bid +20%, reduce after learning

---

## PART 6 — TIKTOK ADS AUDIT

- [ ] Creative is native-feel: vertical, sound-on, fast hook (< 3 seconds)
- [ ] TikTok Pixel AND Events API both active
- [ ] Smart+ campaigns tested (TikTok's equivalent of Advantage+)
- [ ] Spark Ads used: boost organic content that already has engagement
- [ ] Video: hook rate target > 25% (3-sec views / impressions)
- [ ] Hold rate target > 15% (6-sec views / impressions for 15s+ videos)
- [ ] Fresh creatives every 7–14 days (TikTok fatigues faster than Meta)
- [ ] TikTok Shop integration considered for eCommerce

---

## PART 7 — BUDGET & BIDDING STRATEGY

### Budget Allocation by Funnel Stage (Starting Framework)
| Stage | Allocation | Campaign Type |
|-------|-----------|---------------|
| Top of Funnel (awareness) | 20% | Broad/interest prospecting, video views |
| Mid Funnel (consideration) | 30% | Engaged audience, content viewers |
| Bottom of Funnel (conversion) | 50% | Retargeting, high-intent, remarketing |

*Adjust based on attribution data — if TOF feeds qualified MOF, increase TOF.*

### Bidding Decision Tree
```
≥ 30 conversions/campaign/month?
├── YES → Smart Bidding (Target CPA or Target ROAS)
│         └── Set target at 20% above current actual CPA to start
│         └── Tighten over 4-week windows
└── NO  → Manual CPC or Maximize Clicks
          └── Build conversion history first
          └── Target CPA only once ≥ 50 conversions over 30 days
```

### Lifetime vs. Daily Budget
- **Daily budget:** Use for always-on campaigns where you want predictable daily spend
- **Lifetime/7-day rolling:** Preferred for performance campaigns — allows algorithm to concentrate spend on high-conversion hours/days
- **Rule:** If campaign is "Learning Limited" due to budget, switch to lifetime budget with same total allocation

---

## PART 8 — LOCAL SERVICE BUSINESS TEMPLATE (HVAC / HOME SERVICES)

### Campaign Architecture
```
Campaign 1: Brand (exact match, low budget, protect brand terms)
Campaign 2: Service Keywords - High Intent (e.g., "AC repair near me")
Campaign 3: Service Keywords - Research (e.g., "how much does AC repair cost")
Campaign 4: Competitor (bid on competitor names — monitor ROI carefully)
Campaign 5: Remarketing (site visitors 30-day, customer list exclusion)
```

### HVAC-Specific Checks
- [ ] Location targeting radius matches actual service area (not city-wide if you only serve suburbs)
- [ ] Ad schedule: peaks on Mon–Fri 7am–8pm; emergency keywords 24/7
- [ ] Seasonal keywords active: "AC tune-up" (spring), "furnace repair" (fall), "emergency heating" (winter)
- [ ] Call tracking number in ad + Google call extension active
- [ ] Local Service Ads (Google Guaranteed) set up separately from Search
- [ ] "Near me" and location-modifier keywords explicitly included
- [ ] Negative: "DIY", "how to fix", "parts", "certification", "jobs", "careers"
- [ ] Landing page matches ad exactly: "AC Repair in [City]" → page headline says same

### Meta for HVAC
- [ ] Radius targeting: 15–25 miles around service area
- [ ] Lead ad form: name, phone, address, service needed (4 fields max)
- [ ] Offer-led creative: "Free AC tune-up with any repair over $150"
- [ ] Urgency in summer/winter: "Don't sweat it — same-day service available"
- [ ] Retarget: website visitors 14-day + video viewers 75%

---

## PART 9 — COMPETITOR RESEARCH (META AD LIBRARY)

### Process
1. Go to `facebook.com/ads/library`
2. Search competitor brand name → filter to active ads only
3. Record: creative format, hook copy, offer, CTA, how long running
4. Identify patterns: what format dominates? What offer repeats? What's missing?

### Analysis Framework
| Competitor | Top Format | Dominant Offer | Hook Theme | Gap/Opportunity |
|-----------|-----------|---------------|-----------|----------------|
| [A] | | | | |
| [B] | | | | |

**Insight rule:** If all competitors use % discount → test dollar amount or free gift. If all use polished video → test UGC. Attack the gap, not the trend.

---

## PART 10 — WEEKLY OPTIMIZATION WORKFLOW

### Monday (15 min)
- Check budget pacing — any campaigns overspending or underspending?
- Check for disapproved ads
- Review any new search terms flagged for exclusion

### Wednesday (30 min)
- Performance review: CPA / ROAS vs. target across all campaigns
- Check Meta Learning Phase statuses — any stuck in "Learning Limited"?
- Creative performance: any video hook rate < 20% → flag for replacement

### Friday (45 min)
- Run wasted spend report: zero-conversion keywords, placements, audiences
- Add negatives from search term report
- Competitive check: any new competitor ads in Meta Library?
- Weekly summary report: spend, conversions, CPA, vs. last week vs. last month

### Monthly (2 hours)
- Full creative refresh: retire any creative > 6 weeks old with declining CTR
- Audience health: refresh customer lists, exclude recent converters
- Budget reallocation: shift spend toward top-performing campaigns
- Landing page review: conversion rate per campaign — flag pages < 2% CVR

---

## QUICK REFERENCE: KEY BENCHMARKS

| Platform | Good CTR | Good CVR | Avg CPM |
|----------|---------|---------|---------|
| Google Search | 5–10% | 3–8% | N/A |
| Meta Feed | 1–3% | 1–3% | $8–15 |
| Meta Reels | 0.5–1.5% | 0.8–2% | $5–10 |
| LinkedIn | 0.4–0.8% | 2–5% (Lead Form) | $40–80 |
| TikTok | 1–3% | 1–3% | $6–12 |
| YouTube (skippable) | Hook rate > 25% | — | $4–10 CPV |

*Benchmarks vary significantly by industry, offer, and targeting. Use as directional, not absolute.*

---

## COMMANDS REFERENCE

When user says any of these, activate the relevant section:

| User input | Activate |
|-----------|---------|
| "audit my [platform] ads" | Part 1 + platform-specific Part |
| "why is my CPA going up" | Part 3.2 (Breakdown Effect) + Part 7 |
| "learning limited / learning phase" | Part 3.1 |
| "write me ad copy" | Part 4 (scoring framework + hooks) |
| "check my pixel / tracking" | Part 3.4 |
| "budget strategy / how should I allocate" | Part 7 |
| "HVAC / local service client" | Part 8 |
| "competitor research" | Part 9 |
| "weekly optimization" | Part 10 |
| "score this ad" | Part 4 |

---

## AGENT COMMANDS (HVAC Ads Manager Agent)

The following commands can be used with the autonomous HVAC Ads Manager Agent:

| Agent Command | Action |
|--------------|--------|
| `agent:audit [platform]` | Execute full account audit (google, meta, linkedin, tiktok) |
| `agent:audit hvac [platform]` | Execute HVAC-specific local service audit |
| `agent:generate_image [service]` | Generate image prompt for HVAC service (ac_repair, heating, etc.) |
| `agent:schedule [campaign]` | Schedule ad campaign via GHL integration |
| `agent:competitor [brand]` | Research competitor ads via Meta Ad Library |
| `agent:weekly_optimization` | Generate weekly optimization task list |
| `agent:tracking_audit [platform]` | Audit pixel/tracking setup |
| `agent:budget_recommend` | Get budget allocation recommendations |
| `agent:score_ad [copy]` | Score ad copy using awareness-level calibration |
| `agent:help` | Show all available agent commands |

### Agent Integration Example

```
> audit my Google ads
→ Runs 190-check Google Ads audit, returns health score and action items

> generate image for ac repair in summer phoenix
→ Generates prompt: "Wide shot of family in cool living room, bright sunlight, 
   desert landscape visible, adobe-style home, photorealistic..."

> schedule "Summer AC Special" for next monday
→ Creates GHL calendar entry (placeholder - API pending)
```

---

*Consolidated from: AgriciDaniel/claude-ads (190 checks), mathiaschu/meta-ads-analyzer (Learning Phase + Breakdown Effect), labofideas/ads-skills (ASC + Pixel auditors), vickylalwani1995-boop/Claude-meta-ads-skills (hooks + copy frameworks), giorgioliapakis/meta-ads-cli (token-efficient patterns), amekala/ads-mcp (multi-platform management patterns). Last updated: Feb 2026.*

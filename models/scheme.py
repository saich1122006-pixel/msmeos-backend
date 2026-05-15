"""
Scheme Model — Defines all MSME government schemes data.
Used by the matching engine to recommend best schemes based on user profile.
"""

SCHEMES = {
    # ─── UNIVERSAL SCHEMES ───────────────────────────────────────
    "pmegp": {
        "id": "pmegp",
        "name": "PMEGP",
        "fullName": "Prime Minister Employment Generation Programme",
        "icon": "🏭",
        "amount": "Up to ₹50 Lakhs",
        "stage": "Idea / Startup",
        "sector": "All Sectors",
        "subsidy": "15–35% Margin Money Subsidy",
        "portal": "https://www.kviconline.gov.in/pmegpeportal/",
        "eligibleIndustries": ["food", "education", "trading", "software", "manufacturing", "other"],
        "eligibleStages": ["idea", "startup"],
        "eligibleFunding": ["under5", "5to25", "25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 95
    },
    "mudra": {
        "id": "mudra",
        "name": "MUDRA",
        "fullName": "Micro Units Development & Refinance Agency",
        "icon": "💰",
        "amount": "Up to ₹10 Lakhs",
        "stage": "All Stages",
        "sector": "All Non-Farm Sectors",
        "subsidy": "No Collateral Required",
        "portal": "https://www.mudra.org.in/",
        "eligibleIndustries": ["food", "education", "trading", "software", "manufacturing", "other"],
        "eligibleStages": ["idea", "startup", "small", "growth"],
        "eligibleFunding": ["under5", "5to25"],
        "eligibleStates": ["all"],
        "baseScore": 88
    },
    "cgtmse": {
        "id": "cgtmse",
        "name": "CGTMSE",
        "fullName": "Credit Guarantee Fund Trust for Micro & Small Enterprises",
        "icon": "🛡️",
        "amount": "Up to ₹5 Crores",
        "stage": "Growth Stage",
        "sector": "Micro & Small Enterprises",
        "subsidy": "Collateral-Free Credit Guarantee",
        "portal": "https://www.cgtmse.in/",
        "eligibleIndustries": ["food", "education", "trading", "software", "manufacturing", "other"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 82
    },
    "clcss": {
        "id": "clcss",
        "name": "CLCSS",
        "fullName": "Credit Linked Capital Subsidy Scheme",
        "icon": "⚙️",
        "amount": "Up to ₹15 Lakhs Subsidy",
        "stage": "Small Business",
        "sector": "Manufacturing / Technology Upgrade",
        "subsidy": "15% Capital Subsidy on Tech Upgrade",
        "portal": "https://msme.gov.in/",
        "eligibleIndustries": ["manufacturing", "software"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 75
    },

    # ─── FOOD SECTOR ─────────────────────────────────────────────
    "pli_food": {
        "id": "pli_food",
        "name": "PLI – Food Processing",
        "fullName": "Production Linked Incentive Scheme for Food Processing",
        "icon": "🥫",
        "amount": "₹10,900 Crore Total Pool",
        "stage": "Small / Growth",
        "sector": "Food Processing",
        "subsidy": "4–10% Incentive on Incremental Sales",
        "portal": "https://www.mofpi.gov.in/PLI",
        "eligibleIndustries": ["food"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 90
    },
    "pmfme": {
        "id": "pmfme",
        "name": "PMFME Scheme",
        "fullName": "PM Formalisation of Micro Food Processing Enterprises",
        "icon": "🏪",
        "amount": "Up to ₹10 Lakhs Subsidy",
        "stage": "Idea / Startup",
        "sector": "Micro Food Processing",
        "subsidy": "35% Credit-Linked Capital Subsidy",
        "portal": "https://pmfme.mofpi.gov.in/",
        "eligibleIndustries": ["food"],
        "eligibleStages": ["idea", "startup"],
        "eligibleFunding": ["under5", "5to25"],
        "eligibleStates": ["all"],
        "baseScore": 88
    },

    # ─── EDUCATION SECTOR ────────────────────────────────────────
    "startup_india": {
        "id": "startup_india",
        "name": "Startup India",
        "fullName": "Startup India DPIIT Recognition & Benefits",
        "icon": "🚀",
        "amount": "Tax Exemption + Fund of Funds",
        "stage": "Idea / Startup",
        "sector": "EdTech & Education Startups",
        "subsidy": "3-Year Tax Holiday + IPR Support",
        "portal": "https://www.startupindia.gov.in/",
        "eligibleIndustries": ["education", "software"],
        "eligibleStages": ["idea", "startup"],
        "eligibleFunding": ["under5", "5to25", "25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 85
    },
    "nsdc_skill": {
        "id": "nsdc_skill",
        "name": "NSDC Skill Loan",
        "fullName": "National Skill Development Corporation Skill Loan Scheme",
        "icon": "🎓",
        "amount": "Up to ₹1.5 Lakhs",
        "stage": "Startup / New",
        "sector": "Skill Training Institutes",
        "subsidy": "Subsidised Skill Training Loan",
        "portal": "https://www.nsdcindia.org/",
        "eligibleIndustries": ["education"],
        "eligibleStages": ["startup", "small"],
        "eligibleFunding": ["under5", "5to25"],
        "eligibleStates": ["all"],
        "baseScore": 90
    },

    # ─── TRADING SECTOR ──────────────────────────────────────────
    "nsic_trading": {
        "id": "nsic_trading",
        "name": "NSIC Support",
        "fullName": "National Small Industries Corporation – Marketing & Credit Support",
        "icon": "🏬",
        "amount": "Credit Facilitation + Tender Support",
        "stage": "All Stages",
        "sector": "Trading / Manufacturing",
        "subsidy": "Free Tender Document + Govt Purchase Preference",
        "portal": "https://www.nsic.co.in/",
        "eligibleIndustries": ["trading", "manufacturing"],
        "eligibleStages": ["idea", "startup", "small", "growth"],
        "eligibleFunding": ["under5", "5to25", "25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 88
    },
    "gem_portal": {
        "id": "gem_portal",
        "name": "GeM Portal",
        "fullName": "Government e-Marketplace – MSME Seller Registration",
        "icon": "🛒",
        "amount": "₹2 Lakh Crore Annual Opportunity",
        "stage": "All Stages",
        "sector": "Trading / Products",
        "subsidy": "Zero Commission for MSME Sellers",
        "portal": "https://gem.gov.in/",
        "eligibleIndustries": ["trading", "manufacturing"],
        "eligibleStages": ["startup", "small", "growth"],
        "eligibleFunding": ["under5", "5to25", "25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 85
    },

    # ─── SOFTWARE / IT SECTOR ────────────────────────────────────
    "meity_tide": {
        "id": "meity_tide",
        "name": "MeitY TIDE 2.0",
        "fullName": "Technology Incubation and Development of Entrepreneurs 2.0",
        "icon": "💻",
        "amount": "Up to ₹15 Lakhs per Startup",
        "stage": "Idea / Startup",
        "sector": "IT / Deep Tech / AI",
        "subsidy": "Seed Funding + Incubation Support",
        "portal": "https://meitystartuphub.in/",
        "eligibleIndustries": ["software"],
        "eligibleStages": ["idea", "startup"],
        "eligibleFunding": ["under5", "5to25"],
        "eligibleStates": ["all"],
        "baseScore": 92
    },
    "stpi": {
        "id": "stpi",
        "name": "STPI Membership",
        "fullName": "Software Technology Parks of India – Benefits & Facilities",
        "icon": "🖥️",
        "amount": "Tax Exemption + Infrastructure",
        "stage": "All Stages",
        "sector": "Software / IT Export",
        "subsidy": "100% Income Tax Exemption on Export Profits",
        "portal": "https://www.stpi.in/",
        "eligibleIndustries": ["software"],
        "eligibleStages": ["startup", "small", "growth"],
        "eligibleFunding": ["5to25", "25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 88
    },
    "sidbi_startup": {
        "id": "sidbi_startup",
        "name": "SIDBI Startup Mitra",
        "fullName": "SIDBI Startup Mitra – Collateral-Free Tech Loans",
        "icon": "💡",
        "amount": "Up to ₹2 Crores",
        "stage": "Startup / Growth",
        "sector": "Tech Startups & IT Companies",
        "subsidy": "Collateral-Free Loan + CGTMSE Cover",
        "portal": "https://www.sidbi.in/en/startup-mitra",
        "eligibleIndustries": ["software"],
        "eligibleStages": ["startup", "small", "growth"],
        "eligibleFunding": ["25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 85
    },

    # ─── MANUFACTURING SECTOR ────────────────────────────────────
    "standup_india": {
        "id": "standup_india",
        "name": "Stand-Up India",
        "fullName": "Stand-Up India Scheme for SC/ST/Women Entrepreneurs",
        "icon": "🙋‍♀️",
        "amount": "₹10 Lakhs – ₹1 Crore",
        "stage": "Startup / New",
        "sector": "All Sectors (SC/ST/Women)",
        "subsidy": "Composite Loan – No Collateral up to ₹25L",
        "portal": "https://www.standupmitra.in/",
        "eligibleIndustries": ["manufacturing", "food", "trading", "other"],
        "eligibleStages": ["idea", "startup"],
        "eligibleFunding": ["5to25", "25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 90
    },
    "zed_cert": {
        "id": "zed_cert",
        "name": "ZED Certification",
        "fullName": "Zero Defect Zero Effect Certification for MSMEs",
        "icon": "✅",
        "amount": "Up to 80% Subsidy on Certification",
        "stage": "All Stages",
        "sector": "Manufacturing",
        "subsidy": "₹1–5 Lakhs Subsidy + Quality Recognition",
        "portal": "https://zed.msme.gov.in/",
        "eligibleIndustries": ["manufacturing"],
        "eligibleStages": ["startup", "small", "growth"],
        "eligibleFunding": ["under5", "5to25", "25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 85
    },
    "sri_fund": {
        "id": "sri_fund",
        "name": "SRI Fund",
        "fullName": "Self-Reliant India (SRI) Fund",
        "icon": "📈",
        "amount": "₹50,000 Crore Total Pool",
        "stage": "Growth Stage",
        "sector": "All Sectors",
        "subsidy": "Equity / Quasi-Equity Funding",
        "portal": "https://www.nsic.co.in/SRIFund",
        "eligibleIndustries": ["food", "education", "trading", "software", "manufacturing", "other"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 80
    },
    "pms_scheme": {
        "id": "pms_scheme",
        "name": "PMS Scheme",
        "fullName": "Procurement and Marketing Support (PMS) Scheme",
        "icon": "📢",
        "amount": "Up to ₹1.5 Lakhs per Event",
        "stage": "All Stages",
        "sector": "Manufacturing / Services",
        "subsidy": "80-100% Stall Rent Subsidy",
        "portal": "https://pms.msme.gov.in/",
        "eligibleIndustries": ["manufacturing", "other"],
        "eligibleStages": ["startup", "small", "growth"],
        "eligibleFunding": ["under5", "5to25"],
        "eligibleStates": ["all"],
        "baseScore": 78
    },
    "sfurti": {
        "id": "sfurti",
        "name": "SFURTI",
        "fullName": "Scheme of Fund for Regeneration of Traditional Industries",
        "icon": "🧺",
        "amount": "Up to ₹5 Crores per Cluster",
        "stage": "Cluster Stage",
        "sector": "Traditional Industries",
        "subsidy": "Soft Loan + Grant for Common Facilities",
        "portal": "https://sfurti.msme.gov.in/",
        "eligibleIndustries": ["food", "other"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 72
    },
    "pm_vishwakarma": {
        "id": "pm_vishwakarma",
        "name": "PM Vishwakarma",
        "fullName": "PM Vishwakarma Scheme for Artisans",
        "icon": "🛠️",
        "amount": "₹3 Lakhs Credit Support",
        "stage": "Artisan Stage",
        "sector": "Traditional Crafts",
        "subsidy": "5% Interest Subvention + Toolkit Grant",
        "portal": "https://pmvishwakarma.gov.in/",
        "eligibleIndustries": ["manufacturing", "other"],
        "eligibleStages": ["idea", "startup"],
        "eligibleFunding": ["under5", "5to25"],
        "eligibleStates": ["all"],
        "baseScore": 92
    },
    "sri_fund": {
        "id": "sri_fund",
        "name": "SRI Fund",
        "fullName": "Self-Reliant India (SRI) Fund",
        "icon": "📈",
        "amount": "₹50,000 Crore Pool",
        "stage": "Growth Stage",
        "sector": "All Sectors",
        "subsidy": "Equity / Quasi-Equity Funding",
        "portal": "https://www.nsic.co.in/SRIFund",
        "eligibleIndustries": ["food", "education", "trading", "software", "manufacturing", "other"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 80
    },
    "pms_scheme": {
        "id": "pms_scheme",
        "name": "PMS Scheme",
        "fullName": "Procurement and Marketing Support Scheme",
        "icon": "📢",
        "amount": "Up to ₹1.5 Lakhs",
        "stage": "All Stages",
        "sector": "Manufacturing / Services",
        "subsidy": "Stall Rent Subsidy for Exhibitions",
        "portal": "https://pms.msme.gov.in/",
        "eligibleIndustries": ["manufacturing", "other"],
        "eligibleStages": ["startup", "small", "growth"],
        "eligibleFunding": ["under5", "5to25"],
        "eligibleStates": ["all"],
        "baseScore": 78
    },
    "scst_hub": {
        "id": "scst_hub",
        "name": "SC-ST Hub",
        "fullName": "National SC-ST Hub",
        "icon": "🤝",
        "amount": "Multiple Benefits",
        "stage": "All Stages",
        "sector": "SC/ST Entrepreneurs",
        "subsidy": "Procurement Preference + Training",
        "portal": "https://www.scsthub.in/",
        "eligibleIndustries": ["food", "education", "trading", "software", "manufacturing", "other"],
        "eligibleStages": ["idea", "startup", "small", "growth"],
        "eligibleFunding": ["under5", "5to25", "25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 85
    },
    "aspire": {
        "id": "aspire",
        "name": "ASPIRE",
        "fullName": "Scheme for Promotion of Innovation, Rural Industries & Entrepreneurship",
        "icon": "💡",
        "amount": "Up to ₹1 Crore for Incubation Centres",
        "stage": "Idea / Startup",
        "sector": "Agro-Rural / Innovation",
        "subsidy": "Grant for Livelihood Business Incubators",
        "portal": "https://aspire.msme.gov.in/",
        "eligibleIndustries": ["food", "other"],
        "eligibleStages": ["idea", "startup"],
        "eligibleFunding": ["25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 75
    },
    "design_clinic": {
        "id": "design_clinic",
        "name": "Design Clinic",
        "fullName": "Design Clinic Scheme for MSMEs",
        "icon": "🎨",
        "amount": "Up to ₹40 Lakhs",
        "stage": "All Stages",
        "sector": "Manufacturing",
        "subsidy": "60-75% Funding for Design Projects",
        "portal": "https://msme.gov.in/",
        "eligibleIndustries": ["manufacturing"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["5to25", "25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 70
    },
    "mse_cdp": {
        "id": "mse_cdp",
        "name": "MSE-CDP",
        "fullName": "Micro & Small Enterprises Cluster Development Programme",
        "icon": "🏙️",
        "amount": "Up to ₹30 Crores for Common Facility Centres",
        "stage": "Cluster Stage",
        "sector": "All Sectors (Cluster Based)",
        "subsidy": "70-90% Project Cost Grant",
        "portal": "https://msme.gov.in/",
        "eligibleIndustries": ["manufacturing", "food", "other"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 65
    },
    "lean_mfg": {
        "id": "lean_mfg",
        "name": "Lean Mfg",
        "fullName": "Lean Manufacturing Competitiveness Scheme",
        "icon": "📈",
        "amount": "80% Subsidy on Consultant Fees",
        "stage": "All Stages",
        "sector": "Manufacturing",
        "subsidy": "Up to ₹36 Lakhs per Cluster",
        "portal": "https://msme.gov.in/",
        "eligibleIndustries": ["manufacturing"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["5to25", "25to1cr"],
        "eligibleStates": ["all"],
        "baseScore": 68
    },
    "ic_scheme": {
        "id": "ic_scheme",
        "name": "IC Scheme",
        "fullName": "International Cooperation (IC) Scheme",
        "icon": "🌐",
        "amount": "Financial Assistance for Foreign Expos",
        "stage": "Growth Stage",
        "sector": "Export Oriented",
        "subsidy": "Airfare + Stall Rent Reimbursement",
        "portal": "https://msme.gov.in/",
        "eligibleIndustries": ["manufacturing", "food", "software", "other"],
        "eligibleStages": ["small", "growth"],
        "eligibleFunding": ["25to1cr", "above1cr"],
        "eligibleStates": ["all"],
        "baseScore": 74
    }
}


def match_schemes(industry, stage, funding, state):
    """
    Match user profile against all schemes and return ranked results.
    Returns list of schemes sorted by match score (highest first).
    """
    results = []

    for scheme_id, scheme in SCHEMES.items():
        score = 0
        reasons = []

        # Industry match (most important — 40 points)
        if industry in scheme["eligibleIndustries"]:
            score += 40
            reasons.append(f"Sector match: {industry}")
        elif "all" in scheme.get("eligibleIndustries", []):
            score += 30
            reasons.append("Open to all sectors")

        # Stage match (25 points)
        if stage in scheme["eligibleStages"]:
            score += 25
            reasons.append(f"Stage match: {stage}")

        # Funding match (20 points)
        if funding in scheme["eligibleFunding"]:
            score += 20
            reasons.append(f"Funding range match")

        # State match (15 points)
        if "all" in scheme["eligibleStates"] or state in scheme.get("eligibleStates", []):
            score += 15
            reasons.append("Available in your state")

        # Only include if at least industry or stage matches
        if score >= 40:
            match_pct = min(99, max(50, int((score / 100) * 100)))
            results.append({
                **{k: v for k, v in scheme.items()
                   if k not in ["eligibleIndustries", "eligibleStages",
                                "eligibleFunding", "eligibleStates", "baseScore"]},
                "matchScore": match_pct,
                "matchReasons": reasons
            })

    # Sort by match score descending
    results.sort(key=lambda x: x["matchScore"], reverse=True)
    return results

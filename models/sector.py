SECTOR_DATA = {
    "food": {
        "name": "Food Industry",
        "icon": "🍽️",
        "elig": [
            {"l": "Business Type", "v": "Restaurants, food processing units, catering, packaged food, cloud kitchens, agro-processing, dairy"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"},
            {"l": "State Incentives", "v": "Telangana T-IDEA, AP MSME Policy, Maharashtra: 25% capital subsidy for food parks"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "pli_food", "pmfme", "nabard_food", "sfurti", "apeda", "standup_india"],
        "apply": [
            {"t": "Get FSSAI Registration", "d": "Register at foscos.fssai.gov.in. Basic (<₹12L turnover), State or Central license based on scale.", "link": "https://foscos.fssai.gov.in/"},
            {"t": "Udyam MSME Registration", "d": "Free registration at udyamregistration.gov.in. Get Udyam Number.", "link": "https://udyamregistration.gov.in/"},
            {"t": "Apply for PMEGP or PMFME", "d": "New unit: PMEGP at kviconline.gov.in. Existing micro unit: PMFME at pmfme.mofpi.gov.in.", "link": "https://www.kviconline.gov.in/pmegpeportal/"},
            {"t": "MUDRA Loan for Working Capital", "d": "Approach nearest bank branch with Udyam cert + FSSAI license for working capital.", "link": "https://www.mudra.org.in/"},
            {"t": "PLI for Processed Foods", "d": "If scaling production, apply for PLI Food Processing at mofpi.gov.in for 4–10% incentive.", "link": "https://www.mofpi.gov.in/PLI"}
        ]
    },
    "education": {
        "name": "Education Services",
        "icon": "📚",
        "elig": [
            {"l": "Business Type", "v": "Coaching centres, ed-tech startups, skill training, kindergartens, vocational institutes, e-learning"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr in educational infrastructure"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr annual fee collection"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "startup_india", "nsdc_skill", "standup_india"],
        "apply": [
            {"t": "Udyam MSME Registration", "d": "Free registration at udyamregistration.gov.in — mandatory for all MSME benefits.", "link": "https://udyamregistration.gov.in/"},
            {"t": "NSDC Training Partner", "d": "Apply for NSDC Training Partner (TP) status on skillindia.gov.in to run govt batches.", "link": "https://www.nsdcindia.org/"},
            {"t": "Startup India Recognition", "d": "Ed-tech startups can register at startupindia.gov.in for tax benefits.", "link": "https://www.startupindia.gov.in/"},
            {"t": "PMEGP or MUDRA Loan", "d": "Apply for term loan to set up infrastructure or working capital.", "link": "https://www.kviconline.gov.in/"}
        ]
    },
    "trading": {
        "name": "Trading / Retail",
        "icon": "🛍️",
        "elig": [
            {"l": "Business Type", "v": "Wholesale trade, retail shops, e-commerce sellers, import-export businesses & market traders"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["mudra", "cgtmse", "nsic_trading", "gem_portal", "standup_india"],
        "apply": [
            {"t": "Udyam MSME Registration", "d": "Free registration at udyamregistration.gov.in. Traders are now eligible for Udyam.", "link": "https://udyamregistration.gov.in/"},
            {"t": "NSIC Single Point Registration", "d": "Register with NSIC for tender support and raw material assistance.", "link": "https://www.nsic.co.in/"},
            {"t": "GeM Portal Registration", "d": "Register as a seller on Government e-Marketplace to sell to govt departments.", "link": "https://gem.gov.in/"},
            {"t": "MUDRA or CGTMSE Loan", "d": "Apply for collateral-free working capital loan at any member bank.", "link": "https://www.mudra.org.in/"}
        ]
    },
    "software": {
        "name": "Software / IT Services",
        "icon": "💻",
        "elig": [
            {"l": "Business Type", "v": "SaaS startups, IT consulting, app development, BPO/KPO, digital marketing & AI companies"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["startup_india", "meity_tide", "stpi", "sidbi_startup", "cgtmse", "mudra"],
        "apply": [
            {"t": "Startup India Recognition", "d": "Register at startupindia.gov.in for DPIIT recognition and tax holidays.", "link": "https://www.startupindia.gov.in/"},
            {"t": "MeitY TIDE 2.0 Incubation", "d": "Apply for incubation and seed funding through MeitY approved incubators.", "link": "https://meitystartuphub.in/"},
            {"t": "STPI Registration", "d": "Register with Software Technology Parks of India for export benefits.", "link": "https://www.stpi.in/"},
            {"t": "SIDBI Startup Loan", "d": "Apply for collateral-free venture debt at SIDBI.", "link": "https://www.sidbi.in/"}
        ]
    },
    "manufacturing": {
        "name": "Manufacturing",
        "icon": "🏭",
        "elig": [
            {"l": "Business Type", "v": "Factory units, heavy machinery, textiles, electronics, auto components, consumer goods"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "clcss", "zed_cert", "pms_scheme", "mse_cdp", "lean_mfg"],
        "apply": [
            {"t": "Udyam MSME Registration", "d": "Mandatory first step for all manufacturing MSME benefits.", "link": "https://udyamregistration.gov.in/"},
            {"t": "PMEGP or CGTMSE Loan", "d": "Apply for subsidized term loan for plant & machinery.", "link": "https://www.cgtmse.in/"},
            {"t": "ZED Certification", "d": "Get Zero Defect Zero Effect certification for quality improvement and subsidies.", "link": "https://zed.msme.gov.in/"},
            {"t": "CLCSS Technology Upgrade", "d": "Apply for 15% capital subsidy when upgrading your machinery.", "link": "https://msme.gov.in/"}
        ]
    },
    "agri": {
        "name": "Agriculture & Allied",
        "icon": "🌾",
        "elig": [
            {"l": "Business Type", "v": "Organic farming, horticulture, apiary, fisheries, cold storages, warehousing & seed processing"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["nabard_food", "pmfme", "pmegp", "mudra", "cgtmse"],
        "apply": [
            {"t": "Udyam MSME Registration", "d": "Register online at udyamregistration.gov.in to get priority lending status.", "link": "https://udyamregistration.gov.in/"},
            {"t": "NABARD Subsidy Scheme", "d": "Apply for cold storage or warehouse subsidy through NABARD nodal bank.", "link": "https://www.nabard.org/"},
            {"t": "PMEGP Agro-Processing", "d": "Apply for rural agro-processing unit funding on KVIC portal.", "link": "https://www.kviconline.gov.in/"}
        ]
    },
    "auto": {
        "name": "Auto Components",
        "icon": "🚗",
        "elig": [
            {"l": "Business Type", "v": "Auto parts manufacturing, engine components, gearboxes, sheet metal, EV components & garage equipment"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "clcss", "zed_cert"],
        "apply": [
            {"t": "Udyam Registration", "d": "Formalize auto manufacturing unit at udyamregistration.gov.in.", "link": "https://udyamregistration.gov.in/"},
            {"t": "ZED Quality Certification", "d": "Auto components OEMs demand ZED quality standards. Apply at zed.msme.gov.in.", "link": "https://zed.msme.gov.in/"}
        ]
    },
    "chem": {
        "name": "Chemicals & Pharma",
        "icon": "🧪",
        "elig": [
            {"l": "Business Type", "v": "Active Pharmaceutical Ingredients (APIs), packaging, specialty chemicals, detergents & lab reagents"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "clcss", "zed_cert"],
        "apply": [
            {"t": "Pollution & Drug Licenses", "d": "Obtain State Pollution Control Board (SPCB) consent & Drug License if applicable.", "link": "https://cdsco.gov.in/"},
            {"t": "Udyam MSME Registration", "d": "Register online to claim capital subsidy benefits.", "link": "https://udyamregistration.gov.in/"}
        ]
    },
    "const": {
        "name": "Construction & Real Estate",
        "icon": "🏗️",
        "elig": [
            {"l": "Business Type", "v": "Building construction, architectural consulting, civil works, electrical fittings & plumbing services"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["mudra", "cgtmse", "gem_portal"],
        "apply": [
            {"t": "Udyam Registration", "d": "Get registered under Service MSME category.", "link": "https://udyamregistration.gov.in/"},
            {"t": "GeM Portal Bidding", "d": "Register on GeM portal to bid for government infrastructure and construction tenders.", "link": "https://gem.gov.in/"}
        ]
    },
    "elec": {
        "name": "Electronics & Electrical",
        "icon": "⚡",
        "elig": [
            {"l": "Business Type", "v": "LED lights, PCB assembly, solar panels, consumer durables & home appliances"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "clcss", "zed_cert"],
        "apply": [
            {"t": "Udyam Registration", "d": "Mandatory first step to unlock electronics sector subsidies.", "link": "https://udyamregistration.gov.in/"},
            {"t": "ZED Certification", "d": "Get certified for environment-friendly and zero-defect manufacturing.", "link": "https://zed.msme.gov.in/"}
        ]
    },
    "handicraft": {
        "name": "Handicrafts & Handlooms",
        "icon": "🏺",
        "elig": [
            {"l": "Business Type", "v": "Wood carving, pottery, metal crafts, traditional handloom weaving & artisanal toys"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr"}
        ],
        "schemes": ["pm_vishwakarma", "pmegp", "mudra", "sfurti"],
        "apply": [
            {"t": "PM Vishwakarma Portal", "d": "Traditional artisans should apply on PM Vishwakarma portal for toolkit grant.", "link": "https://pmvishwakarma.gov.in/"},
            {"t": "Udyam Registration", "d": "Register online for free under artisan category.", "link": "https://udyamregistration.gov.in/"}
        ]
    },
    "health": {
        "name": "Healthcare Services",
        "icon": "⚕️",
        "elig": [
            {"l": "Business Type", "v": "Diagnostic labs, clinics, pharmacies, dental centres, nursing homes & ambulance services"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["mudra", "cgtmse", "standup_india"],
        "apply": [
            {"t": "Udyam MSME Registration", "d": "Get Service MSME registration.", "link": "https://udyamregistration.gov.in/"},
            {"t": "CGTMSE Collateral Free Loan", "d": "Apply for up to ₹5 Crore loan to purchase advanced medical diagnostic equipment.", "link": "https://www.cgtmse.in/"}
        ]
    },
    "hosp": {
        "name": "Hospitality & Tourism",
        "icon": "🏨",
        "elig": [
            {"l": "Business Type", "v": "Budget hotels, travel agencies, homestays, tour operators, cafes & event planners"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["mudra", "cgtmse", "standup_india"],
        "apply": [
            {"t": "Udyam Registration", "d": "Register your hotel/homestay as service enterprise.", "link": "https://udyamregistration.gov.in/"},
            {"t": "MUDRA Loan", "d": "Apply for equipment or renovations funding under MUDRA Kishor/Tarun.", "link": "https://www.mudra.org.in/"}
        ]
    },
    "leather": {
        "name": "Leather & Footwear",
        "icon": "👞",
        "elig": [
            {"l": "Business Type", "v": "Tanneries, leather shoes, bags, wallets, belts & specialized footwear components"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "clcss", "zed_cert"],
        "apply": [
            {"t": "Udyam Registration", "d": "Mandatory online registration for leather industry subsidies.", "link": "https://udyamregistration.gov.in/"},
            {"t": "ZED Certification", "d": "ZED certification offers premium green tag for global exports. Apply online.", "link": "https://zed.msme.gov.in/"}
        ]
    },
    "logistics": {
        "name": "Logistics & Transport",
        "icon": "🚚",
        "elig": [
            {"l": "Business Type", "v": "Freight forwarding, warehouses, cargo transport, packing services & cold chain transport"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["mudra", "cgtmse", "standup_india"],
        "apply": [
            {"t": "Udyam Registration", "d": "Formalize your logistics service at udyamregistration.gov.in.", "link": "https://udyamregistration.gov.in/"},
            {"t": "MUDRA Vehicle Loan", "d": "Get collateral-free funding for commercial transport vehicles.", "link": "https://www.mudra.org.in/"}
        ]
    },
    "machinery": {
        "name": "Machinery & Equipment",
        "icon": "⚙️",
        "elig": [
            {"l": "Business Type", "v": "Industrial machines, agricultural tools, lathe machines & machine tools manufacturing"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "clcss", "zed_cert"],
        "apply": [
            {"t": "Udyam Registration", "d": "Obtain Udyam Certificate for your manufacturing unit.", "link": "https://udyamregistration.gov.in/"},
            {"t": "CLCSS Technology Upgrade", "d": "Apply for 15% machinery subsidy to modernize lathe or production machinery.", "link": "https://msme.gov.in/"}
        ]
    },
    "media": {
        "name": "Media & Entertainment",
        "icon": "🎥",
        "elig": [
            {"l": "Business Type", "v": "Video production, sound recording, animation studios, photography & advertising agencies"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["mudra", "cgtmse", "startup_india"],
        "apply": [
            {"t": "Udyam Registration", "d": "Register as Service MSME.", "link": "https://udyamregistration.gov.in/"},
            {"t": "MUDRA Equipment Loan", "d": "Get collateral-free funding for camera, lighting or editing hardware.", "link": "https://www.mudra.org.in/"}
        ]
    },
    "paper": {
        "name": "Paper & Paper Products",
        "icon": "📄",
        "elig": [
            {"l": "Business Type", "v": "Paper bags, packaging boxes, writing pads, paper cups & tissues manufacturing"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "zed_cert"],
        "apply": [
            {"t": "Udyam Registration", "d": "Free online registration to get MSME priority benefits.", "link": "https://udyamregistration.gov.in/"},
            {"t": "PMEGP Loan", "d": "Apply for up to ₹50 Lakhs for eco-friendly paper bag or cup unit.", "link": "https://www.kviconline.gov.in/"}
        ]
    },
    "prof": {
        "name": "Professional Services",
        "icon": "💼",
        "elig": [
            {"l": "Business Type", "v": "CA firms, legal consultancies, engineering consultancies, management advice & HR agencies"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr"}
        ],
        "schemes": ["mudra", "cgtmse"],
        "apply": [
            {"t": "Udyam Registration", "d": "Register for MSME benefits as a service consultant.", "link": "https://udyamregistration.gov.in/"},
            {"t": "MUDRA Loan", "d": "Apply for office setup or working capital funding.", "link": "https://www.mudra.org.in/"}
        ]
    },
    "rubber": {
        "name": "Rubber & Plastics",
        "icon": "⚽",
        "elig": [
            {"l": "Business Type", "v": "Moulded plastic items, rubber hoses, tyres retreading, toys & packing materials"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "clcss", "zed_cert"],
        "apply": [
            {"t": "Udyam Registration", "d": "Ensure formal registration at udyamregistration.gov.in.", "link": "https://udyamregistration.gov.in/"},
            {"t": "CLCSS Technology Upgrade", "d": "15% subsidy for advanced plastic injection moulding machines.", "link": "https://msme.gov.in/"}
        ]
    },
    "textile": {
        "name": "Textiles & Apparel",
        "icon": "👕",
        "elig": [
            {"l": "Business Type", "v": "Garment manufacturing, embroidery units, yarn spinning, cotton ginning & textile weaving"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "clcss", "zed_cert", "sfurti"],
        "apply": [
            {"t": "Udyam Registration", "d": "Mandatory online registration for textile MSME benefits.", "link": "https://udyamregistration.gov.in/"},
            {"t": "PMEGP or CGTMSE Loan", "d": "Get subsidized funding for sewing or embroidery machinery.", "link": "https://www.kviconline.gov.in/"}
        ]
    },
    "wood": {
        "name": "Wood & Furniture",
        "icon": "🪑",
        "elig": [
            {"l": "Business Type", "v": "Saw mills, wooden furniture, ply board manufacturing, modular kitchens & handicraft items"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "zed_cert"],
        "apply": [
            {"t": "Udyam Registration", "d": "Formalize your wood business online.", "link": "https://udyamregistration.gov.in/"},
            {"t": "PMEGP Subsidized Loan", "d": "Apply for rural/urban manufacturing PMEGP loan for carving machines.", "link": "https://www.kviconline.gov.in/"}
        ]
    },
    "other": {
        "name": "Other Services",
        "icon": "🔧",
        "elig": [
            {"l": "Business Type", "v": "Logistics, healthcare, repair shops, salon, traditional artisans, professional services"},
            {"l": "Investment Limit", "v": "Micro: up to ₹1 Crore | Small: ₹1Cr–₹10Cr | Medium: ₹10Cr–₹50Cr"},
            {"l": "Turnover Criteria", "v": "Micro: up to ₹5 Crore/yr | Small: ₹5Cr–₹50Cr | Medium: ₹50Cr–₹250Cr"}
        ],
        "schemes": ["pmegp", "mudra", "cgtmse", "pm_vishwakarma", "standup_india"],
        "apply": [
            {"t": "Udyam MSME Registration", "d": "Register online to formalize your business.", "link": "https://udyamregistration.gov.in/"},
            {"t": "PM Vishwakarma (for Artisans)", "d": "Traditional artisans can register at CSC for toolkit grant and 5% interest loan.", "link": "https://pmvishwakarma.gov.in/"},
            {"t": "MUDRA Loan", "d": "Approach bank for collateral-free working capital or equipment loan.", "link": "https://www.mudra.org.in/"},
            {"t": "Stand-Up India (Women/SC/ST)", "d": "Apply for ₹10L+ loans if you belong to eligible categories.", "link": "https://www.standupmitra.in/"}
        ]
    }
}

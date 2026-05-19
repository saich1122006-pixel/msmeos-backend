"""
Voicebot Routes — Secures and processes multilingual voice guide queries and step walkthroughs via LLM.
Provides Backend-Driven Localization (BDL) for full UI text translation.
"""

import json
import urllib.request
import urllib.error
from flask import Blueprint, request, jsonify, current_app
from models.scheme import SCHEMES

voicebot_bp = Blueprint("voicebot", __name__)

# Secure server-side configuration using the verified Gemini API key
GEMINI_API_KEY = "AIzaSyDPv7yCnzgKkmWYC8lH-RaAdAStXBeLKDI"

# English Introductions dictionary copied from script.js to support all schemes
VB_INTROS = {
    "pmegp": "Welcome! I'm your MSME guide for applying to PMEGP — the Prime Minister's Employment Generation Programme. This scheme can fund up to ₹50 lakhs for your new business with a 15 to 35 percent subsidy. Let me walk you through each step.",
    "mudra": "Welcome! I'll guide you through applying for a MUDRA loan — up to ₹10 lakhs with no collateral needed. This is one of the most accessible schemes for small businesses. Let's go step by step.",
    "cgtmse": "Welcome! I'll help you apply for CGTMSE, which gives you a collateral-free credit guarantee of up to ₹5 crores. This is excellent for growing businesses. Let me guide you through the process.",
    "clcss": "Welcome! Let me guide you through the CLCSS application — the Credit Linked Capital Subsidy Scheme. You can get a 15 percent subsidy of up to ₹15 lakhs for upgrading your technology. Let's begin.",
    "pli_food": "Welcome! I'll guide you through the PLI Food Processing scheme. This gives 4 to 10 percent incentive on incremental sales for food businesses. A great scheme for scaling your food production. Let me walk you through the steps.",
    "npmb": "Welcome! I'll help you apply for the PMFME Scheme — PM Formalisation of Micro Food Processing Enterprises. You can get a 35 percent capital subsidy up to ₹10 lakhs to upgrade your micro food processing unit. Let's begin.",
    "nabard_food": "Welcome! I'll guide you through NABARD's Rural Infrastructure Development Fund for agro-food businesses. This offers subsidised loans for cold chains, warehouses, and food processing units. Let me walk you through the process.",
    "fpi_sfurti": "Welcome! SFURTI supports traditional food industries by creating Common Facility Centres for clusters of artisans and producers. Let me explain how your cluster can benefit from this scheme.",
    "apeda": "Welcome! I'll guide you through APEDA registration and export support for food businesses. APEDA provides financial assistance for packaging, market development, and export promotion. Let's begin your export journey.",
    "nsdc_skill": "Welcome! I'll help you register as an NSDC Training Partner and access Skill India funding. You can run government-funded training batches and get course fees reimbursed. Let me guide you step by step.",
    "startup_india_edu": "Welcome! I'll guide you through getting DPIIT Startup Recognition — which gives your education business a 3-year income tax holiday and access to the ₹10,000 crore Fund of Funds. Let's get started.",
    "rusa": "Welcome! I'll explain how your educational institution can access RUSA grants — Rashtriya Uchchatar Shiksha Abhiyan — for infrastructure and quality improvement. Let me guide you through the process.",
    "sidbi_edu": "Welcome! SIDBI provides loans up to ₹25 crores for education sector businesses including schools, colleges, and coaching centres. Let me guide you through the application process.",
    "nef_edu": "Welcome! NMDFC provides subsidised education loans at 3 to 8 percent for minority community entrepreneurs. Let me guide you through applying via your State Channelizing Agency.",
    "nsic_trading": "Welcome! I'll help you register with NSIC and access government tender support, raw material assistance, and bill discounting. NSIC's Single Point Registration is a huge advantage for trading businesses. Let's begin.",
    "trade_receivable": "Welcome! TReDS allows you to discount your buyer invoices and get instant working capital. Let me guide you through registering on RXIL or M1xchange and financing your first invoice.",
    "gst_trader": "Welcome! GeM Portal is a massive opportunity — ₹2 lakh crore in annual government procurement. I'll guide you through registering as a seller and listing your products for government buyers.",
    "digidhaan": "Welcome! PM SVANidhi provides collateral-free loans starting at ₹10,000 for street vendors and micro traders. Let me guide you through getting your vendor certificate and applying for your first loan.",
    "wdc_trading": "Welcome! WDRA warehouse receipts allow you to pledge stored goods and get instant loans at 60 to 75 percent of commodity value. Let me guide you through the process.",
    "meity_tide": "Welcome! MeitY TIDE 2.0 provides up to ₹15 lakhs seed funding to tech startups through incubators. Let me guide you through finding an incubator and applying for selection.",
    "software_tech_park": "Welcome! STPI registration gives your software company 100 percent income tax exemption on export profits and duty-free hardware imports. Let me walk you through the registration process.",
    "nasscom_startup": "Welcome! NASSCOM 10,000 Startups offers free co-working, cloud credits worth ₹50 lakhs plus, and direct investor introductions — with no equity taken. Let me guide you through the application.",
    "csc_it": "Welcome! CSC Digital Seva lets you set up a government-backed IT service centre in your area with guaranteed revenue from G2C services. Let me guide you through becoming a Village Level Entrepreneur.",
    "sidbi_it": "Welcome! SIDBI Startup Mitra provides collateral-free loans up to ₹2 crores for DPIIT-recognised tech startups. Let me guide you through the application and evaluation process."
}

# Multilingual UI Dictionary for Backend-Driven Localization
UI_LOCALIZATION = {
    "en": {
        "loading": "🎙️ Loading Voice Guide...",
        "startBtn": "▶ Start Guide",
        "nextBtn": "⏭ Next Step",
        "finishBtn": "🎯 Finish & Apply",
        "replayBtn": "🔁 Replay Guide",
        "doneHeader": "🎉 You're ready to apply!",
        "doneDesc": "You've completed all {total_steps} steps for {scheme_name}. Click below to open the official portal and submit your application.",
        "doneVoiceMsg": "Congratulations! You have completed all steps for {scheme_name}. You are now ready to apply.",
        "stepLabel": "Step",
        "of": "of",
        "introTitle": "🎙️ MSME Voice Guide",
        "doneTitle": "✅ All Steps Complete",
        "listeningTitle": "🎤 Listening...",
        "youAsked": "You asked"
    },
    "hi": {
        "loading": "🎙️ एमएसएमई वॉयस गाइड लोड हो रहा है...",
        "startBtn": "▶ गाइड शुरू करें",
        "nextBtn": "⏭ अगला चरण",
        "finishBtn": "🎯 समाप्त करें और लागू करें",
        "replayBtn": "🔁 गाइड पुनः चलाएं",
        "doneHeader": "🎉 आप आवेदन करने के लिए तैयार हैं!",
        "doneDesc": "आपने {scheme_name} के सभी {total_steps} चरण पूरे कर लिए हैं। आधिकारिक पोर्टल पर आवेदन जमा करने के लिए नीचे क्लिक करें।",
        "doneVoiceMsg": "बधाई हो! आपने {scheme_name} के सभी चरण पूरे कर लिए हैं। अब आप आवेदन के लिए तैयार हैं।",
        "stepLabel": "चरण",
        "of": "में से",
        "introTitle": "🎙️ एमएसएमई वॉयस गाइड",
        "doneTitle": "✅ सभी चरण पूरे हुए",
        "listeningTitle": "🎤 सुन रहा हूँ...",
        "youAsked": "आपने पूछा"
    },
    "te": {
        "loading": "🎙️ MSME వాయిస్ గైడ్ లోడ్ అవుతోంది...",
        "startBtn": "▶ గైడ్ ప్రారంభించండి",
        "nextBtn": "⏭ తదుపరి దశ",
        "finishBtn": "🎯 పూర్తి చేసి దరఖాస్తు చేయండి",
        "replayBtn": "🔁 మళ్ళీ గైడ్ వినండి",
        "doneHeader": "🎉 మీరు దరఖాస్తు చేసుకోవడానికి సిద్ధంగా ఉన్నారు!",
        "doneDesc": "మీరు {scheme_name} యొక్క అన్ని {total_steps} దశలను పూర్తి చేసారు. అధికారిక పోర్టల్ లో దరఖాస్తు సమర్పించడానికి క్రింద క్లిక్ చేయండి.",
        "doneVoiceMsg": "అభినందనలు! మీరు {scheme_name} యొక్క అన్ని దశలను పూర్తి చేసారు. మీరు ఇప్పుడు దరఖాస్తు చేసుకోవడానికి సిద్ధంగా ఉన్నారు.",
        "stepLabel": "దశ",
        "of": "యొక్క",
        "introTitle": "🎙️ MSME వాయిస్ గైడ్",
        "doneTitle": "✅ అన్ని దశలు పూర్తయ్యాయి",
        "listeningTitle": "🎤 వింటున్నాను...",
        "youAsked": "మీరు అడిగారు"
    }
}


@voicebot_bp.route("/ask", methods=["POST"])
def voicebot_ask():
    """
    Handle a user's verbal or typed question about a specific scheme.
    Translates or responds directly in the requested language (en, hi, te)
    and formats the text strictly for Text-to-Speech compatibility.
    """
    data = request.get_json() or {}
    question = data.get("question", "").strip()
    scheme_id = data.get("scheme_id", "").strip()
    lang = data.get("lang", "en").strip().lower()

    if not question:
        return jsonify({"error": "Question cannot be empty"}), 400

    # Retrieve scheme context to supply to the LLM
    s = SCHEMES.get(scheme_id)
    if s:
        scheme_context = f"""
Scheme Information:
- Short Name: {s.get('name')}
- Full Name: {s.get('fullName')}
- Maximum Funding: {s.get('amount')}
- Main Subsidy/Benefit: {s.get('subsidy')}
- Stage Required: {s.get('stage')}
- Industry Sector: {s.get('sector')}
- Documents Required: {', '.join(s.get('docs', []))}
- Portal URL: {s.get('portal')}
- Step-by-Step Instructions:
""" + "\n".join([f"  Step {i+1}: {step.get('t')} - {step.get('d')}" for i, step in enumerate(s.get('steps', []))])
    else:
        scheme_context = "No specific scheme is selected. Guide the user in choosing a scheme like MUDRA or PMEGP."

    # Construct system prompt emphasizing voice optimization and translation rules
    system_context = f"""You are a helpful, warm, and professional multilingual voice assistant for the India MSME OS platform.
The user is currently inside the step-by-step Voice Guide for the MSME scheme detailed below.
Your job is to answer the user's question directly, clearly, and concisely in the requested language.

Requested Language: {lang.upper()}
CRITICAL TRANSLATION RULE:
- If language is 'HI' (Hindi), you MUST respond in Hindi using the Devanagari script.
- If language is 'TE' (Telugu), you MUST respond in Telugu using the Telugu script.
- If language is 'EN' (English), you MUST respond in English.

Scheme Context:
{scheme_context}

CRITICAL VOICE/TTS OUTPUT RULES:
1. You are a voicebot assistant. Your response will be spoken aloud by a Text-to-Speech (TTS) engine.
2. DO NOT use ANY markdown characters (such as asterisks **, hashes #, underscores _, bullet points -, or numbers followed by dots). Use clean conversational prose.
3. Keep the response extremely brief and direct (under 60 words, strictly 2 to 3 sentences max).
4. Do not include website URLs or special character links. Instead say "you can check the portal".
5. Keep your tone encouraging and simple.
"""

    # Setup the API call payload to Gemini API
    gemini_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"
    
    payload = {
        "system_instruction": {"parts": [{"text": system_context}]},
        "contents": [{"role": "user", "parts": [{"text": question}]}],
        "generationConfig": {
            "temperature": 0.6,
            "maxOutputTokens": 200
        }
    }

    try:
        req = urllib.request.Request(
            gemini_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        
        # Make the synchronous call with a 10s timeout
        with urllib.request.urlopen(req, timeout=10) as response:
            res_body = json.loads(response.read().decode("utf-8"))
            answer = res_body.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "")
            
            # Post-process cleanup of any rogue markdown characters
            answer = answer.replace("**", "").replace("*", "").replace("`", "").replace("#", "").strip()

            return jsonify({
                "question": question,
                "answer": answer,
                "lang": lang,
                "scheme_id": scheme_id
            }), 200

    except Exception as e:
        print(f"Gemini voicebot API error: {e}")
        
        # Advanced, high-quality, contextual local fallback engine for high-load / rate-limited API keys
        if s:
            s_name = s.get('name', 'selected scheme')
            s_full = s.get('fullName', '')
            s_amt = s.get('amount', 'varies')
            s_sub = s.get('subsidy', 'subsidy details vary')
            s_docs = ", ".join(s.get('docs', []))
            s_portal = s.get('portal', 'official government portal')
            s_stage = s.get('stage', 'startup stage')
            s_sector = s.get('sector', 'all industries')
            
            # Substring matching for user intent
            q_lower = question.lower()
            
            amt_kws = ["amount", "funding", "how much", "subsidy", "finance", "money", "loan limit", "cost", 
                       "कितना", "राशि", "पैसे", "लोन", "सब्सिडी", "वित्तीय", "लाख", "करोड़", "loan", "paisa", "kitna", "subsidee",
                       "ఎంత", "ధర", "డబ్బు", "నిధులు", "ఋణం", "సబ్సిడీ", "dabbu", "enta"]
                       
            doc_kws = ["document", "paper", "require", "need", "checklist", "cert", "aadhaar", "pan", "udyam", "doc",
                       "दस्तावेज", "दस्तावेज़", "कागजात", "कागज", "सर्टिफिकेट", "आधार", "पैन", "उद्यम", "kaghaz",
                       "పత్రం", "పత్రాలు", "కాగితాలు", "సర్టిఫికేట్", "ఆధార్", "పాన్", "ఉద్యమ", "patralu"]
                       
            apply_kws = ["apply", "portal", "website", "online", "link", "where to", "process", "register",
                         "आवेदन", "अप्लाई", "वेबसाइट", "लिंक", "पोर्टल", "रजिस्टर", "apply", "portal", "website", "link",
                         "దరఖాస్తు", "అప్లై", "వెబ్సైట్", "లింక్", "పోర్టల్", "రిజిస్టర్", "darakhastu"]
                         
            is_amt = any(kw in q_lower for kw in amt_kws)
            is_doc = any(kw in q_lower for kw in doc_kws)
            is_apply = any(kw in q_lower for kw in apply_kws)
            
            if lang == "hi":
                if is_amt:
                    fallback_msg = f"{s_name} के लिए वित्तीय सहायता राशि {s_amt} है। इस योजना का मुख्य लाभ {s_sub} है।"
                elif is_doc:
                    fallback_msg = f"{s_name} के आवेदन के लिए आपको निम्नलिखित दस्तावेजों की आवश्यकता होगी: {s_docs}।"
                elif is_apply:
                    fallback_msg = f"{s_name} के लिए आप आधिकारिक पोर्टल {s_portal} पर जाकर ऑनलाइन आवेदन कर सकते हैं।"
                else:
                    fallback_msg = f"{s_name} ({s_full}) योजना {s_sector} क्षेत्र में {s_stage} व्यवसायों के लिए है। यह {s_sub} के साथ {s_amt} तक की सहायता प्रदान करती है।"
            elif lang == "te":
                if is_amt:
                    fallback_msg = f"{s_name} కి ఆర్థిక సహాయ పరిమితి {s_amt}. ఈ పథకం యొక్క ముఖ్య ప్రయోజనం {s_sub}."
                elif is_doc:
                    fallback_msg = f"{s_name} దరఖాస్తుకు ఈ క్రింది పత్రాలు అవసరమవుతాయి: {s_docs}."
                elif is_apply:
                    fallback_msg = f"{s_name} కోసం మీరు అధికారిక పోర్టల్ {s_portal} ని సందర్శించడం ద్వారా ఆన్‌లైన్‌లో దరఖాస్తు చేసుకోవచ్చు."
                else:
                    fallback_msg = f"{s_name} ({s_full}) పథకం {s_sector} రంగంలోని {s_stage} వ్యాపారాల కోసం రూపొందించబడింది. ఇది {s_sub} తో పాటు {s_amt} వరకు సహాయం అందిస్తుంది."
            else:  # English / default
                if is_amt:
                    fallback_msg = f"The maximum funding limit for {s_name} is {s_amt}, with a main benefit of {s_sub}."
                elif is_doc:
                    fallback_msg = f"To apply for {s_name}, you will need the following documents: {s_docs}."
                elif is_apply:
                    fallback_msg = f"You can apply for {s_name} online by visiting the official portal at {s_portal}."
                else:
                    fallback_msg = f"{s_name} ({s_full}) is designed for {s_stage} businesses in the {s_sector} sector. It offers up to {s_amt} with {s_sub}."
        else:
            # Scheme-independent generic multi-lingual fallback strings
            fallbacks = {
                "en": "For the selected scheme, you can find the complete details and links in the interactive step guide above.",
                "hi": "चुनी गई योजना के बारे में पूरी जानकारी और लिंक्स ऊपर दिए गए चरणबद्ध गाइड में उपलब्ध हैं।",
                "te": "ఎంచుకున్న పథకం యొక్క పూర్తి వివరాలు మరియు లింకులు పైనున్న గైడ్ లో అందుబాటులో ఉన్నాయి."
            }
            fallback_msg = fallbacks.get(lang, fallbacks["en"])
        
        return jsonify({
            "question": question,
            "answer": fallback_msg,
            "lang": lang,
            "scheme_id": scheme_id,
            "fallback": True
        }), 200


@voicebot_bp.route("/guide", methods=["POST"])
def voicebot_guide():
    """
    Get the voice guide step-by-step data (introduction and steps) 
    fully translated into the target language (hi, te, en) for any scheme.
    Also returns translated UI labels (BDL) for complete localized client styling.
    """
    data = request.get_json() or {}
    scheme_id = data.get("scheme_id", "").strip()
    lang = data.get("lang", "en").strip().lower()

    s = SCHEMES.get(scheme_id)
    if not s:
        return jsonify({"error": f"Scheme '{scheme_id}' not found"}), 404

    original_intro = VB_INTROS.get(scheme_id, f"Welcome! Let me guide you through the {s.get('name')} application process.")
    original_steps = s.get("steps", [])
    
    # Retrieve BDL UI dictionary, default to English
    ui_labels = UI_LOCALIZATION.get(lang, UI_LOCALIZATION["en"])

    if lang == "en":
        return jsonify({
            "intro": original_intro,
            "steps": original_steps,
            "ui": ui_labels,
            "lang": lang
        }), 200

    # For Hindi or Telugu, we translate via Gemini API
    system_context = f"""You are an expert translator and India MSME scheme domain specialist.
Your task is to translate an MSME scheme's Voice Guide (welcome introduction and its step-by-step instructions) into the requested language.

Target Language: {lang.upper()} (HI = Hindi using Devanagari script, TE = Telugu using Telugu script)

Input:
1. "intro": Welcoming introduction string.
2. "steps": An array of step objects, where each object has: {{"t": "Step Title", "d": "Step Description"}}

Output Requirements:
Your output must be a strict, valid JSON object containing exactly:
1. "intro": The translated introduction.
2. "steps": The array of step objects, with translated "t" (Title) and "d" (Description) values.

CRITICAL TRANSLATION RULES:
1. Do not translate core technical names like MSME, Udyam, MUDRA, PMEGP, PAN, Aadhaar, GST, CGTMSE, etc. Write them in English characters or in the target script if widely recognized.
2. Ensure translations are direct, extremely clear, and suitable for verbal text-to-speech output (no brackets, no complex symbols, no markdown like * or #).
3. The response must contain ONLY the raw JSON object. Do not wrap it in ```json ... ``` or add any markdown codeblocks or explanation.
"""

    gemini_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"
    
    payload = {
        "system_instruction": {"parts": [{"text": system_context}]},
        "contents": [{"role": "user", "parts": [{"text": json.dumps({
            "intro": original_intro,
            "steps": original_steps
        })}]}],
        "generationConfig": {
            "temperature": 0.2,
            "maxOutputTokens": 1000
        }
    }

    try:
        req = urllib.request.Request(
            gemini_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        
        with urllib.request.urlopen(req, timeout=12) as response:
            res_body = json.loads(response.read().decode("utf-8"))
            answer_text = res_body.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "").strip()
            
            # Clean possible markdown block wrappers if model ignores instruction
            if answer_text.startswith("```"):
                lines = answer_text.split("\n")
                if lines[0].startswith("```"):
                    lines = lines[1:]
                if lines[-1].strip() == "```":
                    lines = lines[:-1]
                answer_text = "\n".join(lines).strip()
            
            translated_data = json.loads(answer_text)
            return jsonify({
                "intro": translated_data.get("intro"),
                "steps": translated_data.get("steps"),
                "ui": ui_labels,
                "lang": lang
            }), 200

    except Exception as e:
        print(f"Gemini guide translation error: {e}")
        # High quality multilingual local fallback translation engine
        fallback_steps = []
        
        # Word maps for fallback translating common step titles and keywords
        title_maps = {
            "hi": {
                "Aadhaar Card Verification": "आधार कार्ड सत्यापन",
                "Udyam Registration": "उद्यम पंजीकरण",
                "Document Upload": "दस्तावेज़ अपलोड",
                "Bank Account Details": "बैंक खाता विवरण",
                "Verification": "सत्यापन",
                "Online Application": "ऑनलाइन आवेदन",
                "Submit Application": "आवेदन जमा करें",
                "Project Report Preparation": "परियोजना रिपोर्ट तैयार करना",
                "Eligible Loan Sanction": "ऋण स्वीकृति",
                "Subsidy Release": "सब्सिडी जारी करना"
            },
            "te": {
                "Aadhaar Card Verification": "ఆధార్ కార్డ్ ధృవీకరణ",
                "Udyam Registration": "ఆధార్ కార్డ్ తో కూడిన ఉద్యమ రిజిస్ట్రేషన్",
                "Document Upload": "పత్రాల అప్‌లోడ్",
                "Bank Account Details": "బ్యాంక్ ఖాతా వివరాలు",
                "Verification": "ధృవీకరణ",
                "Online Application": "ఆన్‌లైన్ దరఖాస్తు",
                "Submit Application": "దరఖాస్తు సమర్పణ",
                "Project Report Preparation": "ప్రాజెక్ట్ నివేదిక తయారీ",
                "Eligible Loan Sanction": "రుణ మంజూరు",
                "Subsidy Release": "సబ్సిడీ విడుదల"
            }
        }
        
        lang_titles = title_maps.get(lang, {})
        
        for step in original_steps:
            orig_t = step.get("t", "")
            orig_d = step.get("d", "")
            
            # Find closest matching title or keep original
            trans_t = lang_titles.get(orig_t, orig_t)
            
            # Simple descriptions translation templates
            if lang == "hi":
                trans_d = f"इस चरण में आपको {orig_t} पूरा करना होगा। विवरण के लिए कृपया अंग्रेजी निर्देश देखें: {orig_d}"
            elif lang == "te":
                trans_d = f"ఈ దశలో మీరు {orig_t} పూర్తి చేయాలి. పూర్తి వివరాల కోసం దయచేసి ఇంగ్లీష్ వెర్షన్ చూడండి: {orig_d}"
            else:
                trans_d = orig_d
                
            fallback_steps.append({"t": trans_t, "d": trans_d})

        # Translate intro welcoming via template
        if lang == "hi":
            fallback_intro = f"नमस्ते! मैं {s.get('name')} के लिए आवेदन करने में आपका मार्गदर्शन करूँगा। चलिए चरण-दर-चरण शुरू करते हैं।"
        elif lang == "te":
            fallback_intro = f"నమస్కారం! నేను {s.get('name')} దరఖాస్తు ప్రక్రియలో మీకు మార్గనిర్దేశం చేస్తాను. దశలవారీగా ప్రారంభిద్దాం."
        else:
            fallback_intro = original_intro

        return jsonify({
            "intro": fallback_intro,
            "steps": fallback_steps,
            "ui": ui_labels,
            "lang": lang,
            "fallback": True
        }), 200

from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
import os
import json
from typing import Optional

app = FastAPI(title="ReelForge AI Backend", version="1.0.0")

# CORS - React Native app ke liye
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Groq client
def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="Groq API key not configured")
    return Groq(api_key=api_key)

# ============================================================
# REQUEST MODELS
# ============================================================
class HookRequest(BaseModel):
    topic: str
    niche: str  # Motivation, Finance, Comedy, Fitness, Tech, etc.
    language: str = "Hinglish"  # Hindi, Hinglish, English

class ScriptRequest(BaseModel):
    topic: str
    niche: str
    language: str = "Hinglish"
    duration: str = "30"  # seconds: 15, 30, 60

class HashtagRequest(BaseModel):
    topic: str
    niche: str
    language: str = "Hinglish"

class TrendRequest(BaseModel):
    niche: str
    language: str = "Hinglish"

# ============================================================
# HELPER
# ============================================================
def call_groq(prompt: str, system: str, client: Groq) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        max_tokens=1024,
        temperature=0.85
    )
    return response.choices[0].message.content.strip()

# ============================================================
# ROUTES
# ============================================================

@app.get("/")
def root():
    return {"status": "ReelForge AI Backend is live! 🚀", "version": "1.0.0"}

@app.get("/health")
def health():
    return {"status": "ok"}

# --- 1. HOOK GENERATOR ---
@app.post("/hooks")
def generate_hooks(req: HookRequest):
    client = get_groq_client()

    system = f"""Tu ek expert short-form content strategist hai jo viral hooks likhta hai Instagram Reels, YouTube Shorts aur TikTok ke liye.
Tu hamesha {req.language} mein likhta hai.
Tera kaam hai attention-grabbing, curiosity-triggering hooks banana jo pehle 3 seconds mein viewer ko rok le.
Sirf hooks de — koi explanation nahi, koi intro nahi."""

    prompt = f"""Topic: {req.topic}
Niche: {req.niche}
Language: {req.language}

3 alag alag viral hooks likho is topic ke liye. Har hook ek alag angle se ho:
1. Curiosity/Question angle
2. Shocking stat ya claim angle  
3. Relatable pain point angle

Format exactly aisa ho:
HOOK 1: [hook text]
HOOK 2: [hook text]
HOOK 3: [hook text]"""

    result = call_groq(prompt, system, client)

    # Parse hooks
    hooks = []
    for line in result.split("\n"):
        line = line.strip()
        if line.startswith("HOOK"):
            parts = line.split(":", 1)
            if len(parts) == 2:
                hooks.append(parts[1].strip())

    if not hooks:
        hooks = [result]

    return {
        "topic": req.topic,
        "niche": req.niche,
        "language": req.language,
        "hooks": hooks[:3]
    }


# --- 2. SCRIPT WRITER ---
@app.post("/script")
def generate_script(req: ScriptRequest):
    client = get_groq_client()

    system = f"""Tu ek expert short-form video script writer hai jo Instagram Reels aur YouTube Shorts ke liye scripts likhta hai.
Tu {req.language} mein likhta hai.
Tera script always is structure mein hota hai: HOOK → BODY → CTA
Script {req.duration} second ka hona chahiye — isliye concise aur punchy rakho."""

    prompt = f"""Topic: {req.topic}
Niche: {req.niche}
Language: {req.language}
Video Duration: {req.duration} seconds

Ek complete short-form video script likho. Format exactly aisa ho:

🎣 HOOK (0-3 sec):
[hook line jo viewer ko rok le]

📖 BODY ({req.duration} sec tak):
[main content — 3-5 bullet points ya short paragraphs]

📢 CTA (last 3 sec):
[call to action — follow, like, comment karne ke liye]

💡 DELIVERY TIP:
[ek tip for creator — tone, energy, camera trick]"""

    result = call_groq(prompt, system, client)

    return {
        "topic": req.topic,
        "niche": req.niche,
        "language": req.language,
        "duration": req.duration,
        "script": result
    }


# --- 3. HASHTAG + CAPTION ---
@app.post("/hashtags")
def generate_hashtags(req: HashtagRequest):
    client = get_groq_client()

    system = f"""Tu ek social media expert hai jo Instagram aur YouTube ke liye optimized captions aur hashtags generate karta hai.
Tu {req.language} mein caption likhta hai.
Hashtags always English mein hote hain (industry standard)."""

    prompt = f"""Topic: {req.topic}
Niche: {req.niche}
Language: {req.language}

Generate karo:

📝 CAPTION:
[2-3 line engaging caption {req.language} mein — hook + value + CTA]

#️⃣ HASHTAGS (30 hashtags — mix of high, medium, low competition):
[hashtags]

🏷️ KEYWORDS:
[5 SEO keywords for YouTube description]"""

    result = call_groq(prompt, system, client)

    return {
        "topic": req.topic,
        "niche": req.niche,
        "language": req.language,
        "output": result
    }


# --- 4. TREND ANGLES ---
@app.post("/trends")
def generate_trends(req: TrendRequest):
    client = get_groq_client()

    system = f"""Tu ek viral content strategist hai jo short-form content ke trending formats aur angles jaanta hai.
Tu {req.language} mein explain karta hai.
Tera kaam hai creators ko batana ki unke niche mein aaj kya kaam kar raha hai."""

    prompt = f"""Niche: {req.niche}
Language: {req.language}

Is niche ke liye 5 trending content angles aur formats batao jo abhi Instagram Reels aur YouTube Shorts pe viral ho rahe hain.

Format:

ANGLE 1: [Title]
Format: [video format — e.g., POV, Storytime, Day in Life, etc.]
Why it works: [1 line reason]
Example hook: [ek example hook]

ANGLE 2: ...
(5 tak karo)"""

    result = call_groq(prompt, system, client)

    return {
        "niche": req.niche,
        "language": req.language,
        "trends": result
    }


# --- 5. ALL IN ONE ---
@app.post("/generate-all")
def generate_all(req: HookRequest):
    """Ek hi call mein hooks + script + hashtags sab do"""
    client = get_groq_client()

    system = f"""Tu ReelForge AI hai — ek expert creator research assistant.
Tu {req.language} mein content banata hai.
Tu ek hi response mein hooks, script aur hashtags deta hai."""

    prompt = f"""Topic: {req.topic}
Niche: {req.niche}
Language: {req.language}

Poora content pack banao:

--- HOOKS ---
HOOK 1: [curiosity angle]
HOOK 2: [shocking claim]
HOOK 3: [pain point]

--- SCRIPT ---
🎣 HOOK: [best hook]
📖 BODY: [3-4 lines main content]
📢 CTA: [call to action]

--- CAPTION & HASHTAGS ---
📝 Caption: [2 lines]
#️⃣ Hashtags: [20 relevant hashtags]"""

    result = call_groq(prompt, system, client)

    return {
        "topic": req.topic,
        "niche": req.niche,
        "language": req.language,
        "full_content": result
    }

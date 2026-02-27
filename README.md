# ⚡ ReelForge AI — Backend

Creator Research AI for short-form content creators.

---

## 🚀 Railway Pe Deploy Karo (Step by Step)

### Step 1 — GitHub Account Banao
- github.com pe jao
- Sign up karo (free)

### Step 2 — Ye Folder GitHub Pe Upload Karo
1. github.com pe "New Repository" click karo
2. Name do: `reelforge-backend`
3. Public rakho
4. "uploading an existing file" click karo
5. Is folder ke saare files drag & drop karo
6. "Commit changes" click karo

### Step 3 — Railway Account Banao
- railway.app pe jao
- "Login with GitHub" se sign in karo (free)

### Step 4 — Railway Pe Deploy Karo
1. Railway dashboard mein "New Project" click karo
2. "Deploy from GitHub repo" select karo
3. `reelforge-backend` repo select karo
4. Automatically deploy hoga! ✅

### Step 5 — Groq API Key Daalo
1. Railway project mein "Variables" tab pe jao
2. "New Variable" click karo
3. Name: `GROQ_API_KEY`
4. Value: apni Groq key (console.groq.com se)
5. Save karo — app automatically restart hoga

### Step 6 — Live URL Lo
1. Railway mein "Settings" → "Domains" pe jao
2. "Generate Domain" click karo
3. Tera URL milega: `https://reelforge-backend-xxx.railway.app`
4. **Ye URL save kar lo — React Native app mein use hoga!**

---

## 📡 API Endpoints

| Endpoint | Method | Kaam |
|----------|--------|------|
| `/` | GET | Server check |
| `/health` | GET | Health check |
| `/hooks` | POST | 3 viral hooks generate karo |
| `/script` | POST | Full video script |
| `/hashtags` | POST | Caption + 30 hashtags |
| `/trends` | POST | 5 trending angles |
| `/generate-all` | POST | Sab kuch ek saath |

---

## 🧪 Test Kaise Karo

Apne browser mein jao:
```
https://tera-railway-url.railway.app/docs
```

Yahan interactive API tester milega — bina app ke test kar sakte ho!

---

## 💡 Supported Niches
- Motivation
- Finance
- Comedy
- Fitness
- Tech
- Relationship
- Lifestyle
- Food
- Travel
- Education

## 🌐 Supported Languages
- Hindi
- Hinglish
- English

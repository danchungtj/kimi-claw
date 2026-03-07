# 🚀 API Setup Quick Reference Card

> **Print this or keep it handy for quick reference**

---

## 📝 5-Minute Setup Checklist

```bash
# Step 1: Copy environment template
cp .env.example .env

# Step 2: Get your FREE API keys (links below)

# Step 3: Edit .env and paste your keys

# Step 4: Verify security
git status  # Should NOT show .env

# Step 5: Start coding!
npm run dev
```

---

## 🔑 Get Free API Keys (Choose 1-3)

### 🥇 Silicon Flow (RECOMMENDED - Start Here)
- **URL:** https://siliconflow.cn
- **Free Tier:** 20M tokens/month + 500 images
- **Best For:** Chat, Vision, Image Gen, Video, Audio
- **Registration:** Email or WeChat
- **China Access:** ✅ Yes (no VPN needed)

### 🥈 DeepSeek (For Advanced Reasoning)
- **URL:** https://platform.deepseek.com
- **Free Tier:** $5 credit (one-time)
- **Best For:** Code generation, complex reasoning
- **Registration:** Email
- **China Access:** ✅ Yes (no VPN needed)

### 🥉 Z.ai / Zhipu (For Chinese OCR)
- **URL:** https://open.bigmodel.cn
- **Free Tier:** 10M tokens/month
- **Best For:** Chinese + English vision/OCR
- **Registration:** Phone number (China)
- **China Access:** ✅ Yes (no VPN needed)

---

## 💻 Code Usage Patterns

### JavaScript (Cloudflare Workers)
```javascript
// ✅ CORRECT
const apiKey = env.SILICON_FLOW_API_KEY;

// ❌ WRONG - Never hardcode!
const apiKey = 'sk-abc123...';
```

### Python (FastAPI/Flask)
```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('SILICON_FLOW_API_KEY')  # ✅ CORRECT
```

### Node.js (Express/Next.js)
```javascript
require('dotenv').config();
const apiKey = process.env.SILICON_FLOW_API_KEY;  // ✅ CORRECT
```

---

## 🔐 Security Rules (MEMORIZE THIS!)

### ✅ ALWAYS DO
- ✅ Store keys in `.env` (gitignored)
- ✅ Use `env.API_KEY` in code
- ✅ Add `.env` to `.gitignore`
- ✅ Use `.env.example` as template
- ✅ Get your own free keys

### ❌ NEVER DO
- ❌ Hardcode keys in code
- ❌ Commit `.env` to Git
- ❌ Share your `.env` file
- ❌ Screenshot/paste keys publicly
- ❌ Use teacher's keys

---

## 🚀 Cloudflare Deployment

```bash
# Set secrets (one-time per project)
wrangler secret put SILICON_FLOW_API_KEY
# Paste your key when prompted

wrangler secret put DEEPSEEK_API_KEY
# Paste your key when prompted

# Deploy
wrangler deploy
```

---

## 🚑 Emergency: I Leaked My Key!

### Immediate Actions (Do in Order)

1. **Revoke the key** (visit provider dashboard)
2. **Generate new key** (same dashboard)
3. **Update `.env`** (paste new key)
4. **Test locally** (verify new key works)
5. **Update production** (`wrangler secret put`)

### Provider Dashboards
- **Silicon Flow:** https://siliconflow.cn/account/api-keys
- **DeepSeek:** https://platform.deepseek.com/api_keys
- **Z.ai:** https://open.bigmodel.cn/usercenter/apikeys

---

## 📊 Monitor Your Usage

| Provider | Dashboard URL | Free Tier Limit |
|----------|--------------|-----------------|
| Silicon Flow | https://siliconflow.cn/account/usage | 20M tokens/month |
| DeepSeek | https://platform.deepseek.com/usage | $5 credit |
| Z.ai | https://open.bigmodel.cn/usercenter/apikeys | 10M tokens/month |

---

## 🎯 Model Selection Cheat Sheet

### For Chat/Text
```javascript
// Best: Cost-effective, powerful
model: 'Qwen/Qwen2.5-Coder-32B-Instruct'  // Silicon Flow
model: 'deepseek-chat'                     // DeepSeek
```

### For Vision/OCR
```javascript
// Best for Chinese + English
model: 'glm-4v-flash'                      // Z.ai
model: 'Pro/Qwen/Qwen2-VL-72B-Instruct'   // Silicon Flow
```

### For Image Generation
```javascript
// Fast, high quality
model: 'black-forest-labs/FLUX.1-schnell'  // Silicon Flow
model: 'stabilityai/stable-diffusion-3-5-large'
```

### For Speech Recognition
```javascript
// Best for Chinese
model: 'FunAudioLLM/SenseVoiceSmall'       // Silicon Flow
model: 'openai/whisper-large-v3-turbo'     // Silicon Flow
```

---

## 📁 File Structure

```
your-project/
├── .env                 ← Your actual keys (gitignored)
├── .env.example         ← Template (safe to commit)
├── .gitignore           ← Must include .env
├── .agent/
│   └── skills/
│       └── user-profile/
│           ├── SKILL.md              ← Full reference
│           └── API_KEY_SECURITY.md   ← This guide
└── worker/
    └── index.js         ← Your code (uses env.API_KEY)
```

---

## ❓ Quick FAQ

**Q: Which provider should I start with?**  
**A:** Silicon Flow (covers 90% of use cases)

**Q: Do I need all 4 providers?**  
**A:** No. Start with Silicon Flow, add others as needed.

**Q: What if I run out of free tier?**  
**A:** Wait until next month (resets on 1st) or add credit (very cheap)

**Q: Can I share my key with classmates?**  
**A:** NO! Each person gets their own free tier.

**Q: How do I know if .env is gitignored?**  
**A:** Run `git status` - if you see `.env`, it's NOT gitignored (bad!)

**Q: What's the difference between .env and .env.example?**  
**A:** 
- `.env` = Your actual keys (gitignored, never commit)
- `.env.example` = Template with placeholders (safe to commit)

---

## 🔗 Full Documentation

- **Quick Guide:** `.agent/skills/user-profile/API_KEY_SECURITY.md`
- **Full Reference:** `.agent/skills/user-profile/SKILL.md`
- **Template:** `.env.example`

---

## 📞 Need Help?

1. Check `API_KEY_SECURITY.md` (detailed guide)
2. Check `SKILL.md` (API Infrastructure section)
3. Ask your teacher (Dan)

---

**Print this card and keep it at your desk!**  
**Last Updated:** 2026-01-27

---

## 🎨 Color Code (for printed version)

- 🟢 **Green (Safe):** `.env.example`, `SKILL.md`, code examples
- 🔴 **Red (Danger):** `.env` (never commit!), hardcoded keys
- 🟡 **Yellow (Caution):** `wrangler.toml` (use secrets instead)
- 🔵 **Blue (Info):** Documentation, guides, references

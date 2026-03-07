# 🔐 API Key Security Guide

> **CRITICAL:** This guide explains how to safely manage API keys in your projects. Following these rules prevents security breaches and protects your accounts.

---

## 🚨 Golden Rules

### ✅ ALWAYS DO

1. **Store keys in `.env` files** (gitignored)
2. **Use environment variables in code** (`env.API_KEY`)
3. **Add `.env` to `.gitignore`**
4. **Use `.env.example` as a template** (safe to commit)
5. **Get your own free tier keys** (don't share)
6. **Use `wrangler secret put` for production** (Cloudflare Workers)

### ❌ NEVER DO

1. **Hardcode keys in JavaScript/Python files**
2. **Commit `.env` to Git**
3. **Share your `.env` file with others**
4. **Put keys in `wrangler.toml`**
5. **Screenshot/paste keys in public chats**
6. **Use teacher's keys for your projects**

---

## 📋 Quick Setup (5 Minutes)

### Step 1: Get Free API Keys

#### Silicon Flow (Recommended First)
1. Visit: https://siliconflow.cn
2. Register with email or WeChat
3. Go to: **API Keys** → **Create New Key**
4. Copy the key (starts with `sk-`)
5. **Free Tier:** 20M tokens/month

#### DeepSeek (For Advanced Chat)
1. Visit: https://platform.deepseek.com
2. Register with email
3. Go to: **API Keys** → **Create API Key**
4. Copy the key (starts with `sk-`)
5. **Free Tier:** $5 credit

#### Z.ai (For Vision/OCR)
1. Visit: https://open.bigmodel.cn
2. Register with phone number
3. Go to: **API Management** → **Create Key**
4. Copy the key
5. **Free Tier:** 10M tokens/month

---

### Step 2: Set Up Your Project

```bash
# 1. Copy the example file
cp .env.example .env

# 2. Open .env in your editor
# (VS Code, Notepad++, Sublime, etc.)

# 3. Replace the xxxxxxxx placeholders with your actual keys
# Example:
# SILICON_FLOW_API_KEY=sk-abc123def456ghi789...

# 4. Save the file

# 5. Verify it's gitignored
git status
# You should NOT see .env in the list
```

---

### Step 3: Use in Your Code

#### JavaScript (Cloudflare Workers)

```javascript
// worker/index.js
export default {
  async fetch(request, env) {
    // ✅ CORRECT: Read from environment
    const apiKey = env.SILICON_FLOW_API_KEY;
    
    const response = await fetch('https://api.siliconflow.cn/v1/chat/completions', {
      headers: {
        'Authorization': `Bearer ${apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        model: 'Qwen/Qwen2.5-Coder-32B-Instruct',
        messages: [{ role: 'user', content: 'Hello!' }]
      })
    });
    
    return response;
  }
};
```

#### Python (FastAPI/Flask)

```python
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# ✅ CORRECT: Read from environment
SILICON_FLOW_API_KEY = os.getenv('SILICON_FLOW_API_KEY')

# Use in your code
headers = {
    'Authorization': f'Bearer {SILICON_FLOW_API_KEY}',
    'Content-Type': 'application/json'
}
```

#### Node.js (Express/Next.js)

```javascript
// Load .env file
require('dotenv').config();

// ✅ CORRECT: Read from environment
const apiKey = process.env.SILICON_FLOW_API_KEY;

// Use in your code
const response = await fetch('https://api.siliconflow.cn/v1/chat/completions', {
  headers: {
    'Authorization': `Bearer ${apiKey}`
  }
});
```

---

### Step 4: Deploy to Cloudflare

```bash
# For Cloudflare Workers, set secrets separately
wrangler secret put SILICON_FLOW_API_KEY
# Paste your key when prompted

wrangler secret put DEEPSEEK_API_KEY
# Paste your key when prompted

wrangler secret put ZAI_API_KEY
# Paste your key when prompted

# Now deploy
wrangler deploy
```

---

## 🛡️ Security Checklist

Before committing your code, verify:

- [ ] `.env` is in `.gitignore`
- [ ] `.env` does NOT appear in `git status`
- [ ] No hardcoded keys in `.js`, `.py`, `.html` files
- [ ] `.env.example` has placeholder values (not real keys)
- [ ] `wrangler.toml` does NOT contain actual keys
- [ ] You're using `env.API_KEY` or `process.env.API_KEY` in code

---

## 🚑 Emergency: I Committed My API Key!

If you accidentally committed your `.env` file or hardcoded a key:

### 1. **Immediately Revoke the Key**
- Silicon Flow: https://siliconflow.cn/account/api-keys → Delete
- DeepSeek: https://platform.deepseek.com/api_keys → Delete
- Z.ai: https://open.bigmodel.cn/usercenter/apikeys → Delete

### 2. **Generate a New Key**
- Create a new key from the same dashboard
- Update your local `.env` file

### 3. **Clean Git History** (if already pushed)
```bash
# Remove the file from Git history
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch .env" \
  --prune-empty --tag-name-filter cat -- --all

# Force push (⚠️ WARNING: This rewrites history)
git push origin --force --all
```

### 4. **Verify**
- Check GitHub/GitLab to ensure `.env` is gone
- Confirm old key no longer works
- Test new key locally

---

## 📊 Monitoring Your Usage

### Silicon Flow
- Dashboard: https://siliconflow.cn/account/usage
- Shows: Token usage, image count, remaining quota
- Resets: Monthly (1st of each month)

### DeepSeek
- Dashboard: https://platform.deepseek.com/usage
- Shows: Credit balance, usage history
- Resets: Never (pay-as-you-go after $5 credit)

### Z.ai
- Dashboard: https://open.bigmodel.cn/usercenter/apikeys
- Shows: Token usage, remaining quota
- Resets: Monthly (1st of each month)

---

## 🎓 For Students: Why This Matters

### Real-World Scenario

**Bad Practice:**
```javascript
// ❌ WRONG: Hardcoded key
const apiKey = 'sk-abc123def456...';
```

**What happens:**
1. You commit this to GitHub
2. Bots scan GitHub for API keys (within minutes!)
3. Someone uses your key to generate 1000s of images
4. Your free tier is exhausted
5. You get charged $$$ or banned

**Good Practice:**
```javascript
// ✅ CORRECT: Environment variable
const apiKey = env.SILICON_FLOW_API_KEY;
```

**What happens:**
1. Key stays in `.env` (gitignored)
2. Never committed to GitHub
3. Only you have access
4. Your quota stays safe

---

## 🔗 Additional Resources

- **User Profile Skill:** `.agent/skills/user-profile/SKILL.md` (API Infrastructure section)
- **Cloudflare Deployment:** `.agent/skills/cloudflare-china-deployment/SKILL.md`
- **Security Best Practices:** `.agent/skills/securing-authentication/SKILL.md`

---

## ❓ FAQ

### Q: Can I share my API key with my classmate?
**A:** No! Each person should get their own free tier keys. Sharing keys:
- Violates terms of service
- Exhausts your quota faster
- Makes debugging harder (whose code is using the quota?)

### Q: What if I run out of free tier?
**A:** 
- **Silicon Flow:** Wait until next month (resets on 1st)
- **DeepSeek:** Add credit (very cheap: ¥0.001/1K tokens)
- **Z.ai:** Wait until next month or add credit

### Q: Do I need all 4 API providers?
**A:**
- **Minimum:** Silicon Flow (covers most use cases)
- **Recommended:** Silicon Flow + DeepSeek (best combo)
- **Optional:** Z.ai (if you need Chinese OCR), OpenRouter (if you have VPN)

### Q: How do I know if my .env is gitignored?
**A:**
```bash
git status
# If you see .env in the list → BAD (not gitignored)
# If you don't see .env → GOOD (gitignored)
```

---

**Last Updated:** 2026-01-27  
**For Questions:** Ask Dan or check `.agent/skills/user-profile/SKILL.md`

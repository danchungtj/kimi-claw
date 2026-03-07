# Project Type Quick Reference

> **CRITICAL:** Always determine project type BEFORE starting development!

---

## 🎯 Two Project Types

### Type 1: Student Classroom Projects 🎓
**Single-file HTML | Zero build | Maximum portability**

| Aspect | Details |
|--------|---------|
| **Target** | Students building in class |
| **Deployment** | USB drives, local files |
| **Tech Stack** | Vanilla JS + CSS + CDN libraries |
| **Animations** | CSS `@keyframes` + Intersection Observer |
| **Dependencies** | Chart.js, Particles.js (CDN only) |
| **File Structure** | Single `.html` file |
| **Build Step** | None - open and run |

**Trigger Words:**
- "for students"
- "in class"
- "portable"
- "offline"
- "simple"

---

### Type 2: Production School Server 🏫
**Full build pipeline | npm + bundler | Premium quality**

| Aspect | Details |
|--------|---------|
| **Target** | School-wide deployment, public-facing |
| **Deployment** | Cloudflare Pages, school domains |
| **Tech Stack** | React + TypeScript + Motion + Vite/Next.js |
| **Animations** | Motion (Framer Motion) with spring physics |
| **Dependencies** | npm packages, optimized bundles |
| **File Structure** | Component architecture |
| **Build Step** | `npm run build` |

**Trigger Words:**
- "school server"
- "production"
- "looks as good as possible"
- "premium"
- "tjaihackathon.org"

---

## 🤔 Clarifying Questions

If project type is unclear, ask:

1. **"Is this for students to build in class, or for the school server?"**
2. **"Does this need to be a single HTML file, or can I use npm and a build step?"**
3. **"Who is the target audience?"**

---

## 📋 Decision Matrix

| User Says... | Project Type | Tech Stack |
|--------------|--------------|------------|
| "Students need to practice..." | Type 1 | Single HTML + Vanilla JS |
| "Build for tjaihackathon.org" | Type 2 | Vite + React + Motion |
| "Downloadable offline tool" | Type 1 | Single HTML |
| "This needs to look amazing" | Type 2 | Next.js + Motion |
| "Simple classroom demo" | Type 1 | Single HTML |
| "School-wide deployment" | Type 2 | Vite + React |

---

## ❌ Anti-Patterns

**DON'T:**
- ❌ Use Motion via CDN (unreliable)
- ❌ Use React for single-file projects (overcomplicated)
- ❌ Use single-file HTML for production (unprofessional)
- ❌ Assume project type without asking

**DO:**
- ✅ Ask clarifying questions
- ✅ Match tech stack to deployment target
- ✅ Use CSS animations for Type 1
- ✅ Use Motion for Type 2

---

## 🎬 Animation Strategy

### Type 1 (Student Projects)
```css
/* CSS keyframes */
@keyframes slideIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Intersection Observer */
const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.animation = 'slideIn 0.6s ease-out';
        }
    });
});
```

### Type 2 (Production Projects)
```jsx
// Motion (Framer Motion)
import { motion } from "motion/react"

<motion.div
    initial={{ opacity: 0, y: 20 }}
    whileInView={{ opacity: 1, y: 0 }}
    transition={{ type: "spring", stiffness: 100 }}
>
    Content
</motion.div>
```

---

## 📦 Example Projects

### Type 1 Examples
- Investment dashboard (this conversation)
- Physics simulators
- Data visualization practice tools
- Offline calculators
- Simple games

### Type 2 Examples
- IELTS practice app (tjaihackathon.org)
- Homework tracking system (HATS)
- AI coding class landing page
- School-wide portfolio sites
- Production educational tools

---

**Last Updated:** 2026-01-28

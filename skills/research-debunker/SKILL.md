---
name: "research-debunker"
description: "Fact-checks research by searching for counter-evidence, playing devil's advocate, and challenging claims. Invoke when user asks to fact-check, verify, or stress-test a research page."
---

# Research Debunker

Actively challenge and stress-test research claims by searching for counter-evidence and alternative perspectives.

## When to Invoke

**Trigger:** User asks to "fact-check", "verify", "debunk", "stress-test", "challenge", or "find weaknesses in" a research page.

**Goal:** Find what could be wrong, misleading, or incomplete — then present to user for discussion.

## Process

### Step 1: Identify Core Claims
Extract the main thesis and supporting claims from the research page:
- What is the main conclusion?
- What evidence supports it?
- What are the key statistics/facts cited?

### Step 2: Search for Counter-E Evidence
Use WebSearch to find:
- Opposing viewpoints or expert dissent
- Conflicting data or studies
- Recent developments that contradict the research
- Alternative interpretations of the same data
- Critics or skeptics of similar positions

Search patterns:
- "[topic] criticism" / "[topic] problems" / "[topic] limitations"
- "[topic] debunked" / "[topic] myth" / "[topic] false"
- "[topic] expert opinion" / "[topic] alternative view"
- "[topic] recent 2025 2026" (for timeliness)

### Step 3: Devil's Advocate Analysis
For each major claim, ask:
- What if the opposite is true?
- What data is missing or not cited?
- Who benefits from this narrative?
- What are the incentive structures?
- What would a skeptic say?
- What has changed since this was written?

### Step 4: Document Findings
Create a structured critique:

```markdown
## Research Critique: [Page Name]

### Core Claims Being Challenged
1. [Claim A] → Potential weakness: [X]
2. [Claim B] → Potential weakness: [Y]

### Counter-Evidence Found
- [Source 1]: [What it says contradicts]
- [Source 2]: [Alternative interpretation]

### Devil's Advocate Points
1. **Missing context:** [What's not mentioned]
2. **Incentive conflict:** [Who benefits/how]
3. **Alternative explanation:** [Another way to read the data]

### Questions to Raise with User
1. [Question 1]
2. [Question 2]
```

### Step 5: Present to User
Present findings and ask:
> "Found several points that challenge this research. Want me to: (1) update the page with caveats, (2) add counter-evidence section, (3) discuss further before making changes?"

## Hard Rules

- **Be genuinely skeptical, not performative** — actually try to find real weaknesses
- **Cite sources for counter-claims** — don't make things up
- **Distinguish between debunked and merely contested** — some things are opinions, not facts
- **Present balance, not just negation** — acknowledge what the research gets right
- **Never alter the research page without user permission** — this is advisory only

## Examples

### Input
User asks: "Can you fact-check my research page on China's social credit system?"

### Process
1. Identify core claim: "China has a comprehensive social credit system that monitors citizens"
2. Search for counter-evidence: "China social credit system debunked", "Western media China surveillance myths"
3. Find: OSINT research showing the system is fragmented, not unified; actual implementation varies widely
4. Present: "Your page cites 'social credit' as monolithic — actually it's dozens of separate local systems"

### Output
Structured critique document with specific challenges and questions for user.

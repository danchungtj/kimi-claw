---
name: "script-validator"
description: "Validates Python scripts are in canonical /scripts/ location, have proper CLI conventions, and follow AGENTS.md rules. Invoke before creating or running scripts."
---

# Script Validator

Ensures scripts follow workspace conventions and are in the correct location.

## When to Invoke

**Trigger:**
- User asks to create a script
- About to run a script from the project
- Checking script organization before commit

**Purpose:** Prevent script sprawl, ensure canonical location, verify conventions.

## Validation Checklist

### 1. Location Check
- [ ] Script is in `/scripts/` folder (not root, not skill subfolders)
- [ ] If script is specialized for a specific skill, the skill should reference `/scripts/`, not contain the script

### 2. CLI Convention Check
- [ ] Has `--help` or `-h` support
- [ ] Has `--dry-run` option (for generation/modification scripts)
- [ ] Uses argparse or equivalent
- [ ] Prints usage info when called incorrectly

### 3. API Key Handling
- [ ] Loads keys from `.env` at project root
- [ ] Fails gracefully if keys missing (with clear error message)
- [ ] Does not hardcode API keys

### 4. Path Handling
- [ ] Uses relative paths from project root
- [ ] Handles missing directories gracefully
- [ ] Output paths are configurable

### 5. Safety
- [ ] Has timeouts for API calls
- [ ] Has max limits (batch size, file size, etc.)
- [ ] Does not auto-overwrite without confirmation

## Correct Location Examples

```
/scripts/compress.py          ✓ Correct
/scripts/replicate_batch.py  ✓ Correct
/scripts/translate.py         ✓ Correct
```

## Incorrect Location Examples

```
/compress_images.py                        ✗ Root folder
/skills/ai-image-generation/scripts/x.py   ✗ Skill subfolder
/plans/IPO-Prospectus/translate.py        ✗ Plans folder
```

## Audit Process

### Step 1: Check Script Location
```bash
# Find all Python files
glob "**/*.py"

# Filter for scripts (not in libs, skills, .agent, etc.)
# Valid: /scripts/*.py
# Invalid: root/*.py, skills/*/scripts/*.py, plans/**/*.py
```

### Step 2: Validate Each Script
```markdown
## Script Audit: [script name]

### Location
- Path: [relative path]
- In /scripts/: YES/NO
- Status: PASS/FAIL

### CLI Conventions
- Has --help: YES/NO
- Has --dry-run: YES/NO
- Uses argparse: YES/NO

### API Keys
- Loads from .env: YES/NO
- Graceful failure: YES/NO

### Safety
- Has timeouts: YES/NO
- Has max limits: YES/NO

### Status: PASS / FAIL
```

### Step 3: Report Issues
Present findings to user:
> "Script [name] is in wrong location ([current] instead of /scripts/). Want me to move it?"

## Hard Rules

- **Canonical location is `/scripts/` only** — no exceptions
- Scripts in wrong location should be flagged, not run
- Do not create scripts in root folder or skill subfolders
- Before creating any script, confirm it goes in `/scripts/`

## AGENTS.md Rule Reference

From AGENTS.md:
> **All scripts must be in `/scripts/`** — no scripts in root folder or skill subfolders. Canonical location only.

## When Validation Fails

1. **Script in wrong location:** Ask user if they want to move it
2. **Missing CLI conventions:** Offer to add argparse boilerplate
3. **Missing --dry-run:** This is required for generation scripts
4. **No .env loading:** Must be fixed before use

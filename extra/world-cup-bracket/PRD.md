# World Cup 2026 Group Play Picks - PRD

## Overview

A simple, single-page web app where friends pick the winner and runner-up of each World Cup 2026 group. Picks are exported as a downloadable PDF.

No server, no database, no auth -- everything is client-side.

---

## Key Dates

| Event | Date |
|---|---|
| All 48 teams finalized (play-offs complete) | March 31, 2026 |
| Picks deadline | June 11, 2026 (kickoff) |
| Group Stage | June 11 - June 27, 2026 |
| Round of 32 begins | June 28, 2026 |
| Final | July 19, 2026 |

---

## What the play-offs were

- **UEFA Play-offs** (March 26-31, 2026): 16 European teams in 4 single-elimination paths for the last 4 UEFA spots. Winners: Czech Republic, Bosnia & Herzegovina, Turkey, Sweden.
- **Inter-Confederation Play-offs** (March 26-31, 2026): 6 teams from AFC, CONCACAF, CONMEBOL, OFC fought for the last 2 global spots. Winners: DR Congo, Iraq.

---

## Complete Groups (all 48 teams confirmed)

### Group A
- Mexico
- South Africa
- South Korea
- Czech Republic

### Group B
- Canada
- Bosnia & Herzegovina
- Qatar
- Switzerland

### Group C
- Brazil
- Morocco
- Haiti
- Scotland

### Group D
- United States
- Paraguay
- Australia
- Turkey

### Group E
- Germany
- Curaçao
- Ivory Coast
- Ecuador

### Group F
- Netherlands
- Japan
- Tunisia
- Sweden

### Group G
- Belgium
- Egypt
- Iran
- New Zealand

### Group H
- Spain
- Cape Verde
- Saudi Arabia
- Uruguay

### Group I
- France
- Senegal
- Iraq
- Norway

### Group J
- Argentina
- Algeria
- Austria
- Jordan

### Group K
- Portugal
- DR Congo
- Uzbekistan
- Colombia

### Group L
- England
- Croatia
- Ghana
- Panama

---

## User Flow

```
Landing Page (name input)
    |
    v
Pick Selection Page (12 groups, pick winner + runner-up each)
    |
    v
Review & Generate PDF
```

### Step 1: Name Entry
- Text input for user's name
- "Start Picks" button (disabled until name is entered)

### Step 2: Make Picks
- 12 groups displayed in a scrollable layout
- Each group shows 4 team buttons
- User selects 1 **Winner (1st place)** and 1 **Runner-up (2nd place)**
- Visual distinction between selected winner and runner-up
- A group cannot be submitted until both are selected

### Step 3: Create PDF
- Validation: all 12 groups must have both picks
- Validation: winner and runner-up must be different teams
- "Create PDF" button generates and downloads the PDF

---

## PDF Contents

- User's name
- Date and time picks were made
- For each group (A-L):
  - Group label
  - Winner pick
  - Runner-up pick
- Simple, clean formatting

---

## Validation Rules

| Rule | Error Message |
|---|---|
| Name is empty | "Please enter your name" |
| Group has no winner selected | "Group X: Please select a winner" |
| Group has no runner-up selected | "Group X: Please select a runner-up" |
| Winner and runner-up are the same team | "Group X: Winner and runner-up must be different teams" |
| Not all 12 groups complete | "Please complete all 12 groups before generating PDF" |

---

## Technical Stack

| Concern | Choice |
|---|---|
| Language | HTML, CSS, vanilla JavaScript |
| PDF generation | jsPDF (local, client-side) |
| Hosting | Static file, any host (GitHub Pages, Vercel, Netlify) |
| Build step | None |

---

## Edge Cases

- Loading spinner while PDF is generating
- Graceful error if jsPDF fails to load
- Clear all picks / reset button
- Mobile-responsive layout
- No duplicate team selections within a group

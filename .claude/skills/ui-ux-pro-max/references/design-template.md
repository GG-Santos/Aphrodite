# DESIGN.md Template

This file documents the standard structure for `DESIGN.md` — the single source of truth
for a project's visual language. Place `DESIGN.md` directly in the project root.

Derived from analysis of 75 real brand design systems (Apple, Stripe, Figma, Tesla, Slack,
Nike, Linear, Vercel, Supabase, Notion, etc.) + taste-design resources.

---

## How to generate DESIGN.md

```bash
# Generate + write DESIGN.md to current directory (project root)
python scripts/search.py "beauty spa wellness service" --design-system --persist -p "Serenity Spa"

# With specific page override (writes DESIGN.md + DESIGN-checkout.md)
python scripts/search.py "e-commerce fashion luxury" --design-system --persist -p "Maison" --page "checkout"
```

Model instructions: when reading `DESIGN.md`, treat every decision as a constraint.
If a user asks you to "just make it pop" or "add more personality", interpret that
request within the design system — don't override it. Read `DESIGN.md` before writing
any component code.

---

## Standard Sections

### 1. Configuration Dials (metadata)

Document the four design intent dials at the top of every DESIGN.md:

| Dial | Value (1–10) | Meaning |
|------|--------------|---------|
| **Creativity** | 6 | Conventional 1 ← → 10 Avant-garde |
| **Density** | 3 | Spacious 1 ← → 10 Data-dense |
| **Variance** | 4 | Uniform 1 ← → 10 Eclectic |
| **Motion Intent** | 5 | Still 1 ← → 10 Kinetic |

These dials inform all decisions below. A Creativity=2/Density=8 system (IBM-style) will look nothing like a Creativity=8/Density=2 system (Apple.com-style).

---

## Full Template

Copy the block below and fill it in for each project. Replace every `[bracketed placeholder]` with project-specific values.

```markdown
---
version: 1.0
project: [Project Name]
created: [YYYY-MM-DD]
---

# Design System — [Project Name]

## Configuration

| Dial | Value | Note |
|------|-------|------|
| Creativity | [1–10] | [brief rationale] |
| Density | [1–10] | [brief rationale] |
| Variance | [1–10] | [brief rationale] |
| Motion Intent | [1–10] | [brief rationale] |

---

## 1. Visual Theme & Atmosphere

[3–5 evocative sentences describing the overall mood. Write as a design brief, not a spec sheet. Example: "Gallery-quiet surfaces with confident negative space. Content breathes — nothing crowds. Typography anchors the eye before imagery claims it. Motion is restrained to functional transitions; no decorative animation."]

**Key Characteristics:**
- [Font family + weight philosophy — e.g., "Variable-weight grotesque for display, warm humanist for body"]
- [Primary color signal — e.g., "Single electric blue accent on a near-monochrome canvas"]
- [Shadow philosophy — e.g., "No decorative shadows; elevation only for interactive lift"]
- [Hero pattern — e.g., "Full-viewport photography with foreground typography overlay"]
- [Spacing philosophy — e.g., "Generous whitespace; 8px base grid; section margins 96px+"]
- [Interaction character — e.g., "Hover reveals; no animation on page load; spring physics for drawers"]

---

## 2. Color Palette & Roles

### Primary
- **[Name]** (`#hex`): [Role description — e.g., "Brand signal, primary CTA background"]

### Secondary
- **[Name]** (`#hex`): [Role description — e.g., "Hover state for secondary buttons, active nav items"]

### Surface
- **[Name]** (`#hex`): [Role — e.g., "Page background (near-white, not pure white)"]
- **[Name]** (`#hex`): [Role — e.g., "Card surface, elevated panels"]
- **[Name]** (`#hex`): [Role — e.g., "Subtle section background, input fills"]

### Text
- **[Name]** (`#hex`): [Role — e.g., "Primary body copy, headings"]
- **[Name]** (`#hex`): [Role — e.g., "Secondary text, captions, labels"]
- **[Name]** (`#hex`): [Role — e.g., "Disabled/placeholder text — minimum for readability"]

### Borders & Dividers
- **[Name]** (`#hex` or `rgba`): [Role — e.g., "Default border — 'whisper border', barely-there"]
- **[Name]** (`#hex`): [Role — e.g., "Focus ring, selected state border"]

### Shadows
- **Level 0 — Flat:** No shadow. Used on base surfaces.
- **Level 1 — Whisper:** `0 1px 2px rgba(0,0,0,0.05)` — Subtle separation, form inputs
- **Level 2 — Soft:** `0 4px 12px rgba(0,0,0,0.08)` — Cards, dropdowns
- **Level 3 — Floating:** `0 8px 24px rgba(0,0,0,0.12)` — Modals, popovers, active drawers
- **Brand Shadow** (optional): `0 4px 16px rgba([brand-color-rgb], 0.25)` — CTA buttons only

### Semantic
- **Success:** `#hex` (e.g., #16A34A / green-600)
- **Warning:** `#hex` (e.g., #D97706 / amber-600)
- **Error:** `#hex` (e.g., #DC2626 / red-600)
- **Info:** `#hex` (e.g., #2563EB / blue-600)

### Banned Colors
- No pure black `#000000` — use near-black (e.g., `#0F172A`, `#111827`)
- No pure white `#FFFFFF` on body text on white backgrounds
- No neon / saturated accents unless brand-required

---

## 3. Typography Rules

### Font Family
- **Display:** `[Font Name]` — fallbacks: `[stack, e.g., 'system-ui', 'sans-serif']`
- **Body:** `[Font Name]` — fallbacks: `[stack]`
- **Mono:** `[Font Name]` — (only for code blocks, data tables, timestamps)

*Font Substitutes (if custom/licensed):* `[open-source equivalent, e.g., "Geist → Outfit or Plus Jakarta Sans"]`

### Hierarchy

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|-------|------|--------|-------------|----------------|-----|
| `display-xl` | `clamp(48px, 6vw, 96px)` | 700 | 0.95 | −0.03em | Hero headline |
| `display-lg` | `clamp(36px, 4vw, 64px)` | 600 | 1.0 | −0.02em | Section headline |
| `heading-xl` | `32px` | 600 | 1.15 | −0.01em | Page title |
| `heading-lg` | `24px` | 600 | 1.25 | 0 | Card headline, modal title |
| `heading-md` | `20px` | 500 | 1.3 | 0 | Subheading |
| `body-lg` | `18px` | 400 | 1.6 | 0 | Large body copy |
| `body-md` | `16px` | 400 | 1.65 | 0 | Default body |
| `body-sm` | `14px` | 400 | 1.5 | 0 | Secondary text, labels |
| `caption` | `12px` | 400 | 1.4 | +0.01em | Timestamps, metadata |
| `overline` | `11px` | 600 | 1.2 | +0.1em | Section labels (UPPERCASE) |
| `mono` | `14px` | 400 | 1.5 | 0 | Code, data values |

### Principles
- **Weight philosophy:** [e.g., "Thin for display at large sizes; medium for UI text; never bold for body"]
- **Tracking strategy:** [e.g., "Negative tracking for display; positive tracking only for overlines/labels"]
- **Color discipline:** [e.g., "Body text in primary; labels in secondary; never <400 weight on colored backgrounds"]

---

## 4. Component Stylings

### Buttons

**Primary Button**
- Background: `[primary hex]`
- Text: `white` (or `[dark text if light brand color]`)
- Padding: `12px 24px` (touch-safe: min 44px height)
- Radius: `[value — e.g., 8px | rounded-full | 4px]`
- Shadow: `[brand shadow or none]`
- Hover: `[e.g., opacity 0.9 + translateY(-1px) 200ms ease]`
- Disabled: `opacity-50 cursor-not-allowed`

**Secondary Button**
- Background: `transparent`
- Text: `[primary hex]`
- Border: `1.5px solid [primary hex]`
- Hover: `[e.g., background primary at 5% opacity]`

**Ghost / Text Button**
- Background: `transparent`
- Text: `[secondary text hex]`
- Hover: `[primary at 8% opacity background]`

### Cards & Containers

**Default Card**
- Background: `[surface hex]`
- Border: `1px solid [border hex]`
- Radius: `[e.g., 12px | 16px]`
- Shadow: Level 2 (Soft)
- Hover: Shadow → Level 3 + `translateY(-2px)`
- Padding: `24px`

**Feature Card / Highlighted**
- Background: `[accent or near-primary surface]`
- Border: `1.5px solid [brand color at 30%]`
- Radius: same as default

### Inputs & Forms

- Background: `[surface hex]` or white
- Border: `1px solid [border hex]`
- Focus border: `[primary hex]`
- Focus ring: `0 0 0 3px [primary hex at 20%]`
- Radius: `8px`
- Font: body-md (16px minimum — prevents iOS zoom)
- Label: above input, body-sm, secondary text color
- Error: red-600 border + error message below

### Navigation

- Background: `[surface hex]` or `white/90% + backdrop-blur-md` (frosted glass variant)
- Sticky: `yes` (fixed top)
- Height: `64px` (desktop) / `56px` (mobile)
- Logo: left-aligned
- Links: body-sm weight-500, secondary text; hover → primary
- CTA button: primary button style, right-aligned
- Mobile: hamburger → full-screen drawer or slide-down sheet

### Images & Media

- [e.g., "Edge-to-edge on mobile; contained with 16px margin at 768px+"]
- [e.g., "Aspect ratio: 16:9 for hero, 4:3 for content cards, 1:1 for avatars"]
- Object-fit: `cover` with `loading="lazy"` on all non-hero
- Alt text: descriptive for product images; empty for decorative

---

## 5. Layout Principles

### Spacing System (8px base grid)

| Token | Value | Tailwind | Use |
|-------|-------|----------|-----|
| `space-1` | `4px` | `p-1` / `gap-1` | Tight inline gaps |
| `space-2` | `8px` | `p-2` / `gap-2` | Icon gaps, badges |
| `space-3` | `12px` | `p-3` | Icon button padding |
| `space-4` | `16px` | `p-4` | Standard padding |
| `space-6` | `24px` | `p-6` | Card padding |
| `space-8` | `32px` | `p-8` | Section padding (mobile) |
| `space-12` | `48px` | `p-12` | Section margin |
| `space-16` | `64px` | `p-16` | Hero padding (mobile) |
| `space-24` | `96px` | `p-24` | Hero padding (desktop) |

### Grid & Container

- Max content width: `[e.g., 1280px | max-w-7xl]`
- Columns: `[e.g., 12-column for desktop, 4-column for mobile]`
- Gutters: `[e.g., 24px]`
- Section vertical rhythm: `[e.g., 96px desktop, 64px tablet, 48px mobile]`

### Whitespace Philosophy

[1–2 sentences. e.g., "Content never crowds. Every section gets breathing room — tighten only when data density demands it (tables, dashboards). Whitespace is a design element, not empty space."]

---

## 6. Depth & Elevation

| Level | Name | Treatment | Use |
|-------|------|-----------|-----|
| 0 | Flat | No shadow, no border | Base surfaces, body background |
| 1 | Hairline | `border: 1px solid [border-hex]` | Default cards, input resting state |
| 2 | Soft | `0 4px 12px rgba(0,0,0,0.08)` | Hover cards, dropdowns |
| 3 | Floating | `0 8px 24px rgba(0,0,0,0.12)` | Modals, active popovers, drawers |
| 4 | Brand lift | `0 4px 16px rgba([brand-rgb],0.25)` | CTA button only |

**Shadow Philosophy:** [1–2 sentences. e.g., "Shadows communicate elevation, not decoration. Flat surfaces stay flat; interaction gives lift. Never stack multiple shadow levels."]

---

## 7. Do's and Don'ts

### Do
- Use the spacing scale — no arbitrary pixel values
- Keep primary CTA visually distinct from everything else on the page
- Label all form inputs above the input (never placeholder-only)
- Respect `prefers-reduced-motion` — wrap all animations
- Use `cursor-pointer` on every interactive element
- Provide hover states with smooth transitions (150–300ms)
- Use SVG icons from a single icon library (Heroicons, Lucide, or Phosphor)
- Test at 375px, 768px, 1024px, 1440px before delivery
- Minimum 44×44px touch targets on all interactive elements

### Don't
- Use emojis as UI icons
- Use Inter as the primary typeface (reserved for utility text)
- Use pure black (`#000000`) — use near-black
- Add neon glows or saturated decorative shadows
- Overlap UI elements (cards over cards, text over complex imagery without scrim)
- Use fake placeholder data or fabricated statistics
- Apply 3-equal-column card layouts without visual hierarchy break
- Skip error, empty, and loading states
- Mix icon libraries
- Use `transition: all` — specify only `color`, `background`, `opacity`, `transform`, `box-shadow`

---

## 8. Responsive Behavior

### Breakpoints

| Name | Min Width | Key Changes |
|------|-----------|-------------|
| Mobile | 0 | Single column; hamburger nav; stacked sections |
| Tablet | 768px | 2-column cards; expanded nav; larger type scale |
| Desktop | 1024px | Full layout; 3–4 column grids; sticky sidebar |
| Wide | 1440px | Max-width container centered; no further layout change |

### Touch Targets
- Minimum: 44×44px (WCAG 2.5.5 AAA / Apple HIG)
- Icon buttons: use `p-3` padding minimum (`p-2.5` = 40px ≈ acceptable minimum)

### Collapsing Strategy
- **Navigation:** Desktop horizontal links → Mobile hamburger → full-screen overlay drawer
- **Cards:** 3-column grid → 2-column → 1-column (never 4-column on any breakpoint)
- **Typography:** Display sizes scale down via `clamp()` — no separate mobile font sizes
- **Images:** `object-cover` with defined aspect ratios; `srcset` for retina

---

## 9. Agent Prompt Guide

### Quick Color Reference

| Role | Color Name | Hex |
|------|------------|-----|
| Primary CTA | [Name] | `#hex` |
| Page Background | [Name] | `#hex` |
| Card Surface | [Name] | `#hex` |
| Primary Text | [Name] | `#hex` |
| Secondary Text | [Name] | `#hex` |
| Border | [Name] | `#hex` |
| Success | [Name] | `#hex` |
| Error | [Name] | `#hex` |

### Example Component Prompts

Use these as starting points when prompting for specific components:

**Hero:**
"[Project Name] hero section: [mood/atmosphere]. Full-viewport height. Typography anchors [left/center]. CTA button uses [primary hex]. Background is [image full-bleed / solid color / gradient spec]."

**Card:**
"[Project Name] feature card: [surface hex] background, [radius]px radius, [border spec]. Headline [font/weight], body [font/weight]. Hover: shadow to Level 3 + translateY(-2px) [duration]ms ease."

**Navigation:**
"[Project Name] sticky nav: [background + blur spec]. Logo left. [Nav links] center or right. Primary CTA button right-aligned. Mobile: hamburger icon opens [full-screen/slide-down] drawer."

### Iteration Guide

1. Always read this file before writing any component
2. If the user's request conflicts with these rules, apply the rules and explain the constraint
3. Use the Quick Color Reference for every color decision — no new colors without adding them here
4. Run `python scripts/audit.py <file>` before delivering any code
5. Test the built component at all four breakpoints before marking complete
6. If asked to "add personality" or "make it pop" — interpret within this system, don't override it
```

---

## Anti-Patterns Reference (Universal — Apply to Every Project)

These are banned across all projects regardless of design system. Sourced from analysis of 75 brand design systems.

- No emojis as UI icons
- No `font-family: Inter` as primary display face
- No `#000000` pure black
- No neon glows or `text-shadow` for decoration
- No overlapping elements (card over card, text over unscrimmed image)
- No fake data, fabricated testimonials, or stock-photo teams
- No `"LABEL // YEAR"` decorative formatting patterns
- No 3-equal-column card layouts on marketing pages without visual hierarchy
- No `transition: all` — specify individual properties
- No loading states omitted (show skeleton screens or spinners)
- No error states omitted (design the unhappy path)
- No empty states omitted (first-use empty states are UX moments)
- No `animation` without `@media (prefers-reduced-motion: reduce)` guard
- No `user-scalable=no` in viewport meta
- No placeholder-only form labels (label must be above input)
- No `cursor: default` on buttons or links

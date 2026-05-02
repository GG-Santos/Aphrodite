---
version: 2.0
project: Aphrodite Beauty Lounge
created: 2026-05-02
category: Beauty/Spa/Wellness Service
---

# Design System — Aphrodite Beauty Lounge

> Single source of truth. Read this file before writing any component.
> Rules here are constraints — interpret user requests within this system.

---

## 1. Visual Theme & Atmosphere

Soft UI Evolution aesthetic: evolved soft UI with better contrast, subtle depth, accessibility-focused shadows, and a timeless luxury mood. Visual weight concentrated on content — interface elements recede. Spacing is generous; whitespace is a first-class design element. Motion is purposeful, never decorative.

**Key Characteristics:**
- **Typography:** Playfair Display for headings, Great Vibes for script accents (decorative only), Montserrat for body
- **Color signal:** `#9b3a5c` rose-dark for CTAs, links, and interactive labels; `#3d1520` deep rose for primary text; gold is DECORATIVE ONLY
- **Elevation:** Shadows communicate interaction state — flat at rest, lifted on hover/focus
- **Layout:** Hero-Centric + Social Proof — Hero > Features > Testimonials > Gallery > CTA
- **Spacing:** 8px base grid; section padding 80px desktop / 64px tablet / 48px mobile
- **Texture:** Marble background (`#fdfaf8`) + cream section alternation (`#fbf3ee`) creates depth without color complexity

---

## 2. Color Palette & Roles

### Brand Colors

| Role | Hex | CSS Variable | WCAG on light bg |
|------|-----|--------------|-----------------|
| Deep Rose (headings, primary text) | `#3d1520` | `--color-deep` | 15.2:1 ✓ AAA |
| Rose Dark (CTAs, links, labels, buttons) | `#9b3a5c` | `--color-rose-dark` | 6.7:1 ✓ AA |
| Rose Mid (icons, decorative accents) | `#c8748a` | `--color-rose` | 3.2:1 — large text / decorative only |
| Gold (DECORATIVE ONLY — borders, dividers, script text) | `#c9a96e` | `--color-gold` | 2.2:1 ✗ NEVER use for functional text on light bg |
| Gold Light (dividers, borders, subtle fills) | `#e8d5a3` | `--color-gold-light` | decorative only |
| Blush (borders, decorative fills) | `#f9c4d2` | `--color-blush` | decorative only |
| Blush Light (icon backgrounds, highlights) | `#fde8ef` | `--color-blush-light` | background only |

### Surfaces

| Role | Hex | CSS Variable |
|------|-----|-------------|
| Marble (page background) | `#fdfaf8` | `--color-marble` |
| Cream (alternating sections) | `#fbf3ee` | `--color-cream` |
| Nude (subtle section accent) | `#f5e6e0` | `--color-nude` |
| White (cards, modals, inputs) | `#ffffff` | — |

### On Dark (footer `#3d1520` background)

| Text | Hex | Contrast on `#3d1520` |
|------|-----|----------------------|
| Body text | `#f5e6e0` | 10.5:1 ✓ AAA |
| Muted text | `#f5e6e0` at /70 | ~7.4:1 ✓ AA |
| Gold accent | `#e8d5a3` | 7.1:1 ✓ AA |
| Rose accent | `#c8748a` | 4.8:1 ✓ AA |

### CRITICAL — Gold Contrast Rules

`#c9a96e` gold FAILS WCAG AA on ALL light backgrounds (ratio ≈ 2.2:1).

**Gold is allowed ONLY for:**
- Decorative dividers, dot accents, border highlights
- Great Vibes script text ≥ 24px (atmospheric/decorative — not functional)
- Backgrounds and gradient stops
- Button backgrounds when paired with `#3d1520` dark text (ratio 7.1:1 ✓)

**NEVER use gold for:**
- Body text, labels, badges, CTA text on light backgrounds
- White text on gold background (2.24:1 — critical fail)
- Any functional text under 24px

For all functional text, links, badges, labels, buttons: use `#9b3a5c` or `#3d1520`.

### Safe Contrast Pairs

| Text | Background | Ratio | Use |
|------|-----------|-------|-----|
| `#3d1520` | `#fdfaf8` | 15.2:1 | Body text, headings on marble |
| `#3d1520` | `#fbf3ee` | 14.4:1 | Body text on cream |
| `#3d1520` | `#c9a96e` | 7.1:1 | Text on gold bg buttons |
| `#9b3a5c` | `#fdfaf8` | 6.4:1 | Labels, links, CTAs on marble |
| `#9b3a5c` | `#fbf3ee` | 6.1:1 | Labels on cream |
| `#9b3a5c` | `#ffffff` | 6.7:1 | Labels on white cards |
| `white` | `#9b3a5c` | 6.7:1 | Button text on rose-dark bg |
| `white` | `#3d1520` | 15.8:1 | Text on dark bg (footer) |
| `#e8d5a3` | `#3d1520` | 7.1:1 | Gold accent on dark bg (footer) |

### Semantic States

| State | Color |
|-------|-------|
| Success | `#16a34a` (green-600) |
| Warning | `#d97706` (amber-600) |
| Error | `#dc2626` (red-600) |
| Info | `#2563eb` (blue-600) |

---

## 3. Typography Rules

### Font Family

| Role | Font | Variable | Use |
|------|------|----------|-----|
| Heading / Display | `Playfair Display` (serif) | `--font-serif` / `var(--font-playfair)` | All section headings, page titles, card titles |
| Script / Accent | `Great Vibes` (cursive) | `--font-script` / `var(--font-great-vibes)` | Decorative sub-labels only — never functional |
| Body / UI | `Montserrat` (sans-serif) | `--font-sans` / `var(--font-montserrat)` | All body text, labels, nav, buttons, captions |

**Mood:** elegant, luxury, sophisticated, timeless, premium, editorial

```css
@import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Montserrat:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');
```

### Scale

| Token | Size | Weight | Use |
|-------|------|--------|-----|
| `display` | `clamp(52px,8vw,96px)` | 400–700 | Hero headline (Playfair) |
| `heading-xl` | `48–60px` | 400–700 | Section headline h2 (Playfair) |
| `heading-lg` | `36–40px` | 400–600 | Sub-section heading (Playfair) |
| `heading-md` | `24–28px` | 400–600 | Card title (Playfair) |
| `heading-sm` | `18–20px` | 400–500 | Card sub-title (Playfair) |
| `body-lg` | `16px` | 400 | Large body text (Montserrat) |
| `body-md` | `14px` | 400 | Default body text (Montserrat) |
| `body-sm` | `12px` | 400–500 | Captions, secondary labels |
| `label` | `10–11px` | 600 | Tracking +0.2em, UPPERCASE — overlines, badges, metadata |
| `script-xl` | `32–40px` | 400 | Great Vibes accent (decorative sub-labels) |
| `script-lg` | `24–28px` | 400 | Great Vibes section accent |

### Principles

- Line height: `leading-tight` (1.25) for headings; `leading-relaxed` (1.625) for body
- Letter spacing: negative for Playfair display; `tracking-widest` or `tracking-[0.2em]` for Montserrat labels
- Great Vibes ONLY for sub-labels like "Our Story", "Client Love" — never for content the user needs to read
- Minimum body size on mobile: 14px (Montserrat sm) — never compress below

---

## 4. Component Specifications

### Buttons

```css
/* Primary — rose dark background */
.btn-primary {
  background: #9b3a5c;
  color: white;           /* 6.66:1 ✓ AA */
  padding: 12px 24px;     /* min height 44px */
  border-radius: 9999px;
  font: 600 12px/1 Montserrat;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  transition: background-color 200ms ease, box-shadow 200ms ease;
  cursor: pointer;
}
.btn-primary:hover { background: #7a2d49; }

/* Secondary — outline */
.btn-secondary {
  background: transparent;
  color: #9b3a5c;         /* 6.66:1 ✓ AA */
  border: 1.5px solid #9b3a5c;
  /* same sizing as primary */
}
.btn-secondary:hover { background: #9b3a5c; color: white; }

/* Gold accent — ALWAYS dark text */
.btn-gold {
  background: #c9a96e;
  color: #3d1520;         /* 7.07:1 ✓ AA — never white text on gold */
}
```

### Cards

- Background: `white`
- Border: `1px solid rgba(249,196,210,0.20)` (blush hairline)
- Radius: `16px` (`rounded-2xl`)
- Shadow: `0 1px 3px rgba(0,0,0,0.06)` resting; `0 8px 24px rgba(0,0,0,0.10)` hover
- Hover: `translateY(-2px)` + elevated shadow — 200ms ease
- `cursor-pointer` required on all clickable cards

### Inputs

- Background: `#fdfaf8` (marble)
- Border: `1px solid rgba(249,196,210,0.40)`
- Border-radius: `12px`
- Padding: `12px 16px`
- Font: `14px Montserrat`
- Min height: `44px`
- Focus: border → `#c9a96e` + `box-shadow: 0 0 0 3px rgba(201,169,110,0.15)`

### Decorative Dividers

```html
<!-- Gold centered divider — use between heading and subtext -->
<div class="flex items-center justify-center gap-3">
  <div class="h-px w-16 bg-[#c9a96e]/40"></div>
  <div class="w-1.5 h-1.5 rounded-full bg-[#c9a96e]"></div>
  <div class="h-px w-16 bg-[#c9a96e]/40"></div>
</div>
```

### Section Heading Pattern

```html
<div class="text-center mb-16">
  <p class="font-script text-2xl text-[#c9a96e] mb-2">[Accent Label]</p>
  <h2 class="font-serif text-4xl md:text-5xl text-[#3d1520] mb-5">[Heading]</h2>
  <!-- decorative divider -->
  <p class="font-sans text-sm text-[#3d1520]/70 max-w-md mx-auto leading-relaxed">[Subtext]</p>
</div>
```

---

## 5. Layout Principles

### Spacing Tokens

| Token | Value | Use |
|-------|-------|-----|
| `--space-xs` | `4px` | Tight gaps |
| `--space-sm` | `8px` | Icon gaps, inline spacing |
| `--space-md` | `16px` | Standard padding |
| `--space-lg` | `24px` | Card padding |
| `--space-xl` | `32px` | Large gaps |
| `--space-2xl` | `48px` | Section padding (mobile) |
| `--space-3xl` | `64px` | Section padding (desktop) |

### Grid

- Max content width: `1280px` (`max-w-7xl`)
- Cards: 4-col desktop → 2-col tablet → 1-col mobile
- Text content: `max-w-3xl` for centered prose; `max-w-6xl` for two-column layouts
- Section padding: `section-padding` utility (80px desktop / 64px tablet)
- Horizontal padding: `px-6 lg:px-10`

### Section Alternation

Alternate backgrounds for visual rhythm — never two identical adjacent section backgrounds:
- Marble `#fdfaf8` → Cream `#fbf3ee` → Marble → Cream…
- Dark `#3d1520` only for footer (always last)

---

## 6. Depth & Elevation

| Level | CSS | Use |
|-------|-----|-----|
| 0 — Flat | No shadow | Body background, base surfaces |
| 1 — Hairline | `border: 1px solid rgba(249,196,210,0.20)` | Resting cards, inputs |
| 2 — Soft | `0 4px 6px rgba(0,0,0,0.07)` | Elevated cards at rest |
| 3 — Hover | `0 10px 24px rgba(0,0,0,0.10)` | Cards on hover |
| 4 — Float | `0 20px 40px rgba(0,0,0,0.12)` | Modals, featured elements |

---

## 7. Animation Guidelines

| Type | Duration | Easing |
|------|----------|--------|
| Micro-interactions (hover, focus) | 150–200ms | `ease` |
| Card hover lift | 200ms | `ease` |
| Page section entrance (GSAP) | 700–900ms | `power3.out` |
| Staggered cards | 150ms stagger | `power3.out` |
| Scroll fade-in | 800ms | `power3.out`, trigger at `top 75–80%` |

Always wrap in `@media (prefers-reduced-motion: reduce)` — handled globally in `globals.css`.

---

## 8. Responsive Breakpoints

| Breakpoint | Min Width | Key Changes |
|------------|-----------|-------------|
| Mobile | 0px | Single column; hamburger nav; touch targets ≥44px |
| Tablet | 768px (`md`) | 2-column cards; larger text scale |
| Desktop | 1024px (`lg`) | Full layout; 3–4 column grids |
| Wide | 1440px | Centered at max-width; no further layout change |

Touch targets: minimum 44×44px for all interactive elements (WCAG 2.5.5).

---

## 9. Do's and Don'ts

### Do
- Use `#9b3a5c` for all functional interactive elements (links, CTAs, badges)
- Use `#3d1520` for all primary body text and headings
- Keep gold (`#c9a96e`) strictly decorative — dividers, borders, script accents
- Add `cursor-pointer` to all clickable elements
- Provide hover feedback with `transition-colors duration-200`
- Use SVG icons from Lucide or Heroicons — consistent library only
- Label all form inputs above the field — never placeholder-only labels
- Test at 375px / 768px / 1024px / 1440px

### Don't
- ❌ White text on gold background — contrast 2.24:1, critical WCAG fail
- ❌ Gold text on any light background — fails AA for any text size under 24px
- ❌ Emojis as UI icons — use SVG icons
- ❌ `cursor-default` or missing cursor on clickable cards
- ❌ `transition: all` — specify individual properties
- ❌ Dark mode (not in brand)
- ❌ Bright neon colors, harsh animations
- ❌ Touch targets under 44px on interactive elements
- ❌ Pure black `#000000` — use `#3d1520` deep rose
- ❌ Decorative use of Great Vibes for functional content the user must read
- ❌ Scale transforms on hover that shift adjacent layout elements

---

## 10. Quick Reference

### Tailwind Color Aliases (defined in globals.css `@theme`)

```
bg-deep        → #3d1520
bg-rose-dark   → #9b3a5c
bg-rose        → #c8748a
bg-gold        → #c9a96e
bg-gold-light  → #e8d5a3
bg-blush       → #f9c4d2
bg-blush-light → #fde8ef
bg-marble      → #fdfaf8
bg-cream       → #fbf3ee
bg-nude        → #f5e6e0
```

### Font Variable Reference

```
font-[family-name:var(--font-playfair)]    → Playfair Display (headings)
font-[family-name:var(--font-montserrat)]  → Montserrat (body/UI)
font-[family-name:var(--font-great-vibes)] → Great Vibes (decorative script)
```

### Pre-Delivery Checklist

- [ ] No emojis used as icons (SVG only — Lucide/Heroicons)
- [ ] All icons from one consistent icon library
- [ ] `cursor-pointer` on all clickable elements
- [ ] Hover states with smooth transitions (150–300ms)
- [ ] Light mode text: 4.5:1 minimum — use `#9b3a5c` or `#3d1520`
- [ ] Focus states visible for keyboard navigation
- [ ] `prefers-reduced-motion` respected (handled globally)
- [ ] Responsive: 375px, 768px, 1024px, 1440px
- [ ] No content hidden behind fixed navbar
- [ ] Touch targets ≥ 44×44px
- [ ] Gold `#c9a96e` NOT used for functional text — decorative only
- [ ] Buttons: `#9b3a5c` bg + white text OR gold bg + `#3d1520` text

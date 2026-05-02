# Visual Interference

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Important information is hidden, obscured, or visually disguised so users miss it.

## Definition

The user expects to see information presented clearly and predictably, but critical content — terms, fees, consent language, cancel options — is hidden through low contrast, tiny text, visual camouflage, or placement outside the user's attention path.

## How It Harms Users

Users miss legally and practically significant information. Consent collected via hidden disclosure has weak legal standing. Chargeback and complaint risk. Regulatory challenge (WCAG, FTC guidelines).

## Examples

- 'Recurring charges apply' in 8px light gray text on a white background
- Cancel button styled identically to the page background
- Important cancellation terms placed below the fold on the checkout confirmation page
- Key subscription terms in a horizontal scroll container that doesn't indicate scrollable content

## How to Avoid It

All legally and practically significant text must meet WCAG AA contrast (4.5:1 for normal text). Destructive action buttons must be visually distinct. Critical terms must appear above the fold on their relevant screen. Don't use visual design to hide what users need to see.

## Ethical Alternative

If your terms are fair, making them legible doesn't hurt conversion — it builds trust. Readable terms are good legal hygiene and produce higher-quality, more defensible consent.

## Detection in Code Review

Flag these patterns during audit:

- Legal/subscription disclosure text: `font-size: 10px; color: #bbb` on white background (contrast ~1.8:1)
- Cancel/reject button: `color: #fff; background: #fff` (invisible)
- Critical fee disclosure below the fold on checkout, no scroll indicator
- ToS checkbox label in 8px text — physically impossible to read on mobile
- `aria-hidden='true'` on fee or subscription disclosure (hidden from screen readers too)
- Key term in a horizontal scroll container that doesn't indicate it scrolls

## Regulatory Risk

WCAG 1.4.3: text contrast minimum 4.5:1 (AA) — legal requirement in EU, UK, US federal. FTC guidelines: material disclosures must be 'clear and conspicuous' — size, contrast, placement all matter. EU Omnibus Directive: key pricing information must be presented clearly. UK ASA CAP Code: significant conditions must be clearly communicated.

## Compliant Implementation

```html
{/* All legally material disclosures: full contrast, appropriate size, above action */}

{/* Subscription terms: visible BEFORE payment button */}
<div class="rounded-lg bg-slate-50 border border-slate-200 p-4 mb-4">
  {/* 14px minimum, slate-700 on slate-50 = ~7:1 contrast */}
  <p class="text-sm text-slate-700 leading-relaxed">
    <strong>Billing:</strong> $12.00/month, charged monthly.
    Your next charge: <strong>{formatDate(nextCharge)}</strong>.
    Cancel anytime at{' '}
    <a href="/settings/billing" class="text-indigo-600 underline font-medium">
      Settings → Billing
    </a>.
  </p>
</div>

{/* CTA: comes AFTER disclosure, not before */}
<button type="submit" class="btn-primary w-full">
  Subscribe — $12/month
</button>

{/* Check all disclosure text meets contrast requirements */}
/* In Tailwind: text-slate-700 on white = 8.9:1 ✓ */
/* text-slate-500 on white = 5.7:1 ✓ */
/* text-slate-400 on white = 3.6:1 ✗ — fails AA for body text */
/* text-slate-300 on white = 2.0:1 ✗ — fails everything */
```

## Known Enforcement Cases

FTC enforcement (ongoing): numerous cases where fine-print disclosures were found non-compliant with 'clear and conspicuous' standard. EU enforcement (2022): cookie consent reject buttons styled to be nearly invisible — CNIL, DPA enforcement. WCAG legal cases: multiple US court cases (Dominos, others) established WCAG AA as legal standard for web.

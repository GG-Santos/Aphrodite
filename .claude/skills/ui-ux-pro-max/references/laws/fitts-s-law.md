# Fitts's Law

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Time to click a target = function of distance and size. Bigger and closer = faster.

## Apply

Make CTAs large. Put primary actions near the user's cursor/thumb. Expand click area beyond visual bounds with padding. On mobile, design for the thumb zone.

## Anti-Pattern

Small close buttons in corners; tiny radio buttons; link text that's 2 words long; touch targets under 44px.

## Evaluate

Are the most important interactive elements the largest and most reachable on each screen? Is every touch target ≥44×44px?

## Notes

The formula is MT = a + b × log₂(2D/W) — movement time scales with distance and inversely with width. Key insight: edges and corners of the screen are effectively infinite size because the cursor can't overshoot them. Mac's menu bar exploits this: it's at the top edge so users just throw the cursor up.

## Quantified Criteria

Mobile touch targets: min 44×44px (Apple HIG), preferred 48×48px (Material Design). Desktop click targets: min 24×24px, preferred 32×32px for secondary, 44px+ for primary CTA. Clickable padding: extend at least 8px beyond visible element bounds. Primary CTA: largest interactive element visible on screen. Destructive actions (delete): not adjacent to primary action — minimum 16px gap or separate zone.

## Implementation

```html
<!-- Touch target larger than visual: padding expands hit area -->
<button
  class="relative p-3 rounded-lg hover:bg-slate-100
         /* visual icon is 20px, total target is 44px via padding */"
  aria-label="Close"
>
  <svg class="w-5 h-5 text-slate-500" aria-hidden="true"><!-- X --></svg>
</button>

<!-- Dangerous action isolated from primary -->
<div class="flex items-center justify-between">
  <button class="btn-primary">Save Changes</button>
  <button class="text-sm text-red-500 hover:text-red-700 ml-auto">
    Delete Account
  </button>
</div>
```

## Test Method

Mobile: open DevTools device emulation (375px). Use 'Show tap highlights'. Tap every interactive element. Highlight must be ≥44×44px. Automated: axe DevTools flags touch targets under 44px. WCAG 2.5.5 (AAA) / 2.5.8 (AA, WCAG 2.2): minimum 24×24px target size.

## Standards & Citations

WCAG 2.5.5 Target Size (AAA); WCAG 2.5.8 Target Size Minimum (AA, 2.2); Apple HIG 44pt; Material Design 48dp

## Related Laws

Cognitive Load, Law of Proximity, Hick's Law

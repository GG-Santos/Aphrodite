# Von Restorff Effect

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

When multiple similar objects exist, the one that differs from the rest is most likely to be remembered and noticed.

## Apply

Style your primary CTA differently from secondary actions. Use a highlighted 'Recommended' plan. Use color to make critical alerts stand out from regular UI.

## Anti-Pattern

All buttons the same color; all plan tiers identical styling; critical alerts styled identically to informational notices.

## Evaluate

Is the most important interactive element on each screen visually distinct from everything else around it?

## Notes

Also called the Isolation Effect. Named after psychiatrist Hedwig von Restorff (1933). The key design application: you can only have one 'most important thing' per screen. If everything is highlighted, nothing is. Use this sparingly — one primary CTA, one recommended option, one critical alert style.

## Quantified Criteria

Primary CTA: unique color not used anywhere else on the page for non-CTA elements. Recommended plan: visually distinct (border, background, badge) from other plans. Critical/destructive alerts: red, with icon — never same treatment as info alerts. Only ONE primary CTA per screen — if multiple, one must be visually dominant. Isolation: primary button must not be adjacent to same-styled elements.

## Implementation

```html
<!-- Only one element gets brand color treatment per screen -->
<div class="flex gap-3 justify-end">
  {/* Secondary: no fill */}
  <button class="px-4 py-2 text-sm font-medium text-slate-700
                 border border-slate-300 rounded-lg hover:bg-slate-50">
    Cancel
  </button>
  {/* Primary: isolated by color contrast — visually dominant */}
  <button class="px-4 py-2 text-sm font-medium text-white
                 bg-indigo-600 rounded-lg hover:bg-indigo-700">
    Save changes
  </button>
</div>
```

## Test Method

Screenshot each screen. Count elements using the brand/CTA color. If more than 1 non-decorative element uses it: audit which is truly primary. The CTA should be the first element your eye lands on. Five-second test: show the page for 5 seconds, hide it, ask 'what's the main action?' If they can't answer, the primary action isn't isolated enough.

## Standards & Citations

Hedwig von Restorff (1933); WCAG 1.4.1 Use of Color (not sole differentiator)

## Related Laws

Serial Position Effect, Selective Attention, Law of Similarity

# Aesthetic-Usability Effect

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Users perceive aesthetically pleasing design as more usable, even when it isn't.

## Apply

Invest in visual polish — consistent spacing, refined typography, cohesive color. Beauty buys goodwill that covers minor UX roughness.

## Anti-Pattern

Shipping ugly-but-functional and assuming users will adapt.

## Evaluate

Would a first-time user trust this interface within 3 seconds based on looks alone?

## Notes

This effect means visual investment has functional ROI — not just aesthetics for aesthetics' sake. A polished design is perceived as more reliable and professional, which increases tolerance for small friction.

## Quantified Criteria

Spacing uses 4px base grid (multiples of 4). Font scale follows a type ramp (e.g., 12/14/16/20/24/32px). Color palette ≤6 base colors with defined tint/shade variants. Brand color contrast ≥3:1 against all adjacent backgrounds.

## Implementation

```html
<!-- Consistent spacing, type scale, brand color — all three = aesthetic credibility -->
<section class="px-6 py-12 max-w-4xl mx-auto">
  <h2 class="text-2xl font-semibold text-slate-900 mb-2">Heading</h2>
  <p class="text-base text-slate-600 leading-relaxed mb-6">Body copy.</p>
  <button class="bg-indigo-600 hover:bg-indigo-700 text-white
                 px-5 py-2.5 rounded-lg text-sm font-medium
                 transition-colors duration-150">
    Primary Action
  </button>
</section>
```

## Test Method

Screenshot the UI. Squint until details blur. Does the visual hierarchy remain clear? Run through Google's Material Design contrast checker. Count spacing values — more than 6 distinct values = likely inconsistency.

## Standards & Citations

Material Design 3 spacing system; Apple HIG visual design principles

## Related Laws

Cognitive Load, Von Restorff Effect, Law of Similarity

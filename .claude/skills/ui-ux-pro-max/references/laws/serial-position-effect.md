# Serial Position Effect

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Users best remember the first and last items in a series — primacy and recency effects.

## Apply

Put the most important action or option first or last in a list. CTA at the bottom of a long page works via recency. Primary nav item goes first. Recommended plan first or last.

## Anti-Pattern

Burying the most important plan option in the middle of a pricing table; key CTA hidden mid-page.

## Evaluate

In each list or sequence, are the first and last positions occupied by the most important items?

## Notes

Two components: primacy (first items encoded more thoroughly) and recency (last items still in working memory). Middle items are worst remembered. Implication for navigation: items 4–6 of a 7-item nav get the least attention. Put your most important items at positions 1 and 7.

## Quantified Criteria

Navigation: most important item = position 1 or last position. Pricing table: recommended/hero plan = first or last column, not middle. Long article/page: primary CTA repeated at top and bottom. List items: don't bury the most important item at position 4–6 of a 7-item list.

## Implementation

```html
<!-- Repeat CTA at both ends of long-form page -->
<article>
  {/* Top CTA — primacy */}
  <div class="mb-8">
    <button class="btn-primary">Get started free</button>
  </div>

  {/* ... long content ... */}

  {/* Bottom CTA — recency */}
  <div class="mt-12 text-center border-t pt-12">
    <h2 class="text-2xl font-bold mb-4">Ready to start?</h2>
    <button class="btn-primary btn-lg">Get started free</button>
  </div>
</article>
```

## Test Method

List every navigation item in order. Is the most important at position 1 or last? List every pricing column. Is the best/recommended plan first or last? On any page >1 screen tall: is the primary CTA present at both top and bottom?

## Standards & Citations

Ebbinghaus (1885) serial position curve; primacy/recency effects in memory research

## Related Laws

Von Restorff Effect, Selective Attention, Goal-Gradient Effect

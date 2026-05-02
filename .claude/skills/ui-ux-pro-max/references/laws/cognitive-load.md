# Cognitive Load

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

The mental effort required to use an interface — minimize it.

## Apply

Use familiar patterns (Jakob's Law). Reduce choices. Pre-fill where possible. Use progressive disclosure. Show status clearly. Label icons.

## Anti-Pattern

Novel navigation patterns requiring learning; icon-only UIs with no labels; walls of text; requiring users to remember info from previous screens.

## Evaluate

Can a new user complete the primary task without instructions?

## Notes

Three types: intrinsic (task complexity — can't fully eliminate), extraneous (bad design — always eliminate), germane (useful mental work that builds skill). Good design eliminates extraneous load while preserving germane load when it benefits the user.

## Quantified Criteria

Primary task completable in ≤5 steps from landing. No unexplained jargon in UI-facing labels. Icon-only controls must have a visible label OR a tooltip that appears on hover/focus within 300ms. Error messages explain what to do, not just what went wrong.

## Implementation

```html
<!-- Icon with always-visible label = zero ambiguity -->
<button class="flex flex-col items-center gap-1 p-3 rounded-lg
               hover:bg-slate-100 text-slate-600">
  <svg class="w-5 h-5" aria-hidden="true"><!-- share icon --></svg>
  <span class="text-xs font-medium">Share</span>
</button>

<!-- Good error: explains WHY and WHAT TO DO -->
<p class="text-sm text-red-600 mt-1" role="alert">
  Password must be at least 8 characters and include a number.
</p>
```

## Test Method

Give a new user the product with no instructions. Time how long until primary task completion. Count all labels containing technical terms unfamiliar to your target user. Hover every icon-only button — does a tooltip appear within 300ms?

## Standards & Citations

WCAG 3.3.2 Labels or Instructions; Nielsen's 10 Usability Heuristics #6 (recognition over recall)

## Related Laws

Miller's Law, Jakob's Law, Occam's Razor

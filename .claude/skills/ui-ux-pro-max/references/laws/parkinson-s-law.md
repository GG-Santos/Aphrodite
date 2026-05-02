# Parkinson's Law

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Work expands to fill the time available. Content and attention expand to fill available space.

## Apply

Constrain content density deliberately. Don't add content just because there's empty space. Define and respect white space as a design element.

## Anti-Pattern

Padding pages with filler content; infinite scrolling that encourages endless consumption; filling every pixel because empty space 'feels wrong'.

## Evaluate

Does every element on screen serve the user's goal, or is it filling space?

## Notes

Originally about bureaucratic work expanding to fill time. In UX, the analog is: screen real estate expands to be filled — which creates density, noise, and distraction. Intentional white space is a signal of design maturity. Restraint is a skill.

## Quantified Criteria

Maximum content density: 60% of screen area used for content, 40% breathing room. Infinite scroll: only justified for genuinely endless feeds (social, news). Task time limits: use for timed processes only — never as pressure tactic. Content pages: define a natural end point (article end, section summary).

## Implementation

```html
<!-- 'Load more' instead of infinite scroll — user controls the pace -->
<div class="space-y-4">
  {visibleItems.map(item => <Item key={item.id} {...item} />)}
</div>
{hasMore && (
  <div class="text-center pt-6">
    <button
      onClick={loadMore}
      class="btn-secondary"
    >
      Load {pageSize} more results
    </button>
  </div>
)}
{!hasMore && items.length > 0 && (
  <p class="text-center text-sm text-slate-400 pt-6">
    You've seen all {items.length} results.
  </p>
)}
```

## Test Method

Count distinct spacing values used in the UI. >8 = audit for consolidation. Scroll to the bottom of every major list — is there a defined end or does it refill infinitely? Measure: does content fill available space because it has to, or because there was space?

## Standards & Citations

Parkinson (1955); Humane by Design: Finite principle

## Related Laws

Finite (Humane), Zeigarnik Effect, Occam's Razor

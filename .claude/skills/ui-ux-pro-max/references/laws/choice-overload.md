# Choice Overload

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Too many options overwhelm users and cause decision paralysis or abandonment.

## Apply

Limit visible options to 3–5 primary choices. Use progressive disclosure — reveal more on demand. Recommend defaults. Pre-select the best option.

## Anti-Pattern

Displaying all 47 filter options at once; showing every plan tier simultaneously without a 'recommended' indicator.

## Evaluate

Count primary choices on each screen. If >7, audit for consolidation or grouping.

## Notes

Also called the Paradox of Choice. Reducing options doesn't just reduce cognitive load — it can actually increase conversion and satisfaction. Users prefer fewer, better-curated options.

## Quantified Criteria

Primary choice set: ≤5 options visible without interaction. Secondary (expanded): ≤12 options. Navigation top-level items: ≤7. Dropdown length before scroll: ≤8 items. Pricing tiers: ≤4, one marked 'Recommended'.

## Implementation

```html
<!-- 3 plans max, one highlighted — avoids overload -->
<div class="grid grid-cols-3 gap-4">
  <div class="border rounded-xl p-6"><!-- Starter --></div>
  <div class="border-2 border-indigo-600 rounded-xl p-6 relative">
    <span class="absolute -top-3 left-1/2 -translate-x-1/2
                 bg-indigo-600 text-white text-xs px-3 py-1 rounded-full">
      Recommended
    </span>
    <!-- Pro -->
  </div>
  <div class="border rounded-xl p-6"><!-- Enterprise --></div>
</div>
```

## Test Method

Count all simultaneously visible interactive choices on each screen. If any screen exceeds 7, flag for consolidation. User test: ask 'which option would you pick?' — if response time >5 seconds, overload is present.

## Standards & Citations

Barry Schwartz, The Paradox of Choice (2004); Iyengar & Lepper jam study (2000)

## Related Laws

Hick's Law, Miller's Law, Occam's Razor

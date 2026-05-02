# Jakob's Law

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Users spend most of their time on other sites — they expect your site to work the same way.

## Apply

Follow platform conventions: logo top-left links home, hamburger = mobile menu, blue underline = link, X = close modal. Don't reinvent interaction patterns without strong reason.

## Anti-Pattern

Custom scroll behavior; non-standard button placements; icons with unexpected meanings; submit buttons on the left.

## Evaluate

Does every interactive element behave the way users expect from prior experience on other sites?

## Notes

Named after Jakob Nielsen. The implication is that innovation in UI has a real cost: users must learn new patterns. Innovate only when the benefit clearly outweighs the learning cost. Familiarity is a feature, not a lack of creativity.

## Quantified Criteria

Logo: top-left, links to homepage. Search: top-right or top-center, magnifying glass icon. Primary nav: horizontal top (desktop), hamburger/bottom bar (mobile). Links: visually distinct from body text (underline or color difference). Modal close: X button, top-right corner. Form submit: bottom-right of form. Destructive confirmation: red button. Breadcrumbs: left-aligned, above page title.

## Implementation

```html
<!-- Conventional modal structure — users know this pattern instantly -->
<dialog class="rounded-xl shadow-xl p-6 max-w-md w-full">
  <div class="flex items-start justify-between mb-4">
    <h2 class="text-lg font-semibold text-slate-900">Dialog Title</h2>
    <button aria-label="Close" class="p-1 rounded hover:bg-slate-100 text-slate-400">
      <XIcon class="w-5 h-5" />
    </button>
  </div>
  <p class="text-sm text-slate-600 mb-6">Content here.</p>
  <div class="flex justify-end gap-3">
    <button class="btn-secondary">Cancel</button>
    <button class="btn-primary">Confirm</button>
  </div>
</dialog>
```

## Test Method

Checklist audit: logo position, search location, nav position, close button location, link visual treatment, form submit position. Any deviation needs a strong justification — if you can't state it clearly, revert to convention.

## Standards & Citations

Nielsen Norman Group; platform conventions: Apple HIG, Material Design, W3C ARIA patterns

## Related Laws

Mental Model, Cognitive Load, Law of Similarity

# Law of Common Region

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Elements inside a bounded area are perceived as belonging together.

## Apply

Use cards, panels, borders, and background fills to group related UI elements. Avoid grouping unrelated items inside the same container.

## Anti-Pattern

A card that contains both account settings and unrelated promotions; mixing navigation and content in one visually bounded region.

## Evaluate

Does each visually bounded region contain only related items? Could removing the boundary cause confusion about what belongs together?

## Notes

One of Gestalt's grouping principles. Works even without color — a simple border or subtle background change creates a perceived 'region'. Particularly important in data-dense interfaces like dashboards where visual regions guide scanning.

## Quantified Criteria

Each card/panel contains only thematically related items. Background fill or border used for every logical group — not just whitespace alone. Nested regions: max 2 levels of visual containment before cognitive overload. Z-index: elements inside a region never visually overlap elements outside it.

## Implementation

```html
<!-- Card groups related actions and info — nothing extraneous inside -->
<article class="bg-white border border-slate-200 rounded-xl overflow-hidden">
  <div class="p-4 border-b border-slate-100">
    <h3 class="font-medium text-slate-900">Card Title</h3>
    <p class="text-sm text-slate-500 mt-0.5">Supporting detail</p>
  </div>
  <div class="p-4 flex items-center justify-between">
    <span class="text-sm text-slate-600">Status: Active</span>
    <button class="text-sm text-indigo-600 hover:text-indigo-700 font-medium">Edit</button>
  </div>
</article>
```

## Test Method

Print the page. Draw a box around every visually bounded region. For each box: list the items inside. Any item that doesn't belong to the same logical group = remove or regroup.

## Standards & Citations

Gestalt principles (Wertheimer 1923); WCAG 1.3.1 Info and Relationships

## Related Laws

Law of Proximity, Chunking, Law of Uniform Connectedness

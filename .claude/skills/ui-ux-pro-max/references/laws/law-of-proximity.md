# Law of Proximity

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Objects near each other are perceived as related.

## Apply

Put labels directly above or beside their inputs. Keep action buttons near the content they affect. Use consistent spacing scale (4/8/16/24/32px). More space = less related.

## Anti-Pattern

A form label 40px above its input; a delete button 200px away from the item it deletes; action buttons placed in headers far from their targets.

## Evaluate

For each label/input pair and each action/target pair — are they visually adjacent?

## Notes

Proximity works even without visual containers. White space is as powerful as borders for grouping. Tight spacing signals 'these belong together'; open spacing signals 'these are separate'. Consistent spacing scale (8px grid) makes proximity relationships predictable.

## Quantified Criteria

Label-to-input gap: ≤8px (label above input) or ≤12px (label beside input). Action button gap from its target content: ≤16px. Section gap between unrelated groups: ≥32px (2× the within-group gap). Error message: immediately below (≤4px) its associated field.

## Implementation

```html
<!-- Label immediately above input — 4px gap only -->
<div class="space-y-1">
  <label for="email" class="block text-sm font-medium text-slate-700">
    Email address
  </label>
  <input id="email" type="email"
    class="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm
           focus:outline-none focus:ring-2 focus:ring-indigo-500" />
  <!-- error goes here, not 20px below -->
  {error && <p class="text-xs text-red-600 mt-1">{error}</p>}
</div>
```

## Test Method

Inspect spacing between every label and its input using DevTools (box model). Label→input gap should be 4–8px. Gap between form groups should be at least 2× that. Error messages: must be the nearest text below the field — check DOM order matches visual order.

## Standards & Citations

WCAG 1.3.1; WCAG 2.5.3 Label in Name; Nielsen: match between system and real world

## Related Laws

Law of Common Region, Chunking, Law of Similarity

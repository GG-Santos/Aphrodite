# Law of Similarity

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Elements that look similar are perceived as belonging to the same group or having the same function.

## Apply

Use consistent styling for same-type elements (all primary buttons look identical). Make interactive elements visually distinct from decorative/static elements.

## Anti-Pattern

Same visual treatment for clickable buttons and decorative boxes; mixing link styles (some underlined, some not, some colored differently).

## Evaluate

Pick any two elements — does their visual similarity or difference accurately signal their relationship and function?

## Notes

Similarity via color, shape, size, or texture. The most powerful implication: interactive elements must be visually distinct from non-interactive ones. If a card looks like a button, users will try to click it. If a button looks like a card, they won't.

## Quantified Criteria

All primary buttons: identical background color, border-radius, font weight. All secondary buttons: identical outline style. All links: same underline and color treatment — never match body text color exactly. Interactive cards: identical hover state. Non-interactive elements: no cursor-pointer, no hover state that implies clickability.

## Implementation

```html
/* Design token approach: one source of truth for each interactive style */
.btn-primary {
  @apply bg-indigo-600 hover:bg-indigo-700 text-white
         px-4 py-2 rounded-lg text-sm font-medium
         transition-colors duration-150 cursor-pointer;
}
.btn-secondary {
  @apply border border-slate-300 hover:border-slate-400 text-slate-700
         px-4 py-2 rounded-lg text-sm font-medium
         transition-colors duration-150 cursor-pointer;
}
/* Never apply btn-primary styling to non-clickable elements */
```

## Test Method

Audit: find every element styled like a button. Verify it is actually clickable (has onClick or href). Find every clickable element — does it look like one of the established interactive styles? If a decorative box is styled like a card with hover states, add cursor-default and remove hover.

## Standards & Citations

WCAG 1.4.1 Use of Color; Nielsen Heuristic #4 Consistency and Standards

## Related Laws

Jakob's Law, Law of Proximity, Von Restorff Effect

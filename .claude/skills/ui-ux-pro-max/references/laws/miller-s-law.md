# Miller's Law

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

The average person can keep about 7 (±2) items in working memory at once.

## Apply

Cap navigation items at 7. Break long lists with pagination or grouping. Group form sections. Show ≤7 options in dropdowns before scrolling.

## Anti-Pattern

Navigation with 12 items; 15-item dropdown as the first interaction; 10-step form with no section headers.

## Evaluate

Count any list or set of simultaneous choices. If >9, break it up, paginate, or group.

## Notes

Miller's original 1956 paper was about working memory capacity ('The Magical Number Seven, Plus or Minus Two'). Note that chunked items (grouped categories) each count as one item — so a nav with 7 labeled groups is fine even with 30 total items underneath.

## Quantified Criteria

Working memory capacity: 4 ± 1 items (updated from Miller's original 7 ± 2 — Cowan 2001). Navigation: ≤7 top-level items. Unordered list without grouping: ≤9 items before paginate/filter. Form fields without section break: ≤5 fields. Dropdown items: ≤8 before scroll or grouping. Multi-step flow without phase break: ≤5 steps.

## Implementation

```html
<!-- Long select: group options with optgroup -->
<select class="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm">
  <optgroup label="United States">
    <option>New York</option>
    <option>California</option>
  </optgroup>
  <optgroup label="Europe">
    <option>United Kingdom</option>
    <option>Germany</option>
  </optgroup>
</select>

<!-- List too long: add pagination at 10 items -->
{items.slice(0, 10).map(item => <Item key={item.id} {...item} />)}
{items.length > 10 && <button>Show {items.length - 10} more</button>}
```

## Test Method

Count items in every flat list, nav, dropdown. Flag any >9. Count fields in every form section. Flag any >6. For lists >9: do they support search or filtering? If not, add it.

## Standards & Citations

Miller (1956); Cowan (2001) revised capacity to 4±1; WCAG 2.4.9 Link Purpose

## Related Laws

Chunking, Choice Overload, Hick's Law

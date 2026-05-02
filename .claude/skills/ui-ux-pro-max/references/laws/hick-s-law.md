# Hick's Law

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Decision time grows logarithmically with the number and complexity of choices.

## Apply

Reduce navigation items. Offer smart defaults. Use wizards for complex setups. Pre-select the most common option. Break complex decisions into sequential simpler ones.

## Anti-Pattern

Mega-menus with 50 items; settings pages with 30 toggles displayed at once; choosing a plan with 8 tiers shown simultaneously.

## Evaluate

Count navigation items. Primary nav should be ≤7 items; ideally ≤5.

## Notes

The formula is RT = a + b × log₂(n). Crucially, this applies to recognition (choosing from a list) more than recall. Removing items from a menu doesn't mean users lose access — it means they need to think less. Use search or progressive filtering for large option sets.

## Quantified Criteria

Top-level navigation: ≤7 items (ideally 5). Dropdown/submenu: ≤12 items before grouping. Dashboard action toolbar: ≤5 primary actions visible. Settings page: group into ≤7 named sections. Wizard step count: ≤7 steps; break longer flows into phases.

## Implementation

```html
<!-- 5-item nav — clean, fast decision -->
<nav class="flex items-center gap-1">
  {['Home', 'Projects', 'Analytics', 'Team', 'Settings'].map(item => (
    <a key={item}
       href={`/${item.toLowerCase()}`}
       class="px-3 py-2 text-sm font-medium rounded-lg
              text-slate-600 hover:text-slate-900 hover:bg-slate-100
              aria-[current=page]:bg-indigo-50 aria-[current=page]:text-indigo-700">
      {item}
    </a>
  ))}
</nav>
```

## Test Method

List every navigation item in the primary nav. Count them. If >7, merge or demote. List every action button visible on the most-used screen. If >5 primary actions, hide secondary ones. User test: 'How would you get to [feature]?' — if they hesitate >3 seconds, nav is too complex.

## Standards & Citations

Hick & Hyman (1952); Nielsen Heuristic #8: Aesthetic and Minimalist Design

## Related Laws

Choice Overload, Miller's Law, Occam's Razor

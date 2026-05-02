# Pareto Principle

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Roughly 80% of effects come from 20% of causes. In UX: 80% of usage comes from 20% of features.

## Apply

Identify the top 20% of features (by usage) and optimize them relentlessly. Surface them prominently. Don't bury the most-used actions in menus.

## Anti-Pattern

Giving equal prominence to all features; burying frequently used actions to 'keep the UI clean'; optimizing rarely-used edge cases.

## Evaluate

What are the 3 most-used actions in this product? Are they front and center?

## Notes

Use analytics to find your 20%. Common finding: the 'primary' features the product team thinks are most important aren't the features users actually use most. The Pareto Principle reframes design priority from 'what's most interesting' to 'what's most used'.

## Quantified Criteria

Top 3 user actions must be reachable in ≤2 clicks from any screen. Primary CTA: above the fold on all breakpoints. Most-used feature: in primary navigation, not submenu. Settings: frequently changed settings surfaced at top of settings page.

## Implementation

```html
<!-- Analytics-driven nav: most used first -->
// From analytics: 78% of sessions touch Dashboard, Projects, or Reports
// → these get top-level nav slots

const primaryNav = [
  { label: 'Dashboard', href: '/', icon: HomeIcon },    // 52% of clicks
  { label: 'Projects', href: '/projects', icon: FolderIcon }, // 31%
  { label: 'Reports', href: '/reports', icon: ChartIcon },    // 17%
];
// Everything else goes into a "More" dropdown
```

## Test Method

Pull analytics: top 5 most-clicked elements per page. Are they all reachable within 2 clicks? Are they all above the fold? If the most-used action is buried in a submenu, promote it.

## Standards & Citations

Pareto (1896); Nielsen: identify frequently used features for prominent placement

## Related Laws

Hick's Law, Occam's Razor, Selective Attention

# Occam's Razor

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Among solutions that work equally well, the simplest one is best.

## Apply

Cut features that don't serve core use cases. Prefer one clear interaction path over multiple convoluted ones. Remove any UI element that doesn't earn its space.

## Anti-Pattern

Feature bloat; settings dialogs with 50 options; overcomplicated navigation; modals within modals.

## Evaluate

For each UI element: what happens if we remove it? If the answer is 'nothing important', remove it.

## Notes

Applied to UX: simplicity is not about fewer features — it's about fewer explanations needed. A feature is simple if the user doesn't need to think about it. Complexity accumulates silently; regular audits against Occam's Razor prevent feature bloat from compounding.

## Quantified Criteria

Each UI element must serve ≥1 of: user goal, system feedback, navigation, data display. Decorative-only elements: ≤20% of screen real estate. Settings page: every setting must be changed by >5% of users annually or be removed/hidden. No onboarding step that doesn't directly enable the user's first meaningful action.

## Implementation

```html
<!-- Remove what users don't use: audit before adding -->
// Before adding any new UI element, ask:
// 1. Which user goal does this serve?
// 2. What's the analytics evidence users need this?
// 3. What existing element could absorb this function?
// If no clear answer to #1, don't ship it.

// Anti-pattern: social share buttons on a B2B SaaS dashboard
// (analytics will show <0.1% usage — remove)
```

## Test Method

Analytics audit: for every interactive element, get click rate over 30 days. Elements with <1% click rate are candidates for removal. Ask the team: 'What would break if we removed this?' — if the answer is 'nothing important', remove it.

## Standards & Citations

William of Ockham (14th c.); Nielsen Heuristic #8 Aesthetic and Minimalist Design

## Related Laws

Pareto Principle, Cognitive Load, Hick's Law

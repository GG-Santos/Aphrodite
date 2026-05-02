# Mental Model

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Users approach interfaces with pre-existing expectations about how things work based on prior experience.

## Apply

Name features what users actually call them (not internal jargon). Structure flows to match the user's expected sequence. Use familiar metaphors (shopping cart, inbox, folder).

## Anti-Pattern

Technical jargon labels that only engineers understand; flows that skip steps users expect; metaphors that don't map to real-world equivalents.

## Evaluate

Do user tests reveal surprise at any step? Surprise = mental model mismatch. Fix mismatches, not users.

## Notes

Users build mental models from past experience. When UI matches the mental model, it feels intuitive. When it doesn't, it feels broken — even if it's technically correct. Discovery: your mental model as a designer is almost certainly wrong about your users. Test early, test often.

## Quantified Criteria

All user-facing labels must match terms used in user research (not internal product names). Checkout flow: follows browse → cart → shipping → payment → confirm sequence. File management: folder metaphor with drag-and-drop where expected. Undo: Ctrl/Cmd+Z works in any text input. Settings: hierarchical, not flat — grouped by topic.

## Implementation

```html
<!-- Shopping cart icon + count: universally understood -->
<button aria-label={`Cart, ${count} items`}
  class="relative p-2 rounded-lg hover:bg-slate-100">
  <ShoppingCartIcon class="w-6 h-6 text-slate-700" />
  {count > 0 && (
    <span class="absolute -top-1 -right-1 w-5 h-5 rounded-full
                 bg-red-500 text-white text-xs flex items-center justify-center font-medium">
      {count}
    </span>
  )}
</button>
```

## Test Method

List every label in the UI. For each: would your target user use this exact word? Run a card sort: give users feature names on cards, ask them to group them. Compare groupings to your nav structure — mismatches = mental model mismatch. Tree test your navigation: ask users to find 5 key features.

## Standards & Citations

WCAG 3.2 Predictable; Nielsen Heuristic #2 Match between system and real world

## Related Laws

Jakob's Law, Cognitive Load, Paradox of the Active User

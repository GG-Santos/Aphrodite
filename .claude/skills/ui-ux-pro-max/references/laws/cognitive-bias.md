# Cognitive Bias

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Systematic mental shortcuts affect perception and decisions. Design should account for them — not exploit them.

## Apply

Use anchoring ethically (show original price before discount only when real). Use social proof honestly. Be aware of confirmation bias in your own design decisions — test with users who aren't like you.

## Anti-Pattern

Fake scarcity countdowns, manipulative default selections, misleading price anchors, dark patterns that exploit loss aversion.

## Evaluate

Does any element of this UI exploit a bias in a way the user would object to if they noticed?

## Notes

Common biases in UI: anchoring (first number seen sets expectations), framing (how options are presented), loss aversion (losses hurt more than gains feel good), status quo bias (users stick with defaults). Ethical design works with these biases, not against the user's interests.

## Quantified Criteria

Price anchors: only show strikethrough price when it was a real previous price. Social proof: review counts and ratings drawn from live verified data, not cached/rounded. Default selections: pre-selected option must be the best choice FOR THE USER, not for revenue. No countdown timers unless tied to a real server-side expiry.

## Implementation

```html
<!-- Ethical anchor: show real original price with clear label -->
<div class="flex items-baseline gap-2">
  <span class="text-2xl font-bold text-slate-900">$79</span>
  <span class="text-sm text-slate-500 line-through">$99</span>
  <span class="text-xs bg-green-100 text-green-700 px-2 py-0.5 rounded">
    Save 20% — ends Dec 31
  </span>
</div>
```

## Test Method

For each persuasive element (countdown, scarcity, social proof, anchor price): verify the data is real and server-verified. Ask: 'If a journalist saw this, would they write a story about it?' If yes, redesign.

## Standards & Citations

FTC Endorsement Guides (16 CFR Part 255); EU Omnibus Directive (2021/771)

## Related Laws

Fake Urgency (Deceptive), Fake Scarcity (Deceptive), Selective Attention

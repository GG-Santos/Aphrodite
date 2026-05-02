# Peak-End Rule

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

People judge an experience by its most intense moment (peak) and its ending — not the total sum.

## Apply

Design memorable, delightful moments at key points (successful purchase, onboarding completion). Make the ending exceptional (confirmation screens, success states). Avoid bad peaks (error states) and bad endings.

## Anti-Pattern

Generic '✓ Order Confirmed' text; anticlimactic completion screens; flows that just stop without closure or next steps.

## Evaluate

What's the peak moment of delight in this flow? What's the ending experience? Are both excellent?

## Notes

From Kahneman & Tversky. The 'remembering self' judges experiences differently than the 'experiencing self'. A mostly-painful experience with a great ending is remembered better than a mostly-pleasant one with a bad ending. Invest heavily in success states and error recovery.

## Quantified Criteria

Success state: distinct visual design (not default page), appears within 200ms of completion. Completion copy: specific ('Your order #1234 is confirmed') not generic ('Done!'). Next step always present on success screen. Error recovery: explains exactly what to fix and pre-fills what was valid. No flow ends on an error state — always provide a recovery path.

## Implementation

```html
<!-- Success state: distinct, specific, with next step -->
<div class="text-center py-16">
  <div class="w-16 h-16 mx-auto mb-4 rounded-full bg-green-100
              flex items-center justify-center animate-[pop_0.3s_ease-out]">
    <CheckIcon class="w-8 h-8 text-green-600" />
  </div>
  <h1 class="text-2xl font-semibold text-slate-900 mb-2">
    Order confirmed!
  </h1>
  <p class="text-slate-500 mb-1">Order #1234 · Ships in 2–3 days</p>
  <p class="text-slate-500 mb-8">Confirmation sent to you@example.com</p>
  <div class="flex justify-center gap-3">
    <a href="/orders/1234" class="btn-secondary">View order</a>
    <a href="/" class="btn-primary">Continue shopping</a>
  </div>
</div>
```

## Test Method

Complete every major flow (sign up, purchase, form submit). Screenshot the final screen. Evaluate: Is it visually distinct? Specific? Does it tell you exactly what happened? Does it give a clear next step? Rate each success screen 1–5. Anything <4 needs redesign.

## Standards & Citations

Kahneman & Tversky (1999); Nielsen: error recovery should be painless

## Related Laws

Goal-Gradient Effect, Flow, Zeigarnik Effect

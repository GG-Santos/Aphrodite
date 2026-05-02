# Confirmshaming

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Opt-out buttons are written to emotionally manipulate users into accepting offers they would otherwise decline.

## Definition

The user is emotionally manipulated into accepting an offer by making the decline option feel shameful, stupid, or self-destructive (e.g., 'No thanks, I don't want to save money').

## How It Harms Users

Exploits emotional vulnerability to override rational decision-making. Users feel judged for exercising a legitimate choice. Damages brand trust when noticed.

## Examples

- 'No thanks, I hate saving money.' as the dismiss button
- 'I'll stay ignorant about my health' as opt-out of newsletter
- 'No, I don't want to be a great parent' as decline for parenting app
- Exit intent popup with shame-framed dismiss copy

## How to Avoid It

Write all opt-out and dismiss copy neutrally: 'No thanks', 'Maybe later', 'Decline', 'Not now'. Never editorialize the user's choice. The accept copy should carry the value proposition — not the decline copy.

## Ethical Alternative

Strong, honest accept copy is more persuasive than shame. 'Save 30% today' is better than shaming the alternative. Users who opt in voluntarily are better customers.

## Detection in Code Review

Flag these patterns during audit:

- Dismiss button copy contains words like 'hate', 'ignore', 'miss out', 'stay ignorant'
- Opt-out copy is longer or more negative than opt-in copy
- A/B test using shame-framed dismiss vs neutral dismiss (itself manipulative if shame wins)
- Popup dismiss button requires reading a shame statement to find 'No thanks'

## Regulatory Risk

EU Dark Patterns regulation (DSA Art. 25, 2022): prohibits manipulative practices. Norwegian Consumer Authority (2021): ruled confirmshaming by several companies unlawful. FTC: patterns that exploit emotional vulnerability can constitute unfair practices under FTC Act.

## Compliant Implementation

```html
<!-- Neutral opt-out copy — no editorializing -->
<div class="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
  <div class="bg-white rounded-xl p-6 max-w-sm w-full">
    <h2 class="font-semibold text-lg mb-2">Get 20% off your first order</h2>
    <p class="text-sm text-slate-600 mb-6">
      Join 50,000 subscribers for weekly deals and early access.
    </p>
    <div class="space-y-2">
      <button class="btn-primary w-full">Subscribe and save</button>
      {/* Neutral: doesn't shame the choice */}
      <button
        onClick={dismiss}
        class="w-full text-center text-sm text-slate-500 hover:text-slate-700 py-2"
      >
        No thanks
      </button>
    </div>
  </div>
</div>
```

## Known Enforcement Cases

Multiple fashion retailers (EU): Norwegian Consumer Authority Netthandel investigations (2022) found confirmshaming unlawful in several major e-commerce sites. Dark Patterns Tip Line (Princeton/Chicago): confirmshaming documented in 14.7% of 53,000 shopping sites studied.

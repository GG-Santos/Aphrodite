# Goal-Gradient Effect

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Motivation to complete a goal increases as users get closer to it.

## Apply

Show progress explicitly (step 2 of 5, 60% complete). Use progress bars. Show how many items remain. Reward milestones with micro-celebrations.

## Anti-Pattern

Multi-step flows with no progress indication; infinite-seeming forms; profile completion with no meter.

## Evaluate

At every step of every multi-step flow, does the user know exactly how far they are from completion?

## Notes

Loyalty punch cards exploit this: people are more likely to complete a card after getting their first stamp. In UI, this means a partially-filled progress bar motivates more than an empty one — which is why some products give 'free' head-start progress in onboarding.

## Quantified Criteria

Multi-step flows: step indicator always visible showing current/total (e.g., 'Step 2 of 4'). Onboarding: % complete shown if >3 steps. Profile completion: meter shown until 100%. Progress bar fills left-to-right. First step should feel achievable: <60 seconds to complete step 1.

## Implementation

```html
<!-- Step indicator: always visible, never hidden on mobile -->
<nav aria-label="Progress" class="mb-8">
  <ol class="flex items-center gap-2">
    {steps.map((step, i) => (
      <li key={step.id} class="flex items-center gap-2">
        <span class={`w-7 h-7 rounded-full flex items-center justify-center text-sm font-medium
          ${i < current ? 'bg-indigo-600 text-white'
          : i === current ? 'border-2 border-indigo-600 text-indigo-600'
          : 'border-2 border-slate-300 text-slate-400'}`}>
          {i < current ? '✓' : i + 1}
        </span>
        {i < steps.length - 1 && (
          <div class={`h-0.5 w-8 ${i < current ? 'bg-indigo-600' : 'bg-slate-200'}`} />
        )}
      </li>
    ))}
  </ol>
</nav>
```

## Test Method

Screenshot each step of every multi-step flow. Verify progress indicator is visible in every screenshot. Verify current step is clearly differentiated. Time step 1 completion — if >90 seconds, redesign to reduce entry barrier.

## Standards & Citations

Hull (1932) original maze study; WCAG 2.4.8 Location (AAA)

## Related Laws

Zeigarnik Effect, Flow, Peak-End Rule

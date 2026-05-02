# Selective Attention

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Users focus on stimuli relevant to their current goal — everything else is effectively invisible.

## Apply

Put critical information in the user's focus path. Reduce visual noise. Use contrast and hierarchy to direct attention. Important warnings need to be impossible to miss.

## Anti-Pattern

Important disclaimers in small gray text; critical alerts styled like secondary content; warnings below the fold.

## Evaluate

Where does the eye go first on this screen? Is that the most important element?

## Notes

The 'inattentional blindness' phenomenon (gorilla video experiment) shows users miss obvious things when focused on a task. This means: warnings placed outside the task flow will be missed, required fields buried in long forms will be skipped, and terms buried in dense text will not be read.

## Quantified Criteria

Primary CTA: highest contrast element on screen (contrast ratio ≥4.5:1 against background). Critical alerts (destructive, error): use red + icon + bold — never just color alone. Important disclaimer: minimum 14px, contrast ≥4.5:1, above the relevant action. Background decoration: contrast <1.5:1 against surrounding area (invisible when not focused on). F-pattern awareness: critical info in top-left quadrant or first 2 lines.

## Implementation

```html
<!-- Alert: color + icon + text — never color alone -->
<div role="alert"
  class="flex gap-3 p-4 rounded-lg bg-red-50 border border-red-200">
  <AlertCircle class="w-5 h-5 text-red-500 flex-shrink-0 mt-0.5"
    aria-hidden="true" />
  <div>
    <p class="text-sm font-medium text-red-800">
      Payment declined
    </p>
    <p class="text-sm text-red-700 mt-0.5">
      Check your card details and try again.
    </p>
  </div>
</div>
```

## Test Method

Take a screenshot. Apply a Gaussian blur (radius 10px in any image editor). The primary CTA must still be identifiable as the focal point. Chrome DevTools: inspect any alert or important disclaimer — check contrast ratio in Accessibility panel. Must be ≥4.5:1.

## Standards & Citations

WCAG 1.4.3 Contrast Minimum (4.5:1 text); WCAG 1.4.11 Non-text Contrast (3:1); WCAG 1.4.1 Use of Color

## Related Laws

Von Restorff Effect, Aesthetic-Usability Effect, Cognitive Bias

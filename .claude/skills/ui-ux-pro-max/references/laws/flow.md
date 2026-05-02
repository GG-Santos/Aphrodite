# Flow

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Users enter a state of focused engagement when challenge matches skill and feedback is immediate.

## Apply

Match task difficulty to user skill level. Provide immediate feedback on actions. Eliminate interruptions during key tasks. Progress indicators help maintain state.

## Anti-Pattern

Checkout flows interrupted by popups; modal dialogs during form completion; unclear progress; error messages that reset the form.

## Evaluate

During the primary user journey, count interruptions. Goal: zero.

## Notes

Flow state (Mihaly Csikszentmihalyi) requires: clear goals, immediate feedback, challenge-skill balance, and freedom from distraction. Designing for flow means protecting the user's attention bubble, especially during high-stakes flows like checkout or onboarding.

## Quantified Criteria

Zero modal interruptions during primary task completion paths (checkout, onboarding, core action). No navigation away from task without confirmation if progress would be lost. Form auto-saves or warns before navigation if >30 seconds of input exists. Progress always visible during multi-step flows.

## Implementation

```html
<!-- Warn before navigation destroys progress -->
useEffect(() => {
  const handler = (e) => {
    if (hasUnsavedChanges) {
      e.preventDefault();
      e.returnValue = ''; // triggers browser dialog
    }
  };
  window.addEventListener('beforeunload', handler);
  return () => window.removeEventListener('beforeunload', handler);
}, [hasUnsavedChanges]);

<!-- No popups during checkout: defer newsletter until post-purchase -->
{orderComplete && !hasSeenNewsletter && (
  <NewsletterPrompt /> // shown AFTER success, never during flow
)}
```

## Test Method

Map the primary user journey. Mark every step. Note any point where a modal, banner, popup, or redirect can interrupt. Goal: zero interruptions. Test: start checkout/onboarding, count any interruptions before completion.

## Standards & Citations

Nielsen Heuristic #4: Consistency and Standards; #8: Aesthetic and Minimalist Design

## Related Laws

Goal-Gradient Effect, Doherty Threshold, Zeigarnik Effect

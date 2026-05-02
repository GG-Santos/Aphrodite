# Nagging

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Users are repeatedly interrupted by requests or prompts they have already dismissed.

## Definition

The user is persistently interrupted by the same prompts — review requests, upgrade upsells, notification permission requests, cookie banners — that reappear immediately or shortly after dismissal.

## How It Harms Users

Degrades user experience and increases frustration. Trains users to dismiss everything reflexively, including important messages. 'Notification fatigue' causes important prompts to be ignored.

## Examples

- App review prompt appearing after every 3rd session regardless of dismissal
- Cookie consent banner that reappears on every page load after dismissal
- Weekly 'upgrade to premium' modal that ignores previous dismissals
- Push notification permission request that reappears immediately after 'not now'

## How to Avoid It

Respect dismissals. Log dismissals persistently. If a user dismisses a prompt, don't show it again for ≥30 days minimum. Limit to one interruptive prompt per session. Time prompts contextually, not by schedule.

## Ethical Alternative

Well-timed, contextual prompts shown once at the right moment (after a positive experience, at a natural pause) convert significantly better than repeated interruption. One good moment beats ten bad ones.

## Detection in Code Review

Flag these patterns during audit:

- Review prompt: `if (sessionCount % 3 === 0) showReviewPrompt()` — no dismissal check
- Notification permission prompt on first app launch before user has experienced value
- `localStorage.removeItem('dismissed_newsletter')` called on page navigation (resets dismissal)
- Cookie consent banner has no persistent 'reject' state — returns on every visit
- Upgrade modal `useEffect` runs on every dashboard load regardless of previous dismissals
- Push notification re-request after user already denied browser permission

## Regulatory Risk

GDPR: consent must be freely given — repeated nagging to accept undermines free consent. EU ePrivacy Directive: cookie consent must not be 'nudged' through repeated requests. French CNIL (2022): guidelines prohibit making accept easier than reject for cookies. Apple App Store (2022): apps may request review prompt only 3 times per year.

## Compliant Implementation

```html
// Respect dismissals with 30-day expiry — no exceptions
const usePrompt = (key, { cooldownDays = 30 } = {}) => {
  const storageKey = `prompt_${key}`;

  const dismiss = () => {
    localStorage.setItem(storageKey, JSON.stringify({
      dismissed: true,
      until: Date.now() + cooldownDays * 86400000,
    }));
  };

  const shouldShow = () => {
    const stored = JSON.parse(localStorage.getItem(storageKey) ?? 'null');
    if (!stored) return true;
    if (stored.until && stored.until < Date.now()) {
      localStorage.removeItem(storageKey); // cooldown expired
      return true;
    }
    return false;
  };

  return { dismiss, shouldShow };
};

// Review prompt: Apple-compliant timing
const useReviewPrompt = () => {
  const { dismiss, shouldShow } = usePrompt('review', { cooldownDays: 120 });
  const { sessionCount } = useAnalytics();

  // Only after demonstrable value (session 10+), respects dismissals
  useEffect(() => {
    if (sessionCount >= 10 && shouldShow()) {
      showReviewPrompt();
    }
  }, [sessionCount]);
};
```

## Known Enforcement Cases

French CNIL enforcement (2022): Google fined €150M, Facebook fined €60M for cookie consent nagging. Apple App Store policy change (2016): app review prompts limited to 3/year after developer abuse. EDPB Dark Patterns Guidelines (2022): repeated cookie consent requests explicitly cited as violation.

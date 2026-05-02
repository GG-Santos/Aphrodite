# Respectful

**Source:** https://humanebydesign.com/principles/respectful
**Category:** Humane by Design

## Summary

Respect users' time, attention, and mental state. Technology should work alongside human priorities, not against them.

## Description

Respectful design draws from the concept of 'calm technology' — creating digital experiences that inform on the periphery of attention rather than demanding it. Notifications should match their urgency to their delivery method. Interactions should respect context and timing.

## Practices

### Align urgency to delivery method
Critical: push notification. Normal: in-app badge. Low: weekly digest email. Don't push-notify for 'someone liked your photo.'

### User-configurable notifications
Let users choose what notifies them, when, and how. Granular per-type controls, not all-or-nothing toggles.

### Full text in email notifications
Don't send 'You have a new message. Click to read.' Include the actual content so users don't need to open the app.

### Respect context
No marketing emails at 3am. No 'you haven't visited in 2 days' guilt trips. Honor Do Not Disturb and quiet hours.

### Calm technology
Design to inform, not to demand. Information available at the periphery of attention when needed; invisible otherwise.


## Design Checklist

- [ ] Notification defaults are conservative (most off by default, opt-in for non-critical)
- [ ] Notification types can be configured individually per category
- [ ] Email digests include full content, not teasers that require app opens
- [ ] No re-engagement emails styled as personal messages from the team
- [ ] Marketing respects timezone and quiet hours
- [ ] Dismissed prompts respected for ≥30 days

## Anti-Patterns (Avoid)

- Defaulting all notification types to ON
- Re-engagement emails with manufactured urgency ('Your account will be deleted!')
- Notification bait: notifying about trivial events to drive app opens
- Email subject lines designed to feel personal but are fully automated
- Interrupting users in the middle of tasks with unrelated prompts

## Related Principles

Resilient, Transparent, Empowering

## Code Review Flags

Flag these patterns during code review:

- `Notification config: `pushEnabled: true, emailEnabled: true` as defaults`
- `All notification types under single 'Notifications: ON/OFF' toggle (no granularity)`
- `Re-engagement email subject: 'We miss you!' or 'Are you still there?' (guilt framing)`
- `Email notification that says 'You have a new message' without the message content`
- `Prompt dismissed via `localStorage.setItem('dismissed', true)` but no expiry date`
- `Marketing email sent at UTC midnight (hits users at arbitrary local times)`
- `Push notification for 'Someone viewed your profile' (low urgency, high interruption)`

## Regulatory Context

CAN-SPAM Act (US): commercial email must have one-click unsubscribe, honored within 10 days. CASL (Canada): express or implied consent required before sending commercial messages. GDPR: marketing emails require explicit opt-in (soft opt-in exception narrow). EU ePrivacy Directive: electronic marketing requires prior consent.

## Compliant Implementation

```jsx
// Granular notification defaults — most OFF, critical ON
const defaultNotifications = {
  // Critical — on by default
  security_alerts: { push: true, email: true },
  purchase_confirmations: { push: true, email: true },
  // Social — off by default, user opts in
  new_follower: { push: false, email: false },
  likes: { push: false, email: false },
  // Marketing — always off by default
  product_updates: { push: false, email: false },
  newsletters: { push: false, email: false },
};

// Respect dismissals — 30-day expiry
const dismiss = (key) => {
  const expiry = Date.now() + 30 * 24 * 60 * 60 * 1000; // 30 days
  localStorage.setItem(`dismissed_${key}`, JSON.stringify({ expiry }));
};
const isDismissed = (key) => {
  const stored = JSON.parse(localStorage.getItem(`dismissed_${key}`) ?? 'null');
  return stored && stored.expiry > Date.now();
};
```

## Metrics

Email unsubscribe rate per campaign (>0.5% = content not meeting expectations). Push notification opt-out rate (if >20% opt out in first week, defaults too aggressive). App notification permission grant rate (iOS: <50% grant = prompting too early or too broadly). Support tickets about 'too many emails/notifications' (goal: trending to zero).

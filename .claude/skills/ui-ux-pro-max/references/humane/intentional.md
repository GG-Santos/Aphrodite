# Intentional

**Source:** https://humanebydesign.com/principles/intentional
**Category:** Humane by Design

## Summary

Use friction deliberately to protect users from mistakes and manipulation. Prioritize long-term wellbeing over short-term conversion.

## Description

Intentional design treats friction as a tool, not an obstacle. Some decisions benefit from deliberate slowdown. By incorporating positive friction, protecting user data by default, and prioritizing long-term wellbeing over immediate gains, products earn trust.

## Practices

### Manual speed bumps
Confirmation dialogs for destructive or irreversible actions (delete, cancel subscription, send to all contacts). Make the user pause and confirm.

### Algorithmic speed bumps
Use ML or rules to flag potentially harmful content before posting — not just after. Slow down content showing signals of harassment.

### Positive friction
Make some important decisions slightly harder on purpose. 'Are you sure?' before unfriending, before bulk actions, before sharing sensitive data.

### Moderation nudges
'You've been scrolling for 30 minutes. Take a break?' Offer — don't force. Respect the user's choice to continue.

### No dark enrollment
Never enroll users in subscriptions, lists, or trials without explicit, informed, active consent.


## Design Checklist

- [ ] Destructive actions require a confirmation step
- [ ] Subscribe/trial enrollment is explicit opt-in with clear pricing
- [ ] Bulk actions have a confirmation step
- [ ] Take-a-break feature offered for long sessions
- [ ] No pre-checked consent boxes
- [ ] No subscription enrollment buried in fine print

## Anti-Patterns (Avoid)

- One-click delete with no undo or confirmation
- Pre-checked 'add to mailing list' boxes at checkout
- Confirm/Cancel buttons where Cancel is styled to look primary
- Frictionless enrollment in recurring subscriptions without clear disclosure
- Hiding subscription terms in footnotes

## Related Principles

Finite, Inclusive, Resilient

## Code Review Flags

Flag these patterns during code review:

- `DELETE/destroy endpoint called immediately on button click, no confirmation`
- ``<input type='checkbox' checked>` for marketing subscription at account creation`
- `Trial enrollment with `autoEnroll: true` and no pre-trial disclosure`
- `Cancel button with `aria-label` containing 'dismiss' on a destructive confirmation dialog`
- `Subscription upgrade with no visible billing cycle or next charge date`
- ``window.location = '/subscribe'` triggered without user gesture`
- `Pre-selected upsell at checkout with no way to deselect without reading fine print`

## Regulatory Context

FTC Act Section 5: unfair or deceptive acts (pre-checked boxes, buried terms). EU Consumer Rights Directive (2011/83/EU): requires explicit consent for additional charges. Restore Online Shoppers' Confidence Act (ROSCA, US): prohibits negative-option marketing without explicit consent. GDPR: consent must be freely given, specific, informed, and unambiguous — pre-ticked boxes invalid.

## Compliant Implementation

```jsx
// Confirmation dialog for destructive actions
const DeleteButton = ({ onDelete }) => {
  const [confirming, setConfirming] = useState(false);

  if (confirming) return (
    <div class="p-4 border border-red-200 bg-red-50 rounded-lg">
      <p class="text-sm font-medium text-red-900 mb-3">
        Delete this project? This cannot be undone.
      </p>
      <div class="flex gap-2">
        <button onClick={() => setConfirming(false)} class="btn-secondary text-sm">
          Cancel
        </button>
        <button onClick={onDelete} class="btn-danger text-sm">
          Yes, delete
        </button>
      </div>
    </div>
  );

  return (
    <button onClick={() => setConfirming(true)} class="text-sm text-red-600 hover:text-red-700">
      Delete project
    </button>
  );
};

<!-- Trial sign-up: terms before payment, not after -->
<div class="bg-amber-50 border border-amber-200 rounded-lg p-4 mb-4 text-sm">
  <p class="font-medium text-amber-900">Free for 14 days, then $12/month</p>
  <p class="text-amber-700 mt-1">
    Cancel anytime before {trialEndDate} to avoid charges.
    <a href="/cancel" class="underline ml-1">How to cancel</a>
  </p>
</div>
```

## Metrics

Chargeback rate: <0.5% of transactions (industry baseline; higher = hidden subscription issues). Pre-checked box conversion vs opt-in conversion quality (opt-in users have lower churn). Support tickets containing 'I didn't know I was subscribing' (goal: zero).

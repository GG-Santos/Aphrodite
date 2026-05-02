# Hard to Cancel

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Signing up is frictionless; cancelling requires excessive steps, phone calls, or deliberate obstruction.

## Definition

The user finds it easy to subscribe or sign up, but when they want to cancel, they encounter a deliberate obstacle course of extra steps, mandatory retention flows, phone requirements, or hidden options.

## How It Harms Users

Traps users in subscriptions through deliberate friction rather than genuine value. Generates chargebacks, complaints, and regulatory action. Damages brand reputation.

## Examples

- Cancel button hidden deep in account settings with no search visibility
- Cancellation requires calling customer support during business hours
- Mandatory retention flow of 4+ screens before cancellation is confirmed
- 'Pause' option offered as the only visible choice when cancel is the goal

## How to Avoid It

Cancellation must be as easy as subscription: online, self-service, ≤3 steps, no mandatory phone call. 'Pause' can be offered — as an option, after cancellation is confirmed.

## Ethical Alternative

Easy exit builds long-term trust. Users who leave on good terms come back. An optional exit survey (after cancellation is confirmed, not blocking it) gives genuine feedback without holding users hostage.

## Detection in Code Review

Flag these patterns during audit:

- Cancel subscription endpoint doesn't exist in the API — only deactivate/pause
- Cancellation page requires calling phone number or emailing support
- Cancel flow has >3 screens before confirmation
- Cancel button absent from account settings — requires searching help docs
- 'Pause' offered as the primary visible option when user searched for 'cancel'
- Cancellation modal shows retention offers on 3+ sequential screens before confirming cancel

## Regulatory Risk

FTC 'Click to Cancel' Rule (2024): subscription cancellations must be as easy as signup — same number of steps, same channel. EU Consumer Rights Directive: cancellation must be simple and accessible. UK CMA: Investigated and required changes from multiple subscription services (2023). California AB 2760 (2018): online subscriptions must be cancellable online if signed up online. New York State: similar online cancellation requirement.

## Compliant Implementation

```html
// Cancel flow: 2 steps maximum — no obstacles
const CancelSubscriptionFlow = () => {
  const [step, setStep] = useState('confirm'); // 'confirm' | 'done'

  if (step === 'done') return (
    <div class="text-center py-8">
      <CheckIcon class="w-12 h-12 text-green-500 mx-auto mb-3" />
      <h2 class="font-semibold text-lg mb-1">Subscription cancelled</h2>
      <p class="text-slate-600 text-sm">
        You'll have access until {formatDate(accessUntil)}. No further charges.
      </p>
      {/* Optional: exit survey AFTER cancellation, not blocking it */}
      <button onClick={() => setShowSurvey(true)} class="text-sm text-slate-500 mt-4 underline">
        Tell us why you cancelled (optional)
      </button>
    </div>
  );

  return (
    <div class="max-w-md mx-auto">
      <h2 class="font-semibold text-lg mb-2">Cancel subscription?</h2>
      <p class="text-slate-600 text-sm mb-6">
        Your access continues until {formatDate(nextBillingDate)}.
        You won't be charged again.
      </p>
      <div class="flex gap-3">
        <button onClick={() => navigate('/settings')} class="btn-secondary flex-1">
          Keep subscription
        </button>
        <button onClick={handleCancel} class="btn-danger flex-1">
          Confirm cancel
        </button>
      </div>
    </div>
  );
};
```

## Known Enforcement Cases

FTC v. Amazon Prime (2023): FTC sued Amazon for making Prime cancellation deliberately difficult; settled 2024. FTC v. ABCmouse (2020): $10M settlement for difficult cancellation. UK CMA (2023): multiple gym chains required to simplify cancellation processes. New York AG (2022): Investigation into 'roach motel' subscription practices.

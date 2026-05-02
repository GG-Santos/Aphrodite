# Hidden Subscription

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Users are unknowingly enrolled in a recurring subscription, often through a free trial or one-time purchase.

## Definition

The user makes a one-time purchase, signs up for a free trial, or takes a promotional offer but is unknowingly enrolled in a recurring subscription or payment plan without clear disclosure.

## How It Harms Users

Users are charged repeatedly for something they didn't knowingly commit to. High chargeback rate. Regulatory risk (FTC, EU Consumer Rights Directive). Destroys trust when discovered.

## Examples

- Free trial requiring a credit card where recurring billing is disclosed only in footnote
- One-time 'starter kit' purchase that auto-enrolls in monthly product subscription
- App purchase that starts a subscription after 7 days without clear pre-trial notice
- Promotional bundle that converts to full-price recurring subscription after promotional period

## How to Avoid It

Recurring charges require explicit, informed, active consent. Show the subscription price, billing cycle, and cancellation policy before collecting payment. Send an email reminder before the first charge after any free trial.

## Ethical Alternative

Be completely explicit: 'After your 30-day free trial, you'll be charged $9.99/month. Cancel anytime at [direct link].' Transparency on trial terms increases trial sign-ups from users who are genuinely interested.

## Detection in Code Review

Flag these patterns during audit:

- Trial signup with `autoRenew: true` as default, disclosed only in terms link
- CTA says 'Get started free' but credit card required and trial converts automatically
- Recurring billing disclosure only in footer text or terms, not adjacent to payment button
- Next charge date not shown before payment is confirmed
- No pre-trial-end reminder email configured in billing system
- 'Subscription' word absent from the primary CTA and surrounding copy

## Regulatory Risk

FTC ROSCA (US): negative-option subscriptions require express informed consent. FTC Click to Cancel Rule (2024): must disclose subscription terms clearly before charging. EU Consumer Rights Directive Art. 22: additional payments require explicit consumer action. Apple/Google billing rules: in-app subscriptions must disclose price and renewal terms before purchase.

## Compliant Implementation

```html
<!-- Trial signup: terms immediately visible, before payment -->
<form onSubmit={handleSubmit}>
  <h2 class="font-semibold text-xl mb-1">Start your free trial</h2>
  <p class="text-slate-600 text-sm mb-6">
    No credit card required. Full access for 14 days.
  </p>

  {requiresCard && (
    // If card IS required, disclose exact terms before the payment field
    <div class="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-4">
      <p class="text-sm text-blue-900 font-medium">
        Free for 14 days, then $12/month
      </p>
      <p class="text-sm text-blue-800 mt-1">
        Your card won't be charged until {formatDate(trialEndDate)}.
        Cancel anytime at{' '}
        <a href="/settings/billing" class="underline">Settings → Billing</a>.
      </p>
    </div>
  )}

  <CardInput />

  <button type="submit" class="btn-primary w-full mt-4">
    Start free trial
  </button>

  <p class="text-xs text-center text-slate-400 mt-3">
    By starting a trial you agree to our{' '}
    <a href="/terms" class="underline">Terms</a>. Cancel anytime before{' '}
    {formatDate(trialEndDate)} to avoid charges.
  </p>
</form>
```

## Known Enforcement Cases

FTC v. Age of Learning (ABCmouse, 2020): $10M settlement — hidden subscription. FTC v. Vonage (2022): $100M settlement — hidden subscription cancellation obstacles. FTC v. DoNotPay (2024): hidden subscription terms. UK CMA (2021/2022): multiple online retailers required to restructure trial-to-subscription flows.

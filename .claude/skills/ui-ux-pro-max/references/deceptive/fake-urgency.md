# Fake Urgency

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Countdown timers and deadline messaging are fabricated or reset to create artificial purchasing pressure.

## Definition

The user is pressured into completing an action because they are presented with a fake time limitation — a countdown that resets, a 'sale ends tonight' that runs year-round.

## How It Harms Users

Creates artificial pressure that bypasses deliberate decision-making. When users notice the timer resets, trust is permanently damaged. Increasingly illegal in many jurisdictions (UK, EU).

## Examples

- Countdown timer on a product page that resets on page refresh
- 'Sale ends tonight!' banners that run 365 days per year
- 'Offer expires in 2 hours' for evergreen pricing that never changes
- Flash sale with a timer that shows a different end time each visit

## How to Avoid It

Only use countdown timers when the deadline is genuinely real and non-renewable. If you run the same 'sale' every week, it's not a sale — it's the price. Don't manufacture time pressure for decisions that have no real deadline.

## Ethical Alternative

Real limited-time offers — genuine flash sales, end-of-season discounts, actual limited quantities — create honest urgency that converts well because users can trust it. Save urgency for when it's real.

## Detection in Code Review

Flag these patterns during audit:

- Countdown timer implemented with `setInterval` resetting from a fixed duration on page load
- Timer reads from `localStorage` but resets if cleared — not server-side
- Sale end date in copy hardcoded in HTML with no backend expiry
- 'Offer expires in X hours' shown to all users with same expiry regardless of visit time
- Countdown timer present on a page with evergreen pricing that never changes

## Regulatory Risk

EU Omnibus Directive (2021/771): false urgency claims are explicitly prohibited as unfair commercial practices. UK CPRs 2008 Reg. 5: false time limitations are misleading. FTC Act Section 5: deceptive urgency tactics. Norwegian Consumer Authority (2021): enforcement against fake countdown timers in e-commerce.

## Compliant Implementation

```html
// Countdown timer tied to real server-side expiry
const CountdownTimer = ({ offerId }) => {
  const { expiresAt, isValid } = useOfferExpiry(offerId); // server-verified

  if (!isValid || !expiresAt) return null; // don't show if offer doesn't exist

  const remaining = useCountdown(expiresAt); // real-time diff from server timestamp

  if (remaining.total <= 0) return (
    <p class="text-sm text-slate-500">This offer has expired.</p>
  );

  return (
    <div class="bg-orange-50 border border-orange-200 rounded-lg px-4 py-3">
      <p class="text-sm font-medium text-orange-900">
        Sale ends in {remaining.hours}h {remaining.minutes}m {remaining.seconds}s
      </p>
      <p class="text-xs text-orange-700 mt-0.5">
        Offer expires {formatDate(expiresAt)} — not renewable
      </p>
    </div>
  );
};
```

## Known Enforcement Cases

UK CMA (2019): Booking.com, Hotels.com, Expedia all warned/required to remove fake urgency. EU enforcement (2022): multiple fashion sites fined for permanent 'flash sales'. Norwegian Consumer Authority (2021): Folkia (finance) fined for fake offer deadlines.

# Sneaking

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Items or charges are added to a cart or agreement without explicit user action.

## Definition

The user is drawn into a transaction on false pretenses because pertinent information is hidden or delayed — items appear in the cart without the user adding them, or charges appear that weren't disclosed.

## How It Harms Users

Users agree to things they didn't knowingly choose. Generates chargebacks and complaints. Legally actionable in many jurisdictions. Destroys trust when discovered.

## Examples

- Charity donation pre-added to cart with small text; user must actively remove
- Upsell subscription silently added to cart during checkout flow
- 'Bonus' product added to order without user action
- ToS change buried in app update notification with automatic consent

## How to Avoid It

Never add anything to a cart or agreement without an explicit user action. Upsells and add-ons must be opt-in, not opt-out. ToS changes must be surfaced and acknowledged, not passively accepted.

## Ethical Alternative

Offer upsells as clear, explicit options at checkout with an opt-in checkbox. 'Add accident protection for $2?' with a checkbox is honest commerce; pre-adding it silently is deceptive.

## Detection in Code Review

Flag these patterns during audit:

- Cart `items` array populated server-side with upsells before user reaches checkout
- Charity donation added to order object as `donation: 1.00` without user action
- Subscription auto-added during 'free trial' enrollment flow
- ToS update accepted implicitly via 'continuing to use the service' with no active acknowledgment
- Item quantity changed in cart without user action (e.g., defaulting to 2)
- `POST /cart/add` called programmatically when user views upsell — before they confirm

## Regulatory Risk

EU Consumer Rights Directive Art. 22: any payment beyond main transaction requires explicit active consent. FTC: unauthorized charges are deceptive billing under Section 5. ROSCA (US): negative-option subscriptions silently added without consent are unlawful. UK Consumer Rights Act: charges not explicitly agreed to are unenforceable.

## Compliant Implementation

```html
// Upsell: presented as explicit opt-in, never added silently
const CheckoutUpsell = ({ onAdd }) => (
  <div class="border border-slate-200 rounded-xl p-4 my-4">
    <div class="flex items-start justify-between gap-4">
      <div>
        <h3 class="text-sm font-medium text-slate-900">
          Add 2-year warranty (+$15)
        </h3>
        <p class="text-xs text-slate-500 mt-0.5">
          Covers manufacturing defects. Optional.
        </p>
      </div>
      {/* User must click to add — never pre-added */}
      <button
        onClick={onAdd}
        class="btn-secondary text-sm flex-shrink-0"
      >
        Add to order
      </button>
    </div>
  </div>
);

// ToS changes: require explicit acknowledgment
const TosUpdateModal = ({ version, onAccept }) => (
  <dialog class="...">
    <h2>We've updated our Terms of Service</h2>
    <p class="text-sm text-slate-600">
      Key changes in version {version}:
    </p>
    <ul class="text-sm list-disc pl-4 mt-2 space-y-1">
      {changes.map(c => <li key={c}>{c}</li>)}
    </ul>
    <div class="flex gap-3 mt-6">
      <button onClick={logout} class="btn-secondary">Log out</button>
      <button onClick={onAccept} class="btn-primary">I accept</button>
    </div>
  </dialog>
);
```

## Known Enforcement Cases

FTC v. Jelly Belly Candy Co. (2019): undisclosed charges added at checkout. EU enforcement (2021): multiple travel booking sites required to remove pre-added luggage/insurance. ACCC v. Booking.com (2020): AU$700K penalty for drip pricing (adding costs progressively).

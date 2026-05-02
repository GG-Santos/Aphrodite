# Preselection

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Default options are pre-chosen to benefit the company rather than the user.

## Definition

The user is presented with a default option that has already been selected for them in order to influence their decision-making — usually in favor of the more expensive option, additional charges, or marketing consent.

## How It Harms Users

Exploits status quo bias and inertia. Users accept defaults they wouldn't choose if they thought about it. Marketing consent collected this way has low quality and legal validity.

## Examples

- 'Add travel insurance' pre-checked by default at flight checkout
- 'Subscribe to all marketing emails' pre-checked at account creation
- Most expensive plan pre-selected on pricing page
- Auto-renew enabled by default without prominent disclosure

## How to Avoid It

Default to the option that best serves the user's expressed goals, not revenue. Don't pre-check marketing consent. Default to the most common/appropriate option, not the most profitable. Auto-renew requires explicit opt-in.

## Ethical Alternative

Smart defaults that genuinely serve users — pre-selecting the plan that matches what the user described needing — build trust and reduce support load. Pre-selection for user benefit is good design.

## Detection in Code Review

Flag these patterns during audit:

- `<input type='checkbox' defaultChecked>` for any marketing, upsell, or optional service
- Highest-priced plan highlighted as 'selected' on pricing page without user action
- Annual billing pre-selected over monthly without clear disclosure of the difference
- Auto-renew checkbox checked by default in subscription enrollment
- Add-on services (insurance, extended warranty) pre-added to cart as `checked: true`
- Donation amount pre-selected on charity or crowdfunding checkout

## Regulatory Risk

EU Consumer Rights Directive Art. 22: pre-ticked boxes for additional payments are explicitly prohibited. GDPR: consent via pre-ticked box is invalid — must be active opt-in. UK Consumer Rights Act: similar prohibition on pre-ticked additional payment boxes. FTC: pre-checked boxes for charges constitute deceptive billing without consent.

## Compliant Implementation

```html
<!-- No pre-selected checkboxes for optional charges -->
<div class="space-y-3">
  {/* Required: can be pre-selected if it's genuinely required */}
  <label class="flex items-start gap-3">
    <input type="checkbox" required class="mt-0.5 w-4 h-4"
      checked={agreedToTerms}
      onChange={e => setAgreedToTerms(e.target.checked)} />
    <span class="text-sm text-slate-700">
      I agree to the <a href="/terms" class="underline text-indigo-600">Terms of Service</a>
    </span>
  </label>

  {/* Optional upsell: NOT pre-checked */}
  <label class="flex items-start gap-3 p-3 border border-slate-200 rounded-lg">
    <input type="checkbox" class="mt-0.5 w-4 h-4"
      checked={wantsProtection}  // starts false
      onChange={e => setWantsProtection(e.target.checked)} />
    <div>
      <span class="text-sm font-medium text-slate-800">
        Add purchase protection (+$2.99)
      </span>
      <p class="text-xs text-slate-500 mt-0.5">
        Optional. Covers damage in first 30 days.
      </p>
    </div>
  </label>

  {/* Marketing: NOT pre-checked, clearly optional */}
  <label class="flex items-start gap-3">
    <input type="checkbox" class="mt-0.5 w-4 h-4"
      checked={wantsMarketing}  // starts false
      onChange={e => setWantsMarketing(e.target.checked)} />
    <span class="text-sm text-slate-600">
      Send me product updates and offers (optional)
    </span>
  </label>
</div>
```

## Known Enforcement Cases

EU enforcement: airlines widely required to remove pre-ticked seat/insurance upgrades under EU261. Ryanair (2009): EU regulators required removal of pre-ticked travel insurance. UK CMA (2023): multiple retailers required to remove pre-selected upsells. GDPR enforcement: dozens of companies fined for using pre-ticked GDPR consent boxes.

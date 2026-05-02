# Hidden Costs

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Unexpected fees are revealed only at checkout, after the user has invested time and intent.

## Definition

The user reaches checkout to discover unexpected fees and charges — taxes, service fees, booking fees, delivery charges — that were not visible during browsing or product selection.

## How It Harms Users

Exploits sunk cost fallacy — users complete purchases they wouldn't have started knowing the real price. High cart abandonment when discovered late. Generates negative reviews and chargebacks.

## Examples

- Ticketmaster-style $15+ 'service fee' added only on the final checkout screen
- Shipping cost not shown until the last step of checkout
- Mandatory tip or 'resort fee' added at order confirmation
- Subscription showing monthly price but billing annually without clear disclosure

## How to Avoid It

Show the total cost — including all fees, taxes, and shipping estimates — on product or listing pages. At minimum, show a cost estimate before checkout begins. Never add mandatory fees at the final step.

## Ethical Alternative

Upfront total pricing builds trust and reduces cart abandonment from genuine buyers. If your all-in price is competitive, there's no reason to hide fees.

## Detection in Code Review

Flag these patterns during audit:

- Shipping cost calculated only at final checkout step, not shown on product page
- Service fee / booking fee added in final `orderTotal` calculation not shown in cart
- Tax shown only as '+tax' on product page but not estimated
- Mandatory gratuity added at confirmation, not disclosed during order flow
- Annual subscription shown as monthly price with annual billed note only in fine print

## Regulatory Risk

EU Omnibus Directive (2021/771): total price including all fees must be shown upfront. FTC Rule (2024 Junk Fees): mandatory fees must be disclosed in the first price shown. UK Consumer Rights Act: price must include all mandatory charges. California Honest Pricing Law (2024): all-in pricing required for most consumer transactions.

## Compliant Implementation

```html
// Show total cost including fees from the first price displayed
const ProductPrice = ({ product }) => (
  <div>
    <div class="flex items-baseline gap-2">
      <span class="text-2xl font-bold text-slate-900">
        ${product.basePrice}
      </span>
    </div>
    {product.estimatedTax && (
      <p class="text-xs text-slate-500 mt-0.5">
        +${product.estimatedTax} est. tax · Shipping calculated at checkout
      </p>
    )}
    {product.fees?.length > 0 && (
      <div class="mt-2 text-xs text-slate-500">
        Includes: {product.fees.map(f => `${f.name} $${f.amount}`).join(' · ')}
      </div>
    )}
  </div>
);

// Cart total: always show everything before checkout begins
const CartSummary = ({ items, shipping, tax, fees }) => (
  <div class="space-y-1 text-sm">
    <Row label="Subtotal" value={subtotal} />
    <Row label="Shipping" value={shipping ?? 'Calculated at checkout'} />
    <Row label="Tax" value={tax ?? 'Calculated at checkout'} />
    {fees.map(f => <Row key={f.id} label={f.name} value={f.amount} />)}
    <Row label="Total" value={total} bold />
  </div>
);
```

## Known Enforcement Cases

Ticketmaster/Live Nation: subject of multiple investigations and a DOJ antitrust case partially related to fee disclosure. FTC Junk Fees Rule (2024): direct response to hotel, rental car, and event ticket hidden fee practices. ACCC v. Airbnb (2021): required to show total price including fees on search results.

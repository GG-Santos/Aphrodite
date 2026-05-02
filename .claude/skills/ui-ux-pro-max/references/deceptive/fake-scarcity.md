# Fake Scarcity

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

False indicators of limited supply are used to pressure users into purchasing decisions.

## Definition

The user is pressured into completing an action because they are shown a fake indication of limited supply or popularity — 'Only 3 left!' when there are thousands in stock.

## How It Harms Users

Triggers fear of missing out (FOMO) that overrides rational evaluation. Users make purchases they later regret. Discovered deception destroys trust and generates chargebacks.

## Examples

- Hotel booking sites showing 'Only 1 room left!' for every listing regardless of actual inventory
- E-commerce showing 'Low stock' for digital goods or items with unlimited inventory
- 'Only 2 left at this price!' that resets daily
- Seat maps showing most seats as 'taken' to pressure seat upgrades

## How to Avoid It

Only display scarcity messaging when inventory is genuinely limited. Verify actual stock before showing low-stock indicators. Never apply scarcity messaging to digital goods or unlimited inventory.

## Ethical Alternative

Real scarcity is a legitimate and compelling selling point. Surface it honestly when it genuinely exists — it's more persuasive because users trust it.

## Detection in Code Review

Flag these patterns during audit:

- Scarcity message hardcoded in HTML/template, not driven by real inventory data
- 'Only X left' counter doesn't decrement when items are purchased
- Scarcity applies to digital goods (fonts, software, licenses) — genuinely unlimited
- Low-stock message reappears at the same threshold every page load
- Counter in JS that counts down regardless of actual stock level

## Regulatory Risk

EU Omnibus Directive (2021/771): prohibits fake limited supply claims. UK Consumer Protection from Unfair Trading Regulations 2008: false urgency is a misleading commercial practice. FTC Act Section 5: false scarcity claims are deceptive. ACCC (Australia): took action against multiple travel sites for false availability claims.

## Compliant Implementation

```html
// Only show scarcity when inventory is genuinely low — server-verified
const ProductCard = ({ productId }) => {
  const { stock } = useInventory(productId); // real-time from server

  return (
    <div>
      {/* Only rendered when stock is actually low (server-confirmed) */}
      {stock !== null && stock <= 5 && stock > 0 && (
        <p class="text-sm text-orange-600 font-medium mb-2">
          Only {stock} left in stock
        </p>
      )}
      {stock === 0 && (
        <p class="text-sm text-red-600 font-medium mb-2">Out of stock</p>
      )}
      <button disabled={stock === 0} class="btn-primary w-full">
        {stock === 0 ? 'Out of stock' : 'Add to cart'}
      </button>
    </div>
  );
};
```

## Known Enforcement Cases

ACCC v. Trivago (2020): AU$44.7M penalty for false price representations including availability claims. UK CMA (2019): hotel booking sites including Booking.com and Expedia warned about fake scarcity messages. EU enforcement: multiple travel platforms fined under consumer protection directives for false 'X rooms left' claims.

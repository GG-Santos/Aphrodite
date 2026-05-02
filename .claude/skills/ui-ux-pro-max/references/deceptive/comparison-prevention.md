# Comparison Prevention

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Products and pricing are structured to make meaningful comparison between options impossible.

## Definition

The user struggles to compare products because features and prices are deliberately combined in complex ways, bundled inconsistently, or presented with different terminology across tiers.

## How It Harms Users

Users can't make an informed choice — they default to impulse, inertia, or the vendor's preferred option. Decision-making is compromised by design.

## Examples

- Pricing tables where each tier uses different feature names for the same underlying capability
- Feature bundles that can't be broken apart for comparison
- Removing a free tier when launching premium to prevent comparison
- Presenting competitors' prices in the worst possible light with cherry-picked metrics

## How to Avoid It

Provide a clear, consistent feature comparison table. Use the same feature names across all tiers. Allow side-by-side comparison. If your product is genuinely better, honest comparison will show that.

## Ethical Alternative

Highlight your genuine differentiators clearly. Honest comparison helps users who are right for you decide faster — and reduces churn from users who chose the wrong product.

## Detection in Code Review

Flag these patterns during audit:

- Pricing page uses different feature names per tier for same underlying capability
- No side-by-side comparison table — each plan on a separate page
- Features listed as checkmarks with no detail on what the feature actually does
- Competitor comparison page uses cherry-picked metrics or outdated competitor data
- Plan features change after signup without clear notification

## Regulatory Risk

EU Omnibus Directive (2021/771): requires price transparency and prevents misleading commercial practices. FTC Act Section 5: deceptive pricing presentation. UK Consumer Protection from Unfair Trading Regulations 2008: misleading commercial practices.

## Compliant Implementation

```html
<!-- Consistent feature names across all tiers -->
<table class="w-full border-collapse">
  <thead>
    <tr>
      <th class="text-left py-3 pr-4 text-sm font-medium text-slate-600">Feature</th>
      <th class="text-center py-3 px-4 text-sm font-medium">Starter</th>
      <th class="text-center py-3 px-4 text-sm font-medium text-indigo-700 bg-indigo-50 rounded-t-lg">Pro</th>
      <th class="text-center py-3 px-4 text-sm font-medium">Enterprise</th>
    </tr>
  </thead>
  <tbody>
    {features.map(f => (
      <tr key={f.id} class="border-t border-slate-100">
        <td class="py-3 pr-4 text-sm text-slate-700">
          {f.name}
          {f.tooltip && <InfoTooltip text={f.tooltip} />}
        </td>
        {tiers.map(tier => (
          <td key={tier} class="text-center py-3 px-4 text-sm">
            {f[tier] === true ? <CheckIcon class="w-4 h-4 text-green-600 mx-auto" />
             : f[tier] === false ? <MinusIcon class="w-4 h-4 text-slate-300 mx-auto" />
             : <span class="text-slate-700">{f[tier]}</span>}
          </td>
        ))}
      </tr>
    ))}
  </tbody>
</table>
```

## Known Enforcement Cases

Airlines (general): European regulators have repeatedly cited airline pricing pages for preventing fair comparison via add-on structuring. UK CMA (2021): hotel booking sites ordered to simplify pricing display after comparison prevention findings.

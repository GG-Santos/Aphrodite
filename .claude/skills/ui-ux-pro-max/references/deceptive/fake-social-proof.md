# Fake Social Proof

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Fabricated reviews, inflated user counts, or fake activity notifications misrepresent product popularity.

## Definition

The user is misled into believing a product is more popular or credible than it really is, through fake reviews, purchased testimonials, inflated numbers, or fabricated real-time activity messages.

## How It Harms Users

Distorts user perception and decision-making. When discovered — and it often is — damages brand reputation severely. May constitute fraud in many jurisdictions.

## Examples

- Purchased 5-star reviews from review farms
- Fabricated '37 people viewing this right now' counters
- Stock photo testimonials with no real customers behind them
- Inflated download or user counts to create credibility

## How to Avoid It

Use only verified, real customer reviews. Display real user counts. Label testimonials with real names and photos, or mark them as illustrative examples. 'Viewing now' counters must reflect real data.

## Ethical Alternative

Genuine social proof is more persuasive than fabricated proof because users can sense authenticity. Collect real reviews systematically. Real social proof compounds over time; fake proof is a liability.

## Detection in Code Review

Flag these patterns during audit:

- Review count rounded to exact hundreds/thousands (e.g., '2,000 reviews') — suspicious
- Star rating doesn't link to actual review platform or lacks verification badge
- 'X people viewing now' counter implemented as `Math.floor(Math.random() * 30) + 5`
- Testimonials lack last name, photo, or verifiable attribution
- Review dates missing or all clustered in one narrow period
- `testimonials` array hardcoded in source with no backend origin

## Regulatory Risk

EU Omnibus Directive (2021/771): requires platforms to disclose whether reviews are verified; fake reviews prohibited. FTC Act Section 5 + Endorsement Guides: fake or incentivized reviews without disclosure are deceptive. UK CMA (2021): investigated and took action on fake review ecosystems. EU DSA (2022): marketplaces must have processes to ensure review authenticity.

## Compliant Implementation

```html
// Reviews: verified source, linked to original, with verification badge
const ReviewCard = ({ review }) => (
  <div class="border border-slate-200 rounded-xl p-4">
    <div class="flex items-center gap-3 mb-3">
      <img src={review.avatarUrl} alt="" class="w-9 h-9 rounded-full object-cover" />
      <div>
        <p class="text-sm font-medium text-slate-900">{review.displayName}</p>
        <p class="text-xs text-slate-500">
          Verified purchase · {formatDate(review.date)}
        </p>
      </div>
      {review.verified && (
        <BadgeCheck class="w-4 h-4 text-green-600 ml-auto"
          aria-label="Verified buyer" />
      )}
    </div>
    <StarRating value={review.rating} readonly />
    <p class="text-sm text-slate-700 mt-2">{review.body}</p>
    {review.sourceUrl && (
      <a href={review.sourceUrl} class="text-xs text-slate-400 mt-2 block hover:underline">
        View on {review.platform}
      </a>
    )}
  </div>
);
```

## Known Enforcement Cases

FTC v. Cure Encapsulations (2019): $12.8M judgment for fake Amazon reviews. UK CMA Operation Review (2021): Amazon and Google ordered to implement fake review detection. EU enforcement (2023): multiple e-commerce platforms fined for undisclosed paid reviews.

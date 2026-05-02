# Disguised Ads

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Advertisements are styled to look like editorial content, organic search results, or navigation elements.

## Definition

The user mistakes an advertisement for genuine content — a disguised ad — because the visual treatment matches editorial or organic results without clear labeling.

## How It Harms Users

Users click paid placements believing they're getting neutral information or organic results. Trust collapses when discovered. Regulatory risk in many jurisdictions.

## Examples

- Search results with 'Ad' label in tiny, low-contrast text
- 'Recommended articles' sections that are fully paid placements without disclosure
- Fake download buttons that trigger ads instead of downloads
- Sponsored content styled identically to editorial with no visible label

## How to Avoid It

Label all advertisements clearly and prominently: 'Ad', 'Sponsored', 'Paid placement'. Style ads visually differently from organic content. Never place ads in navigation elements.

## Ethical Alternative

Native advertising can coexist with editorial content when clearly labeled and relevant. Honest labeling protects both user trust and legal compliance (FTC, ASA, etc.).

## Detection in Code Review

Flag these patterns during audit:

- Ad unit lacks visible 'Ad', 'Sponsored', or 'Promoted' label in ≥12px text
- 'Recommended' or 'Related' sections contain paid placements without disclosure
- Download buttons styled identically to organic content CTAs
- Native ad CSS class is `article-card` not `sponsored-card` (hides intent in markup)
- Ad label color contrast vs background <3:1 (visually invisible)

## Regulatory Risk

FTC Endorsement Guides (16 CFR Part 255): material connections must be clearly disclosed. FTC Native Advertising Guide (2015): sponsored content must be labeled clearly and conspicuously. UK ASA CAP Code: ads must be obviously identifiable. EU DSA Art. 26: platforms must label all ads in real-time with who paid and why targeted.

## Compliant Implementation

```html
<!-- Ad clearly labeled with consistent visual treatment -->
<article class="border border-slate-200 rounded-xl overflow-hidden">
  {/* Label is first, prominent, not hidden */}
  <div class="bg-amber-50 border-b border-amber-100 px-4 py-1.5">
    <span class="text-xs font-medium text-amber-700 uppercase tracking-wide">
      Sponsored
    </span>
  </div>
  <div class="p-4">
    <h3 class="font-medium text-slate-900">{ad.headline}</h3>
    <p class="text-sm text-slate-600 mt-1">{ad.description}</p>
    <a href={ad.url} class="text-sm text-indigo-600 mt-3 block hover:underline">
      {ad.cta} →
    </a>
  </div>
</article>
```

## Known Enforcement Cases

FTC v. Lord & Taylor (2016): paid posts on Instagram without disclosure — consent order. Google (EU): DSA compliance audits ongoing for ad labeling adequacy. Multiple app stores: Apple and Google have removed apps with misleading download buttons that were ads.

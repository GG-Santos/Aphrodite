# Doherty Threshold

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Productivity peaks when system response is under 400ms — above that, users disengage.

## Apply

Show skeleton screens or spinners for anything >100ms. Use optimistic UI updates. Prefetch next likely content. Target <400ms for all interactions.

## Anti-Pattern

Blank screens during loading; blocking the UI while fetching; no loading feedback whatsoever.

## Evaluate

Measure interaction→response time. Flag anything >400ms for optimization or feedback UI.

## Notes

Below 100ms feels instant. 100–400ms feels responsive. 400ms–1s users notice delay. >1s users start thinking about other things. >10s users abandon. Even if the action takes 2s, showing immediate feedback (animation, optimistic state) keeps perceived responsiveness under threshold.

## Quantified Criteria

Time to interactive (TTI): ≤3.8s on 4G mobile (Core Web Vitals). Interaction to Next Paint (INP): ≤200ms (good), ≤500ms (needs improvement). Any action with server round-trip >100ms: show immediate visual feedback. Skeleton screens appear within 1 frame (16ms) of navigation trigger.

## Implementation

```html
<!-- Optimistic UI: update instantly, reconcile later -->
<button
  onClick={() => {
    setLiked(true); // immediate local state
    api.like(postId).catch(() => setLiked(false)); // reconcile on error
  }}
  class="flex items-center gap-1.5 text-sm text-slate-600
         hover:text-red-500 transition-colors"
>
  <HeartIcon liked={liked} />
  {liked ? 'Liked' : 'Like'}
</button>

<!-- Skeleton screen -->
<div class="animate-pulse space-y-3">
  <div class="h-4 bg-slate-200 rounded w-3/4"></div>
  <div class="h-4 bg-slate-200 rounded w-1/2"></div>
</div>
```

## Test Method

Chrome DevTools → Performance tab → throttle to 'Fast 3G'. Click every primary action. Record time from click to visible response. Flag anything >100ms with no feedback, anything >400ms total. Lighthouse → measure INP score.

## Standards & Citations

Core Web Vitals (INP ≤200ms good); W3C WCAG 2.2.1 Timing Adjustable

## Related Laws

Flow, Goal-Gradient Effect, Paradox of the Active User

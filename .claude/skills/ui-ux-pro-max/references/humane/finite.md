# Finite

**Source:** https://humanebydesign.com/principles/finite
**Category:** Humane by Design

## Summary

Design experiences with natural endpoints. Resist compulsive consumption patterns.

## Description

Finite design acknowledges that platforms are purposely engineered to eliminate natural stopping points. Humane products fight this by designing clear endings and requiring intentional action to continue — letting users decide when they've had enough.

## Practices

### All caught up indicator
When users reach current content, say so clearly. Don't auto-fill with older content to perpetuate the feed.

### Load more instead of infinite scroll
Require a deliberate tap/click to load more content. The user decides — not the algorithm.

### Explicit autoplay controls
Never auto-play video without user intent. Require a click. Stop after 1 video without a signal to continue.

### Session nudges
After extended sessions, offer 'You've been here X minutes' — offered, not forced.

### Daily digest mode
Allow users to batch content into a finite daily summary rather than a continuous stream.


## Design Checklist

- [ ] Feed or list has a defined end state (not infinite by default)
- [ ] Autoplay is off by default
- [ ] 'Load more' replaces infinite auto-scroll where possible
- [ ] Session time visibility offered in settings
- [ ] No algorithmic refill of 'completed' feeds

## Anti-Patterns (Avoid)

- Infinite scroll with automatic content refresh
- Autoplay with no visible off switch
- Feeds that never reach an end state
- Variable reward loops designed to maximize session time
- Removing all natural stopping points from an experience

## Related Principles

Intentional, Inclusive, Resilient

## Code Review Flags

Flag these patterns during code review:

- ``IntersectionObserver` triggering `fetchNextPage()` with no user confirmation`
- ``autoplay: true` on any video element without a visible, functional off switch`
- `Feed component with no end state or 'caught up' message`
- `Auto-playing the next episode/video after 0 seconds (no countdown to cancel)`
- `Infinite scroll re-fetching older content after new content runs out`
- `No `prefers-reduced-motion` check on auto-advancing content`

## Regulatory Context

UK Online Safety Act (2023): platforms must mitigate harmful design including addictive features for children. EU Digital Services Act (2022): very large platforms must assess systemic risks from addictive design. California Age-Appropriate Design Code (2022): prohibits design features that encourage children to overshare or extend time online. French law LCEN: certain dark patterns in digital interfaces are prohibited.

## Compliant Implementation

```jsx
// Load more — user controls pagination
const Feed = () => {
  const [page, setPage] = useState(1);
  const { data, hasMore } = useFeed(page);

  return (
    <>
      {data.map(item => <FeedItem key={item.id} {...item} />)}

      {hasMore ? (
        <div class="text-center py-8">
          <button onClick={() => setPage(p => p + 1)} class="btn-secondary">
            Load more
          </button>
        </div>
      ) : (
        <div class="text-center py-8 text-slate-400 text-sm">
          You're all caught up ✓
        </div>
      )}
    </>
  );
};

// Video autoplay: opt-in, countdown to cancel
const VideoPlayer = ({ src, nextVideo }) => {
  const [countdown, setCountdown] = useState(null);
  const handleEnd = () => setCountdown(10); // 10s to cancel

  return (
    <>
      <video src={src} onEnded={handleEnd} controls />
      {countdown !== null && (
        <div class="bg-black/80 text-white p-4 rounded-lg">
          <p>Next video in {countdown}s</p>
          <button onClick={() => setCountdown(null)}>Cancel</button>
        </div>
      )}
    </>
  );
};
```

## Metrics

Average session length (if goal is finite engagement: should stabilize, not grow indefinitely). % of users who reach 'all caught up' state (measures finite design is working). Autoplay cancellation rate (if >30%, users don't want autoplay — disable by default).

# Empowering

**Source:** https://humanebydesign.com/principles/empowering
**Category:** Humane by Design

## Summary

Products should enhance human agency, not replace or diminish it. Prioritize user value over engagement metrics.

## Description

Empowering design centers on delivering genuine utility while respecting user autonomy. Technology should strengthen human capability, not dictate the rhythm of daily life. Users deserve to understand and influence the systems that affect them.

## Practices

### User-controlled algorithms
Let users see and adjust what content/recommendations they see. Provide 'why am I seeing this?' explanations for feed items.

### Privacy and anonymity controls
Give users meaningful, granular control over what data is collected and shared. Make opt-out as easy as opt-in.

### Invisible until needed
Technology should fade into the background. Don't interrupt users unless genuinely needed for their goals.

### Usage transparency
Show users how much time they spend, how often they return, what they've consumed. Don't hide usage metrics from users who want them.

### Human in the loop for AI
When AI makes decisions affecting users, provide explanations and allow users to override or appeal.


## Design Checklist

- [ ] Users can see and modify algorithmic recommendations
- [ ] Privacy settings are accessible from main settings, not buried
- [ ] App does not send more notifications than necessary for user value
- [ ] Usage stats are visible if the user wants them
- [ ] AI-driven features explain their reasoning on request

## Anti-Patterns (Avoid)

- Hiding data deletion behind multi-step flows
- Making privacy settings hard to find (buried in submenus)
- Using engagement-maximizing algorithms with no user override
- Sending notifications to drive DAU metrics rather than user value
- Removing user ability to see or edit recommendation signals

## Related Principles

Transparent, Resilient, Finite

## Code Review Flags

Flag these patterns during code review:

- `Hardcoded algorithm with no user-facing controls or explanation`
- `Privacy settings buried at: Settings > Account > Advanced > Privacy`
- `Notifications all defaulting to `enabled: true` in config`
- `AI recommendation engine with no `whyAmISeeingThis` endpoint`
- `Usage analytics collected but never surfaced to the user`
- ``localStorage` storing behavioral data with no expiry or deletion path`

## Regulatory Context

GDPR Art. 22: automated decision-making affecting users must be explainable. CCPA (California): users must be able to opt out of sale of personal info. EU AI Act (2024): high-risk AI systems require human oversight mechanisms. Apple App Store: apps must not degrade user experience if permissions denied.

## Compliant Implementation

```jsx
<!-- Recommendation with visible explanation and control -->
<article class="relative">
  <div class="absolute top-3 right-3">
    <button
      aria-label="Why am I seeing this?"
      class="text-xs text-slate-400 hover:text-slate-600 underline"
      onClick={() => showRecommendationReason(item.id)}
    >
      Why this?
    </button>
  </div>
  <ItemCard item={item} />
</article>

<!-- Usage transparency widget in settings -->
<section class="p-4 border rounded-lg">
  <h3 class="font-medium mb-2">Your usage this week</h3>
  <p class="text-2xl font-bold">{weeklyMinutes} min</p>
  <p class="text-sm text-slate-500">↑ 12% from last week</p>
  <button class="text-sm text-indigo-600 mt-2">Set daily limit</button>
</section>
```

## Metrics

% of users who have accessed privacy settings (>10% = discoverable). Support tickets containing 'why am I seeing' or 'how do I turn off' (goal: trending down). Opt-out completion rate for data collection (if high, controls are working).

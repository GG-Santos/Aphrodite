# Inclusive

**Source:** https://humanebydesign.com/principles/inclusive
**Category:** Humane by Design

## Summary

Design for the full range of human diversity. Solutions built for people with disabilities benefit everyone.

## Description

Inclusive design is a methodology, not an afterthought. Diverse teams produce more inclusive designs. When you design for someone with a disability first, the resulting solution often improves the experience for all users — captions help in noisy environments, large targets help everyone.

## Practices

### Build diverse teams
Homogeneous teams produce narrow solutions. Include people with disabilities in research, testing, and design decisions.

### Design for disabilities first
Captions benefit non-native speakers and noisy environments. Large touch targets benefit elderly users and people with motor difficulties.

### Preserve platform accessibility features
Never disable pinch-to-zoom, system font scaling, high contrast mode, or reduced motion. These are user rights, not features to toggle.

### User control over experience
Allow disabling parallax, animations, infinite scrolling, and autoplay. Let users shape their experience.

### Multiple modalities
Provide audio descriptions for video, captions for audio, text alternatives for images, keyboard alternatives for mouse interactions.


## Design Checklist

- [ ] viewport meta does NOT include user-scalable=no
- [ ] prefers-reduced-motion honored in all animations
- [ ] prefers-color-scheme: high-contrast not broken
- [ ] All images have descriptive alt text
- [ ] All videos have captions
- [ ] Touch targets ≥44×44px
- [ ] Color is not the sole differentiator (use shape/label too)
- [ ] Tested with a screen reader (VoiceOver / TalkBack / NVDA)

## Anti-Patterns (Avoid)

- Disabling browser zoom via viewport meta
- Animations with no reduced-motion alternative
- Images without alt text
- Color-only status indicators (red/green with no label)
- Requiring fine motor precision for small touch targets
- Designing and testing only with the modal user persona

## Related Principles

Finite, Intentional, Resilient

## Code Review Flags

Flag these patterns during code review:

- ``<meta name='viewport' content='width=device-width, user-scalable=no'>``
- ``animation: spin 1s linear infinite` with no `prefers-reduced-motion` media query`
- ``<img src='...' alt=''>` on non-decorative images (empty alt = decorative = wrong)`
- ``color: #aaa` or any gray text on white background (likely fails 4.5:1 contrast)`
- ``onClick` handler on `<div>` without `role='button'` and `tabIndex='0'``
- ``<input type='checkbox'>` with no associated `<label>``
- `Touch targets smaller than 44px: `class='w-8 h-8'` (32px)`
- ``position: fixed` overlay with no focus trap (keyboard users get stranded)`

## Regulatory Context

WCAG 2.1 AA: legal requirement in EU (EN 301 549), UK (Equality Act), US (ADA/Section 508). WCAG 2.5.5 Target Size: AAA (44×44px). WCAG 2.5.8: AA in WCAG 2.2 (24×24px minimum). Apple App Store: accessibility features must not be disabled or degraded. EU Accessibility Act (2025): mandatory for many digital products sold in EU.

## Compliant Implementation

```jsx
/* prefers-reduced-motion: disable all transitions and animations */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

<!-- Accessible checkbox with visible label -->
<label class="flex items-center gap-2 cursor-pointer">
  <input
    type="checkbox"
    id="terms"
    class="w-4 h-4 rounded border-slate-300 text-indigo-600
           focus:ring-2 focus:ring-indigo-500"
  />
  <span class="text-sm text-slate-700">I agree to the terms</span>
</label>

<!-- Focus trap in modal -->
<dialog ref={dialogRef} onKeyDown={trapFocus}>
  {/* all focusable children contained */}
</dialog>
```

## Metrics

axe DevTools automated scan: 0 critical violations. Lighthouse Accessibility score: ≥90. Manual screen reader test: VoiceOver (Mac/iOS) and NVDA (Windows) — complete primary task. Keyboard-only navigation: tab through entire flow without mouse.

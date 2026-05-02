# Law of Prägnanz

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Users interpret ambiguous or complex images as the simplest possible form.

## Apply

Design clean, simple icons with clear silhouettes. Avoid visual noise. Use simple geometric shapes. Reduce detail to the minimum needed for recognition.

## Anti-Pattern

Overly complex icons with 20 fine details; UI elements that can be interpreted multiple ways; illustrations that are ambiguous at small sizes.

## Evaluate

Can each icon or visual element be identified correctly in under 1 second? Remove or simplify anything that fails.

## Notes

Prägnanz is German for 'conciseness' or 'pithiness'. The Gestalt principle states the brain seeks order and simplicity — it will regularize irregular shapes. This means complex icons are mentally simplified, often losing meaning. Simple > detailed for recognition.

## Quantified Criteria

Icons: single concept per icon. Recognizable at 16px. Stroke-based icons: consistent stroke width (e.g., all 1.5px or all 2px — never mixed). Filled vs outline variants: use consistently — don't mix styles within one icon set. SVG viewBox: standardized (24×24 preferred). No more than 3 visual elements per icon.

## Implementation

```html
<!-- Consistent icon system: same set, same size, same stroke -->
import { Home, Settings, Bell, User } from 'lucide-react'; // single source

// All icons rendered at same size with same class
const navIcons = [
  { Icon: Home, label: 'Home' },
  { Icon: Bell, label: 'Notifications' },
  { Icon: Settings, label: 'Settings' },
];

{navIcons.map(({ Icon, label }) => (
  <Icon key={label} class="w-5 h-5 stroke-[1.5]" aria-hidden="true" />
))}
```

## Test Method

Export all icons used in the UI. Verify: single icon library (no mixing Heroicons + FontAwesome). Resize each to 16px — still recognizable? Check stroke-width consistency in SVG source. Show icons to someone unfamiliar — can they identify each in <2 seconds?

## Standards & Citations

Gestalt Prägnanz principle; WCAG 1.4.11 Non-text Contrast (3:1 for icons)

## Related Laws

Law of Similarity, Aesthetic-Usability Effect, Selective Attention

# Paradox of the Active User

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Users never read manuals — they start using software immediately and learn by doing.

## Apply

Design for immediate success without documentation. Use inline hints, contextual tooltips, and empty states that teach by example. First-run experience must be walkthrough-free.

## Anti-Pattern

Requiring users to watch a video or read a guide before using the product; expecting users to understand features before they try them.

## Evaluate

Can a brand-new user complete the primary task on their very first session with zero external instruction?

## Notes

Named by Carroll & Rosson (1987). Users are 'active' in that they dive in immediately — but this backfires when the UI requires knowledge they haven't acquired. The design solution is to make the correct action obvious at every step without requiring prior learning.

## Quantified Criteria

Empty state: explains what goes here AND provides a clear first action. First-run experience: primary action available without reading any instruction. Tooltips/hints: appear on first use only, not permanently. Error messages: explain the fix, not just the problem. No required tutorial before first use.

## Implementation

```html
<!-- Empty state: shows what's possible + clear CTA -->
<div class="text-center py-16 px-4">
  <div class="w-16 h-16 mx-auto mb-4 rounded-full bg-slate-100
              flex items-center justify-center">
    <FolderIcon class="w-8 h-8 text-slate-400" />
  </div>
  <h3 class="text-base font-medium text-slate-900 mb-1">No projects yet</h3>
  <p class="text-sm text-slate-500 mb-6 max-w-xs mx-auto">
    Create your first project to start tracking work.
  </p>
  <button class="btn-primary">Create project</button>
</div>
```

## Test Method

Create a fresh account. Without reading any docs, try to complete the primary user goal. Note every point of confusion or hesitation. Time to first meaningful action (TTFMA) — goal: <2 minutes from sign-up.

## Standards & Citations

Carroll & Rosson (1987); Nielsen Heuristic #6 Recognition rather than recall

## Related Laws

Cognitive Load, Mental Model, Flow

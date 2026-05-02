# Working Memory

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Short-term cognitive workspace holds and manipulates information temporarily — overloading it causes errors.

## Apply

Confirm user selections as they proceed through multi-step flows. Show a cart summary. Display breadcrumbs. Don't make users remember details from earlier steps.

## Anti-Pattern

Multi-step flows where users must remember choices from step 1 when at step 4; no order summary until the very end.

## Evaluate

At each step of any multi-step flow, can the user see what they've already chosen without going back?

## Notes

Working memory (Baddeley & Hitch) is distinct from short-term memory — it actively manipulates information, not just stores it. Typical capacity: 4 chunks, 20–30 second duration. Designing to offload working memory to the interface (persistent summaries, breadcrumbs, auto-fill) directly reduces errors.

## Quantified Criteria

Multi-step form: show a persistent summary sidebar or header of all previous selections. Checkout: order summary always visible (sticky sidebar on desktop, collapsible on mobile). Wizard: previous answers shown in collapsed/readonly sections above current step. No step requires recalling specific text/numbers entered in a previous step. Breadcrumbs present on all pages >2 levels deep.

## Implementation

```html
<!-- Order summary sticky on checkout — offloads working memory to UI -->
<div class="lg:grid lg:grid-cols-[1fr_380px] lg:gap-8">
  <div>{/* form steps */}</div>

  {/* Persistent summary — always visible */}
  <aside class="lg:sticky lg:top-6 h-fit">
    <div class="bg-slate-50 border border-slate-200 rounded-xl p-6">
      <h2 class="font-semibold text-slate-900 mb-4">Order summary</h2>
      {items.map(item => (
        <div key={item.id} class="flex justify-between text-sm py-2">
          <span class="text-slate-700">{item.name} × {item.qty}</span>
          <span class="text-slate-900 font-medium">${item.price}</span>
        </div>
      ))}
      <div class="border-t mt-4 pt-4 flex justify-between font-semibold">
        <span>Total</span>
        <span>${total}</span>
      </div>
    </div>
  </aside>
</div>
```

## Test Method

Go through any multi-step flow. At step 3 or later: without scrolling up, can you recall what you entered in step 1? If not, the UI is relying on working memory it shouldn't. Add a persistent summary.

## Standards & Citations

Baddeley & Hitch (1974); WCAG 3.3.4 Error Prevention; 2.4.8 Location

## Related Laws

Chunking, Miller's Law, Tesler's Law

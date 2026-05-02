# Chunking

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Breaking information into meaningful groups reduces cognitive load and aids retention.

## Apply

Group related fields in forms. Use card layouts. Separate navigation sections with dividers. Use whitespace to cluster related items.

## Anti-Pattern

A 20-field form with no visual grouping; a settings page that lists all options in a flat list.

## Evaluate

Can users identify the logical groups on each screen without reading labels?

## Notes

Chunking applies to time (breaking processes into steps), space (grouping UI elements), and data (organizing tables and lists). The goal is to reduce the number of items the brain must track simultaneously.

## Quantified Criteria

Form sections separated by visible grouping (whitespace ≥24px, or a label header, or a divider). No form section contains >6 fields. Long content pages use clear section breaks every ≤500 words. Related nav items grouped under a parent label.

## Implementation

```html
<!-- Chunked form: fieldset + legend for semantic grouping -->
<form class="space-y-8">
  <fieldset>
    <legend class="text-sm font-semibold text-slate-700 mb-4">Personal Info</legend>
    <div class="grid grid-cols-2 gap-4">
      <input class="..." placeholder="First name" />
      <input class="..." placeholder="Last name" />
    </div>
  </fieldset>
  <hr class="border-slate-200" />
  <fieldset>
    <legend class="text-sm font-semibold text-slate-700 mb-4">Billing Address</legend>
    <!-- fields -->
  </fieldset>
</form>
```

## Test Method

Print/screenshot the page. Circle each logical group. If a group contains items that don't obviously belong together, split it. Ask a new user to describe the groups they see — their answer should match your intent.

## Standards & Citations

WCAG 1.3.1 Info and Relationships; HTML spec: fieldset/legend

## Related Laws

Miller's Law, Law of Proximity, Law of Common Region

# Law of Uniform Connectedness

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Elements visually connected by lines, color, or shared background are perceived as more related than proximity alone.

## Apply

Connect related data points with lines in charts. Use color coding for categories across multiple charts. Show step relationships with visual connectors.

## Anti-Pattern

Unconnected step indicators in a wizard that look like separate blocks; data that belongs together but has no visual link.

## Evaluate

For each set of related elements, is there a visible visual element (line, color, shared background) explicitly connecting them?

## Notes

Uniform connectedness is stronger than proximity — a line between two distant elements makes them feel more related than two adjacent elements without a connection. Use this for flowcharts, multi-step indicators, data series in charts, and related controls.

## Quantified Criteria

Charts: related data series use same color throughout all charts in the dashboard. Wizard steps: connected by a visible line or progress track — not just numbered circles in isolation. Parent-child relationships in trees/navs: indentation + connector line. Tab panels: active tab visually connected to panel content (border continues into content area).

## Implementation

```html
<!-- Tabs: active tab border connects to content panel -->
<div>
  <div class="flex border-b border-slate-200">
    {tabs.map(tab => (
      <button key={tab.id}
        class={`px-4 py-2 text-sm font-medium border-b-2 -mb-px transition-colors
          ${active === tab.id
            ? 'border-indigo-600 text-indigo-600'   // connected to panel below
            : 'border-transparent text-slate-500 hover:text-slate-700'}`}>
        {tab.label}
      </button>
    ))}
  </div>
  <div class="pt-4">
    {/* content panel — visually continuous with active tab */}
  </div>
</div>
```

## Test Method

For each multi-step indicator: is there a visible line/track connecting the steps? For each tab: does the active tab visually 'connect' to the panel? For each data series in charts: same color in legend, tooltip, and bars/lines?

## Standards & Citations

Gestalt connectedness principle; Material Design tabs spec

## Related Laws

Law of Common Region, Law of Similarity, Goal-Gradient Effect

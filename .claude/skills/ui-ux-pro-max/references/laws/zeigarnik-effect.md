# Zeigarnik Effect

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

People remember uncompleted tasks better than completed ones — unfinished things demand mental attention.

## Apply

Use incomplete state and progress indicators to motivate completion (profile strength meters, setup checklists). Save progress so users can resume. Show 'X% complete' for onboarding.

## Anti-Pattern

Losing all form progress on navigation; no incomplete profile/setup indicator; no 'resume where you left off'.

## Evaluate

Does the product surface incomplete state to motivate re-engagement? Does it save user progress?

## Notes

Bluma Zeigarnik (1927) found waiters remembered unpaid orders better than paid ones. Applied to UX: incomplete tasks create a mental 'open loop' that drives return visits. LinkedIn's profile completion meter and Duolingo's streak exploit this. Ethical application: use to help users accomplish their goals, not manufacture fake incompleteness.

## Quantified Criteria

Profile/setup completion: meter visible until 100%, updated in real-time. Multi-step form: save progress at each step (localStorage or server). Draft state: auto-save every 30 seconds for any text input. 'Resume' entry point: shown on homepage/dashboard when incomplete flow exists. Completion percentage: shown as number AND visual bar — not just one.

## Implementation

```html
// Auto-save draft — never lose user work
const [draft, setDraft] = useLocalStorage('post-draft', '');
const debouncedSave = useDebouncedCallback((value) => {
  api.saveDraft(value);
}, 2000); // save 2 seconds after typing stops

// Show resume CTA when draft exists
{draft && (
  <div class="bg-amber-50 border border-amber-200 rounded-lg p-4
              flex items-center justify-between mb-6">
    <div>
      <p class="text-sm font-medium text-amber-900">You have an unfinished post</p>
      <p class="text-xs text-amber-700 mt-0.5">Last saved 3 minutes ago</p>
    </div>
    <button class="btn-secondary text-sm">Resume</button>
  </div>
)}
```

## Test Method

Start a multi-step flow. Close the browser tab. Reopen. Is progress saved? Is there a 'Resume' prompt? Start creating content. Refresh the page. Is the draft preserved? If no to any: implement auto-save.

## Standards & Citations

Bluma Zeigarnik (1927); WCAG 2.2.6 Timeouts (warn before session expires)

## Related Laws

Goal-Gradient Effect, Flow, Peak-End Rule

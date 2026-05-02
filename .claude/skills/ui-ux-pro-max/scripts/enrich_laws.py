"""
Enrichment data for Laws of UX reference files.
Keyed by law name (exact match to LAWS list in generate_references.py).

Each entry adds:
  criteria  — quantified, measurable thresholds
  code      — Tailwind/HTML/CSS snippet (correct implementation)
  test      — specific audit method
  related   — 2–3 related law names
  standards — spec/guideline citations
"""

ENRICHMENT = {
    "Aesthetic-Usability Effect": {
        "criteria": (
            "Spacing uses 4px base grid (multiples of 4). Font scale follows a type ramp "
            "(e.g., 12/14/16/20/24/32px). Color palette ≤6 base colors with defined tint/shade variants. "
            "Brand color contrast ≥3:1 against all adjacent backgrounds."
        ),
        "code": """\
<!-- Consistent spacing, type scale, brand color — all three = aesthetic credibility -->
<section class="px-6 py-12 max-w-4xl mx-auto">
  <h2 class="text-2xl font-semibold text-slate-900 mb-2">Heading</h2>
  <p class="text-base text-slate-600 leading-relaxed mb-6">Body copy.</p>
  <button class="bg-indigo-600 hover:bg-indigo-700 text-white
                 px-5 py-2.5 rounded-lg text-sm font-medium
                 transition-colors duration-150">
    Primary Action
  </button>
</section>""",
        "test": (
            "Screenshot the UI. Squint until details blur. Does the visual hierarchy remain clear? "
            "Run through Google's Material Design contrast checker. "
            "Count spacing values — more than 6 distinct values = likely inconsistency."
        ),
        "related": ["Cognitive Load", "Von Restorff Effect", "Law of Similarity"],
        "standards": "Material Design 3 spacing system; Apple HIG visual design principles",
    },

    "Choice Overload": {
        "criteria": (
            "Primary choice set: ≤5 options visible without interaction. "
            "Secondary (expanded): ≤12 options. "
            "Navigation top-level items: ≤7. "
            "Dropdown length before scroll: ≤8 items. "
            "Pricing tiers: ≤4, one marked 'Recommended'."
        ),
        "code": """\
<!-- 3 plans max, one highlighted — avoids overload -->
<div class="grid grid-cols-3 gap-4">
  <div class="border rounded-xl p-6"><!-- Starter --></div>
  <div class="border-2 border-indigo-600 rounded-xl p-6 relative">
    <span class="absolute -top-3 left-1/2 -translate-x-1/2
                 bg-indigo-600 text-white text-xs px-3 py-1 rounded-full">
      Recommended
    </span>
    <!-- Pro -->
  </div>
  <div class="border rounded-xl p-6"><!-- Enterprise --></div>
</div>""",
        "test": (
            "Count all simultaneously visible interactive choices on each screen. "
            "If any screen exceeds 7, flag for consolidation. "
            "User test: ask 'which option would you pick?' — if response time >5 seconds, overload is present."
        ),
        "related": ["Hick's Law", "Miller's Law", "Occam's Razor"],
        "standards": "Barry Schwartz, The Paradox of Choice (2004); Iyengar & Lepper jam study (2000)",
    },

    "Chunking": {
        "criteria": (
            "Form sections separated by visible grouping (whitespace ≥24px, or a label header, or a divider). "
            "No form section contains >6 fields. "
            "Long content pages use clear section breaks every ≤500 words. "
            "Related nav items grouped under a parent label."
        ),
        "code": """\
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
</form>""",
        "test": (
            "Print/screenshot the page. Circle each logical group. "
            "If a group contains items that don't obviously belong together, split it. "
            "Ask a new user to describe the groups they see — their answer should match your intent."
        ),
        "related": ["Miller's Law", "Law of Proximity", "Law of Common Region"],
        "standards": "WCAG 1.3.1 Info and Relationships; HTML spec: fieldset/legend",
    },

    "Cognitive Bias": {
        "criteria": (
            "Price anchors: only show strikethrough price when it was a real previous price. "
            "Social proof: review counts and ratings drawn from live verified data, not cached/rounded. "
            "Default selections: pre-selected option must be the best choice FOR THE USER, not for revenue. "
            "No countdown timers unless tied to a real server-side expiry."
        ),
        "code": """\
<!-- Ethical anchor: show real original price with clear label -->
<div class="flex items-baseline gap-2">
  <span class="text-2xl font-bold text-slate-900">$79</span>
  <span class="text-sm text-slate-500 line-through">$99</span>
  <span class="text-xs bg-green-100 text-green-700 px-2 py-0.5 rounded">
    Save 20% — ends Dec 31
  </span>
</div>""",
        "test": (
            "For each persuasive element (countdown, scarcity, social proof, anchor price): "
            "verify the data is real and server-verified. "
            "Ask: 'If a journalist saw this, would they write a story about it?' "
            "If yes, redesign."
        ),
        "related": ["Fake Urgency (Deceptive)", "Fake Scarcity (Deceptive)", "Selective Attention"],
        "standards": "FTC Endorsement Guides (16 CFR Part 255); EU Omnibus Directive (2021/771)",
    },

    "Cognitive Load": {
        "criteria": (
            "Primary task completable in ≤5 steps from landing. "
            "No unexplained jargon in UI-facing labels. "
            "Icon-only controls must have a visible label OR a tooltip that appears on hover/focus within 300ms. "
            "Error messages explain what to do, not just what went wrong."
        ),
        "code": """\
<!-- Icon with always-visible label = zero ambiguity -->
<button class="flex flex-col items-center gap-1 p-3 rounded-lg
               hover:bg-slate-100 text-slate-600">
  <svg class="w-5 h-5" aria-hidden="true"><!-- share icon --></svg>
  <span class="text-xs font-medium">Share</span>
</button>

<!-- Good error: explains WHY and WHAT TO DO -->
<p class="text-sm text-red-600 mt-1" role="alert">
  Password must be at least 8 characters and include a number.
</p>""",
        "test": (
            "Give a new user the product with no instructions. Time how long until primary task completion. "
            "Count all labels containing technical terms unfamiliar to your target user. "
            "Hover every icon-only button — does a tooltip appear within 300ms?"
        ),
        "related": ["Miller's Law", "Jakob's Law", "Occam's Razor"],
        "standards": "WCAG 3.3.2 Labels or Instructions; Nielsen's 10 Usability Heuristics #6 (recognition over recall)",
    },

    "Doherty Threshold": {
        "criteria": (
            "Time to interactive (TTI): ≤3.8s on 4G mobile (Core Web Vitals). "
            "Interaction to Next Paint (INP): ≤200ms (good), ≤500ms (needs improvement). "
            "Any action with server round-trip >100ms: show immediate visual feedback. "
            "Skeleton screens appear within 1 frame (16ms) of navigation trigger."
        ),
        "code": """\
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
</div>""",
        "test": (
            "Chrome DevTools → Performance tab → throttle to 'Fast 3G'. "
            "Click every primary action. Record time from click to visible response. "
            "Flag anything >100ms with no feedback, anything >400ms total. "
            "Lighthouse → measure INP score."
        ),
        "related": ["Flow", "Goal-Gradient Effect", "Paradox of the Active User"],
        "standards": "Core Web Vitals (INP ≤200ms good); W3C WCAG 2.2.1 Timing Adjustable",
    },

    "Fitts's Law": {
        "criteria": (
            "Mobile touch targets: min 44×44px (Apple HIG), preferred 48×48px (Material Design). "
            "Desktop click targets: min 24×24px, preferred 32×32px for secondary, 44px+ for primary CTA. "
            "Clickable padding: extend at least 8px beyond visible element bounds. "
            "Primary CTA: largest interactive element visible on screen. "
            "Destructive actions (delete): not adjacent to primary action — minimum 16px gap or separate zone."
        ),
        "code": """\
<!-- Touch target larger than visual: padding expands hit area -->
<button
  class="relative p-3 rounded-lg hover:bg-slate-100
         /* visual icon is 20px, total target is 44px via padding */"
  aria-label="Close"
>
  <svg class="w-5 h-5 text-slate-500" aria-hidden="true"><!-- X --></svg>
</button>

<!-- Dangerous action isolated from primary -->
<div class="flex items-center justify-between">
  <button class="btn-primary">Save Changes</button>
  <button class="text-sm text-red-500 hover:text-red-700 ml-auto">
    Delete Account
  </button>
</div>""",
        "test": (
            "Mobile: open DevTools device emulation (375px). "
            "Use 'Show tap highlights'. Tap every interactive element. "
            "Highlight must be ≥44×44px. "
            "Automated: axe DevTools flags touch targets under 44px. "
            "WCAG 2.5.5 (AAA) / 2.5.8 (AA, WCAG 2.2): minimum 24×24px target size."
        ),
        "related": ["Cognitive Load", "Law of Proximity", "Hick's Law"],
        "standards": "WCAG 2.5.5 Target Size (AAA); WCAG 2.5.8 Target Size Minimum (AA, 2.2); Apple HIG 44pt; Material Design 48dp",
    },

    "Flow": {
        "criteria": (
            "Zero modal interruptions during primary task completion paths (checkout, onboarding, core action). "
            "No navigation away from task without confirmation if progress would be lost. "
            "Form auto-saves or warns before navigation if >30 seconds of input exists. "
            "Progress always visible during multi-step flows."
        ),
        "code": """\
<!-- Warn before navigation destroys progress -->
useEffect(() => {
  const handler = (e) => {
    if (hasUnsavedChanges) {
      e.preventDefault();
      e.returnValue = ''; // triggers browser dialog
    }
  };
  window.addEventListener('beforeunload', handler);
  return () => window.removeEventListener('beforeunload', handler);
}, [hasUnsavedChanges]);

<!-- No popups during checkout: defer newsletter until post-purchase -->
{orderComplete && !hasSeenNewsletter && (
  <NewsletterPrompt /> // shown AFTER success, never during flow
)}""",
        "test": (
            "Map the primary user journey. Mark every step. "
            "Note any point where a modal, banner, popup, or redirect can interrupt. "
            "Goal: zero interruptions. "
            "Test: start checkout/onboarding, count any interruptions before completion."
        ),
        "related": ["Goal-Gradient Effect", "Doherty Threshold", "Zeigarnik Effect"],
        "standards": "Nielsen Heuristic #4: Consistency and Standards; #8: Aesthetic and Minimalist Design",
    },

    "Goal-Gradient Effect": {
        "criteria": (
            "Multi-step flows: step indicator always visible showing current/total (e.g., 'Step 2 of 4'). "
            "Onboarding: % complete shown if >3 steps. "
            "Profile completion: meter shown until 100%. "
            "Progress bar fills left-to-right. "
            "First step should feel achievable: <60 seconds to complete step 1."
        ),
        "code": """\
<!-- Step indicator: always visible, never hidden on mobile -->
<nav aria-label="Progress" class="mb-8">
  <ol class="flex items-center gap-2">
    {steps.map((step, i) => (
      <li key={step.id} class="flex items-center gap-2">
        <span class={`w-7 h-7 rounded-full flex items-center justify-center text-sm font-medium
          ${i < current ? 'bg-indigo-600 text-white'
          : i === current ? 'border-2 border-indigo-600 text-indigo-600'
          : 'border-2 border-slate-300 text-slate-400'}`}>
          {i < current ? '✓' : i + 1}
        </span>
        {i < steps.length - 1 && (
          <div class={`h-0.5 w-8 ${i < current ? 'bg-indigo-600' : 'bg-slate-200'}`} />
        )}
      </li>
    ))}
  </ol>
</nav>""",
        "test": (
            "Screenshot each step of every multi-step flow. "
            "Verify progress indicator is visible in every screenshot. "
            "Verify current step is clearly differentiated. "
            "Time step 1 completion — if >90 seconds, redesign to reduce entry barrier."
        ),
        "related": ["Zeigarnik Effect", "Flow", "Peak-End Rule"],
        "standards": "Hull (1932) original maze study; WCAG 2.4.8 Location (AAA)",
    },

    "Hick's Law": {
        "criteria": (
            "Top-level navigation: ≤7 items (ideally 5). "
            "Dropdown/submenu: ≤12 items before grouping. "
            "Dashboard action toolbar: ≤5 primary actions visible. "
            "Settings page: group into ≤7 named sections. "
            "Wizard step count: ≤7 steps; break longer flows into phases."
        ),
        "code": """\
<!-- 5-item nav — clean, fast decision -->
<nav class="flex items-center gap-1">
  {['Home', 'Projects', 'Analytics', 'Team', 'Settings'].map(item => (
    <a key={item}
       href={`/${item.toLowerCase()}`}
       class="px-3 py-2 text-sm font-medium rounded-lg
              text-slate-600 hover:text-slate-900 hover:bg-slate-100
              aria-[current=page]:bg-indigo-50 aria-[current=page]:text-indigo-700">
      {item}
    </a>
  ))}
</nav>""",
        "test": (
            "List every navigation item in the primary nav. Count them. If >7, merge or demote. "
            "List every action button visible on the most-used screen. If >5 primary actions, hide secondary ones. "
            "User test: 'How would you get to [feature]?' — if they hesitate >3 seconds, nav is too complex."
        ),
        "related": ["Choice Overload", "Miller's Law", "Occam's Razor"],
        "standards": "Hick & Hyman (1952); Nielsen Heuristic #8: Aesthetic and Minimalist Design",
    },

    "Jakob's Law": {
        "criteria": (
            "Logo: top-left, links to homepage. "
            "Search: top-right or top-center, magnifying glass icon. "
            "Primary nav: horizontal top (desktop), hamburger/bottom bar (mobile). "
            "Links: visually distinct from body text (underline or color difference). "
            "Modal close: X button, top-right corner. "
            "Form submit: bottom-right of form. "
            "Destructive confirmation: red button. "
            "Breadcrumbs: left-aligned, above page title."
        ),
        "code": """\
<!-- Conventional modal structure — users know this pattern instantly -->
<dialog class="rounded-xl shadow-xl p-6 max-w-md w-full">
  <div class="flex items-start justify-between mb-4">
    <h2 class="text-lg font-semibold text-slate-900">Dialog Title</h2>
    <button aria-label="Close" class="p-1 rounded hover:bg-slate-100 text-slate-400">
      <XIcon class="w-5 h-5" />
    </button>
  </div>
  <p class="text-sm text-slate-600 mb-6">Content here.</p>
  <div class="flex justify-end gap-3">
    <button class="btn-secondary">Cancel</button>
    <button class="btn-primary">Confirm</button>
  </div>
</dialog>""",
        "test": (
            "Checklist audit: logo position, search location, nav position, close button location, "
            "link visual treatment, form submit position. "
            "Any deviation needs a strong justification — if you can't state it clearly, revert to convention."
        ),
        "related": ["Mental Model", "Cognitive Load", "Law of Similarity"],
        "standards": "Nielsen Norman Group; platform conventions: Apple HIG, Material Design, W3C ARIA patterns",
    },

    "Law of Common Region": {
        "criteria": (
            "Each card/panel contains only thematically related items. "
            "Background fill or border used for every logical group — not just whitespace alone. "
            "Nested regions: max 2 levels of visual containment before cognitive overload. "
            "Z-index: elements inside a region never visually overlap elements outside it."
        ),
        "code": """\
<!-- Card groups related actions and info — nothing extraneous inside -->
<article class="bg-white border border-slate-200 rounded-xl overflow-hidden">
  <div class="p-4 border-b border-slate-100">
    <h3 class="font-medium text-slate-900">Card Title</h3>
    <p class="text-sm text-slate-500 mt-0.5">Supporting detail</p>
  </div>
  <div class="p-4 flex items-center justify-between">
    <span class="text-sm text-slate-600">Status: Active</span>
    <button class="text-sm text-indigo-600 hover:text-indigo-700 font-medium">Edit</button>
  </div>
</article>""",
        "test": (
            "Print the page. Draw a box around every visually bounded region. "
            "For each box: list the items inside. "
            "Any item that doesn't belong to the same logical group = remove or regroup."
        ),
        "related": ["Law of Proximity", "Chunking", "Law of Uniform Connectedness"],
        "standards": "Gestalt principles (Wertheimer 1923); WCAG 1.3.1 Info and Relationships",
    },

    "Law of Proximity": {
        "criteria": (
            "Label-to-input gap: ≤8px (label above input) or ≤12px (label beside input). "
            "Action button gap from its target content: ≤16px. "
            "Section gap between unrelated groups: ≥32px (2× the within-group gap). "
            "Error message: immediately below (≤4px) its associated field."
        ),
        "code": """\
<!-- Label immediately above input — 4px gap only -->
<div class="space-y-1">
  <label for="email" class="block text-sm font-medium text-slate-700">
    Email address
  </label>
  <input id="email" type="email"
    class="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm
           focus:outline-none focus:ring-2 focus:ring-indigo-500" />
  <!-- error goes here, not 20px below -->
  {error && <p class="text-xs text-red-600 mt-1">{error}</p>}
</div>""",
        "test": (
            "Inspect spacing between every label and its input using DevTools (box model). "
            "Label→input gap should be 4–8px. "
            "Gap between form groups should be at least 2× that. "
            "Error messages: must be the nearest text below the field — check DOM order matches visual order."
        ),
        "related": ["Law of Common Region", "Chunking", "Law of Similarity"],
        "standards": "WCAG 1.3.1; WCAG 2.5.3 Label in Name; Nielsen: match between system and real world",
    },

    "Law of Prägnanz": {
        "criteria": (
            "Icons: single concept per icon. Recognizable at 16px. "
            "Stroke-based icons: consistent stroke width (e.g., all 1.5px or all 2px — never mixed). "
            "Filled vs outline variants: use consistently — don't mix styles within one icon set. "
            "SVG viewBox: standardized (24×24 preferred). "
            "No more than 3 visual elements per icon."
        ),
        "code": """\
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
))}""",
        "test": (
            "Export all icons used in the UI. "
            "Verify: single icon library (no mixing Heroicons + FontAwesome). "
            "Resize each to 16px — still recognizable? "
            "Check stroke-width consistency in SVG source. "
            "Show icons to someone unfamiliar — can they identify each in <2 seconds?"
        ),
        "related": ["Law of Similarity", "Aesthetic-Usability Effect", "Selective Attention"],
        "standards": "Gestalt Prägnanz principle; WCAG 1.4.11 Non-text Contrast (3:1 for icons)",
    },

    "Law of Similarity": {
        "criteria": (
            "All primary buttons: identical background color, border-radius, font weight. "
            "All secondary buttons: identical outline style. "
            "All links: same underline and color treatment — never match body text color exactly. "
            "Interactive cards: identical hover state. "
            "Non-interactive elements: no cursor-pointer, no hover state that implies clickability."
        ),
        "code": """\
/* Design token approach: one source of truth for each interactive style */
.btn-primary {
  @apply bg-indigo-600 hover:bg-indigo-700 text-white
         px-4 py-2 rounded-lg text-sm font-medium
         transition-colors duration-150 cursor-pointer;
}
.btn-secondary {
  @apply border border-slate-300 hover:border-slate-400 text-slate-700
         px-4 py-2 rounded-lg text-sm font-medium
         transition-colors duration-150 cursor-pointer;
}
/* Never apply btn-primary styling to non-clickable elements */""",
        "test": (
            "Audit: find every element styled like a button. "
            "Verify it is actually clickable (has onClick or href). "
            "Find every clickable element — does it look like one of the established interactive styles? "
            "If a decorative box is styled like a card with hover states, add cursor-default and remove hover."
        ),
        "related": ["Jakob's Law", "Law of Proximity", "Von Restorff Effect"],
        "standards": "WCAG 1.4.1 Use of Color; Nielsen Heuristic #4 Consistency and Standards",
    },

    "Law of Uniform Connectedness": {
        "criteria": (
            "Charts: related data series use same color throughout all charts in the dashboard. "
            "Wizard steps: connected by a visible line or progress track — not just numbered circles in isolation. "
            "Parent-child relationships in trees/navs: indentation + connector line. "
            "Tab panels: active tab visually connected to panel content (border continues into content area)."
        ),
        "code": """\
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
</div>""",
        "test": (
            "For each multi-step indicator: is there a visible line/track connecting the steps? "
            "For each tab: does the active tab visually 'connect' to the panel? "
            "For each data series in charts: same color in legend, tooltip, and bars/lines?"
        ),
        "related": ["Law of Common Region", "Law of Similarity", "Goal-Gradient Effect"],
        "standards": "Gestalt connectedness principle; Material Design tabs spec",
    },

    "Mental Model": {
        "criteria": (
            "All user-facing labels must match terms used in user research (not internal product names). "
            "Checkout flow: follows browse → cart → shipping → payment → confirm sequence. "
            "File management: folder metaphor with drag-and-drop where expected. "
            "Undo: Ctrl/Cmd+Z works in any text input. "
            "Settings: hierarchical, not flat — grouped by topic."
        ),
        "code": """\
<!-- Shopping cart icon + count: universally understood -->
<button aria-label={`Cart, ${count} items`}
  class="relative p-2 rounded-lg hover:bg-slate-100">
  <ShoppingCartIcon class="w-6 h-6 text-slate-700" />
  {count > 0 && (
    <span class="absolute -top-1 -right-1 w-5 h-5 rounded-full
                 bg-red-500 text-white text-xs flex items-center justify-center font-medium">
      {count}
    </span>
  )}
</button>""",
        "test": (
            "List every label in the UI. For each: would your target user use this exact word? "
            "Run a card sort: give users feature names on cards, ask them to group them. "
            "Compare groupings to your nav structure — mismatches = mental model mismatch. "
            "Tree test your navigation: ask users to find 5 key features."
        ),
        "related": ["Jakob's Law", "Cognitive Load", "Paradox of the Active User"],
        "standards": "WCAG 3.2 Predictable; Nielsen Heuristic #2 Match between system and real world",
    },

    "Miller's Law": {
        "criteria": (
            "Working memory capacity: 4 ± 1 items (updated from Miller's original 7 ± 2 — Cowan 2001). "
            "Navigation: ≤7 top-level items. "
            "Unordered list without grouping: ≤9 items before paginate/filter. "
            "Form fields without section break: ≤5 fields. "
            "Dropdown items: ≤8 before scroll or grouping. "
            "Multi-step flow without phase break: ≤5 steps."
        ),
        "code": """\
<!-- Long select: group options with optgroup -->
<select class="w-full rounded-lg border border-slate-300 px-3 py-2 text-sm">
  <optgroup label="United States">
    <option>New York</option>
    <option>California</option>
  </optgroup>
  <optgroup label="Europe">
    <option>United Kingdom</option>
    <option>Germany</option>
  </optgroup>
</select>

<!-- List too long: add pagination at 10 items -->
{items.slice(0, 10).map(item => <Item key={item.id} {...item} />)}
{items.length > 10 && <button>Show {items.length - 10} more</button>}""",
        "test": (
            "Count items in every flat list, nav, dropdown. Flag any >9. "
            "Count fields in every form section. Flag any >6. "
            "For lists >9: do they support search or filtering? If not, add it."
        ),
        "related": ["Chunking", "Choice Overload", "Hick's Law"],
        "standards": "Miller (1956); Cowan (2001) revised capacity to 4±1; WCAG 2.4.9 Link Purpose",
    },

    "Occam's Razor": {
        "criteria": (
            "Each UI element must serve ≥1 of: user goal, system feedback, navigation, data display. "
            "Decorative-only elements: ≤20% of screen real estate. "
            "Settings page: every setting must be changed by >5% of users annually or be removed/hidden. "
            "No onboarding step that doesn't directly enable the user's first meaningful action."
        ),
        "code": """\
<!-- Remove what users don't use: audit before adding -->
// Before adding any new UI element, ask:
// 1. Which user goal does this serve?
// 2. What's the analytics evidence users need this?
// 3. What existing element could absorb this function?
// If no clear answer to #1, don't ship it.

// Anti-pattern: social share buttons on a B2B SaaS dashboard
// (analytics will show <0.1% usage — remove)""",
        "test": (
            "Analytics audit: for every interactive element, get click rate over 30 days. "
            "Elements with <1% click rate are candidates for removal. "
            "Ask the team: 'What would break if we removed this?' — if the answer is 'nothing important', remove it."
        ),
        "related": ["Pareto Principle", "Cognitive Load", "Hick's Law"],
        "standards": "William of Ockham (14th c.); Nielsen Heuristic #8 Aesthetic and Minimalist Design",
    },

    "Paradox of the Active User": {
        "criteria": (
            "Empty state: explains what goes here AND provides a clear first action. "
            "First-run experience: primary action available without reading any instruction. "
            "Tooltips/hints: appear on first use only, not permanently. "
            "Error messages: explain the fix, not just the problem. "
            "No required tutorial before first use."
        ),
        "code": """\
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
</div>""",
        "test": (
            "Create a fresh account. Without reading any docs, try to complete the primary user goal. "
            "Note every point of confusion or hesitation. "
            "Time to first meaningful action (TTFMA) — goal: <2 minutes from sign-up."
        ),
        "related": ["Cognitive Load", "Mental Model", "Flow"],
        "standards": "Carroll & Rosson (1987); Nielsen Heuristic #6 Recognition rather than recall",
    },

    "Pareto Principle": {
        "criteria": (
            "Top 3 user actions must be reachable in ≤2 clicks from any screen. "
            "Primary CTA: above the fold on all breakpoints. "
            "Most-used feature: in primary navigation, not submenu. "
            "Settings: frequently changed settings surfaced at top of settings page."
        ),
        "code": """\
<!-- Analytics-driven nav: most used first -->
// From analytics: 78% of sessions touch Dashboard, Projects, or Reports
// → these get top-level nav slots

const primaryNav = [
  { label: 'Dashboard', href: '/', icon: HomeIcon },    // 52% of clicks
  { label: 'Projects', href: '/projects', icon: FolderIcon }, // 31%
  { label: 'Reports', href: '/reports', icon: ChartIcon },    // 17%
];
// Everything else goes into a "More" dropdown""",
        "test": (
            "Pull analytics: top 5 most-clicked elements per page. "
            "Are they all reachable within 2 clicks? "
            "Are they all above the fold? "
            "If the most-used action is buried in a submenu, promote it."
        ),
        "related": ["Hick's Law", "Occam's Razor", "Selective Attention"],
        "standards": "Pareto (1896); Nielsen: identify frequently used features for prominent placement",
    },

    "Parkinson's Law": {
        "criteria": (
            "Maximum content density: 60% of screen area used for content, 40% breathing room. "
            "Infinite scroll: only justified for genuinely endless feeds (social, news). "
            "Task time limits: use for timed processes only — never as pressure tactic. "
            "Content pages: define a natural end point (article end, section summary)."
        ),
        "code": """\
<!-- 'Load more' instead of infinite scroll — user controls the pace -->
<div class="space-y-4">
  {visibleItems.map(item => <Item key={item.id} {...item} />)}
</div>
{hasMore && (
  <div class="text-center pt-6">
    <button
      onClick={loadMore}
      class="btn-secondary"
    >
      Load {pageSize} more results
    </button>
  </div>
)}
{!hasMore && items.length > 0 && (
  <p class="text-center text-sm text-slate-400 pt-6">
    You've seen all {items.length} results.
  </p>
)}""",
        "test": (
            "Count distinct spacing values used in the UI. >8 = audit for consolidation. "
            "Scroll to the bottom of every major list — is there a defined end or does it refill infinitely? "
            "Measure: does content fill available space because it has to, or because there was space?"
        ),
        "related": ["Finite (Humane)", "Zeigarnik Effect", "Occam's Razor"],
        "standards": "Parkinson (1955); Humane by Design: Finite principle",
    },

    "Peak-End Rule": {
        "criteria": (
            "Success state: distinct visual design (not default page), appears within 200ms of completion. "
            "Completion copy: specific ('Your order #1234 is confirmed') not generic ('Done!'). "
            "Next step always present on success screen. "
            "Error recovery: explains exactly what to fix and pre-fills what was valid. "
            "No flow ends on an error state — always provide a recovery path."
        ),
        "code": """\
<!-- Success state: distinct, specific, with next step -->
<div class="text-center py-16">
  <div class="w-16 h-16 mx-auto mb-4 rounded-full bg-green-100
              flex items-center justify-center animate-[pop_0.3s_ease-out]">
    <CheckIcon class="w-8 h-8 text-green-600" />
  </div>
  <h1 class="text-2xl font-semibold text-slate-900 mb-2">
    Order confirmed!
  </h1>
  <p class="text-slate-500 mb-1">Order #1234 · Ships in 2–3 days</p>
  <p class="text-slate-500 mb-8">Confirmation sent to you@example.com</p>
  <div class="flex justify-center gap-3">
    <a href="/orders/1234" class="btn-secondary">View order</a>
    <a href="/" class="btn-primary">Continue shopping</a>
  </div>
</div>""",
        "test": (
            "Complete every major flow (sign up, purchase, form submit). "
            "Screenshot the final screen. Evaluate: Is it visually distinct? Specific? "
            "Does it tell you exactly what happened? Does it give a clear next step? "
            "Rate each success screen 1–5. Anything <4 needs redesign."
        ),
        "related": ["Goal-Gradient Effect", "Flow", "Zeigarnik Effect"],
        "standards": "Kahneman & Tversky (1999); Nielsen: error recovery should be painless",
    },

    "Postel's Law": {
        "criteria": (
            "Phone: accept with or without country code, spaces, dashes, parentheses. "
            "Email: accept any case. "
            "Date: accept MM/DD/YYYY, YYYY-MM-DD, 'Jan 5 2025', natural language where possible. "
            "Names: accept accented characters, hyphens, apostrophes, spaces. "
            "URL: prepend https:// if user omits protocol. "
            "Search: strip leading/trailing whitespace before querying."
        ),
        "code": """\
// Normalize phone before validation — accept any human-readable format
function normalizePhone(raw) {
  return raw.replace(/[^\\d+]/g, ''); // strip everything except digits and +
}

// Normalize email
const email = raw.trim().toLowerCase();

// Accept date in multiple formats
import { parse } from 'date-fns';
const formats = ['MM/dd/yyyy', 'yyyy-MM-dd', 'MMM d yyyy', 'd MMM yyyy'];
const parsed = formats.reduce((acc, fmt) => {
  if (acc) return acc;
  const d = parse(raw, fmt, new Date());
  return isValid(d) ? d : null;
}, null);""",
        "test": (
            "For every form field: test with 5 valid-but-oddly-formatted inputs. "
            "Phone: '(555) 123-4567', '+1 555 123 4567', '5551234567'. "
            "All should be accepted. "
            "Email: 'User@Example.COM' — should normalize, not reject. "
            "Name: 'O'Brien', 'José', 'Mary-Jane' — all valid, must not trigger errors."
        ),
        "related": ["Cognitive Load", "Tesler's Law", "Mental Model"],
        "standards": "RFC 5321 (email); E.164 (phone); WCAG 3.3.4 Error Prevention",
    },

    "Selective Attention": {
        "criteria": (
            "Primary CTA: highest contrast element on screen (contrast ratio ≥4.5:1 against background). "
            "Critical alerts (destructive, error): use red + icon + bold — never just color alone. "
            "Important disclaimer: minimum 14px, contrast ≥4.5:1, above the relevant action. "
            "Background decoration: contrast <1.5:1 against surrounding area (invisible when not focused on). "
            "F-pattern awareness: critical info in top-left quadrant or first 2 lines."
        ),
        "code": """\
<!-- Alert: color + icon + text — never color alone -->
<div role="alert"
  class="flex gap-3 p-4 rounded-lg bg-red-50 border border-red-200">
  <AlertCircle class="w-5 h-5 text-red-500 flex-shrink-0 mt-0.5"
    aria-hidden="true" />
  <div>
    <p class="text-sm font-medium text-red-800">
      Payment declined
    </p>
    <p class="text-sm text-red-700 mt-0.5">
      Check your card details and try again.
    </p>
  </div>
</div>""",
        "test": (
            "Take a screenshot. Apply a Gaussian blur (radius 10px in any image editor). "
            "The primary CTA must still be identifiable as the focal point. "
            "Chrome DevTools: inspect any alert or important disclaimer — check contrast ratio in Accessibility panel. "
            "Must be ≥4.5:1."
        ),
        "related": ["Von Restorff Effect", "Aesthetic-Usability Effect", "Cognitive Bias"],
        "standards": "WCAG 1.4.3 Contrast Minimum (4.5:1 text); WCAG 1.4.11 Non-text Contrast (3:1); WCAG 1.4.1 Use of Color",
    },

    "Serial Position Effect": {
        "criteria": (
            "Navigation: most important item = position 1 or last position. "
            "Pricing table: recommended/hero plan = first or last column, not middle. "
            "Long article/page: primary CTA repeated at top and bottom. "
            "List items: don't bury the most important item at position 4–6 of a 7-item list."
        ),
        "code": """\
<!-- Repeat CTA at both ends of long-form page -->
<article>
  {/* Top CTA — primacy */}
  <div class="mb-8">
    <button class="btn-primary">Get started free</button>
  </div>

  {/* ... long content ... */}

  {/* Bottom CTA — recency */}
  <div class="mt-12 text-center border-t pt-12">
    <h2 class="text-2xl font-bold mb-4">Ready to start?</h2>
    <button class="btn-primary btn-lg">Get started free</button>
  </div>
</article>""",
        "test": (
            "List every navigation item in order. Is the most important at position 1 or last? "
            "List every pricing column. Is the best/recommended plan first or last? "
            "On any page >1 screen tall: is the primary CTA present at both top and bottom?"
        ),
        "related": ["Von Restorff Effect", "Selective Attention", "Goal-Gradient Effect"],
        "standards": "Ebbinghaus (1885) serial position curve; primacy/recency effects in memory research",
    },

    "Tesler's Law": {
        "criteria": (
            "Forms: pre-fill any field that can be inferred (country from IP, timezone from browser, "
            "name from account). "
            "Repeat purchases: remember shipping address, payment method. "
            "Settings: 80/20 defaults — the right choice for 80% of users requires no interaction. "
            "No field should ask for data the system already has."
        ),
        "code": """\
// Pre-fill from known context — never ask what you can infer
const CheckoutForm = ({ user, lastOrder }) => {
  const [address, setAddress] = useState(
    lastOrder?.address ?? user?.defaultAddress ?? ''
  );
  const [country, setCountry] = useState(
    user?.country ?? Intl.DateTimeFormat().resolvedOptions().timeZone
      .split('/')[0] ?? 'US'
  );
  // User only touches fields that genuinely need their input
};

// Timezone: detect, don't ask
const tz = Intl.DateTimeFormat().resolvedOptions().timeZone;""",
        "test": (
            "Create a test account. Complete checkout. "
            "Return for a second purchase — how many fields are pre-filled? "
            "Every blank field on second purchase = a Tesler's Law failure. "
            "For every form field: can the system determine this value without asking? If yes, pre-fill it."
        ),
        "related": ["Postel's Law", "Paradox of the Active User", "Cognitive Load"],
        "standards": "Larry Tesler, Xerox PARC; WCAG 1.3.5 Identify Input Purpose (autocomplete attributes)",
    },

    "Von Restorff Effect": {
        "criteria": (
            "Primary CTA: unique color not used anywhere else on the page for non-CTA elements. "
            "Recommended plan: visually distinct (border, background, badge) from other plans. "
            "Critical/destructive alerts: red, with icon — never same treatment as info alerts. "
            "Only ONE primary CTA per screen — if multiple, one must be visually dominant. "
            "Isolation: primary button must not be adjacent to same-styled elements."
        ),
        "code": """\
<!-- Only one element gets brand color treatment per screen -->
<div class="flex gap-3 justify-end">
  {/* Secondary: no fill */}
  <button class="px-4 py-2 text-sm font-medium text-slate-700
                 border border-slate-300 rounded-lg hover:bg-slate-50">
    Cancel
  </button>
  {/* Primary: isolated by color contrast — visually dominant */}
  <button class="px-4 py-2 text-sm font-medium text-white
                 bg-indigo-600 rounded-lg hover:bg-indigo-700">
    Save changes
  </button>
</div>""",
        "test": (
            "Screenshot each screen. Count elements using the brand/CTA color. "
            "If more than 1 non-decorative element uses it: audit which is truly primary. "
            "The CTA should be the first element your eye lands on. "
            "Five-second test: show the page for 5 seconds, hide it, ask 'what's the main action?' "
            "If they can't answer, the primary action isn't isolated enough."
        ),
        "related": ["Serial Position Effect", "Selective Attention", "Law of Similarity"],
        "standards": "Hedwig von Restorff (1933); WCAG 1.4.1 Use of Color (not sole differentiator)",
    },

    "Working Memory": {
        "criteria": (
            "Multi-step form: show a persistent summary sidebar or header of all previous selections. "
            "Checkout: order summary always visible (sticky sidebar on desktop, collapsible on mobile). "
            "Wizard: previous answers shown in collapsed/readonly sections above current step. "
            "No step requires recalling specific text/numbers entered in a previous step. "
            "Breadcrumbs present on all pages >2 levels deep."
        ),
        "code": """\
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
</div>""",
        "test": (
            "Go through any multi-step flow. At step 3 or later: without scrolling up, "
            "can you recall what you entered in step 1? "
            "If not, the UI is relying on working memory it shouldn't. "
            "Add a persistent summary."
        ),
        "related": ["Chunking", "Miller's Law", "Tesler's Law"],
        "standards": "Baddeley & Hitch (1974); WCAG 3.3.4 Error Prevention; 2.4.8 Location",
    },

    "Zeigarnik Effect": {
        "criteria": (
            "Profile/setup completion: meter visible until 100%, updated in real-time. "
            "Multi-step form: save progress at each step (localStorage or server). "
            "Draft state: auto-save every 30 seconds for any text input. "
            "'Resume' entry point: shown on homepage/dashboard when incomplete flow exists. "
            "Completion percentage: shown as number AND visual bar — not just one."
        ),
        "code": """\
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
)}""",
        "test": (
            "Start a multi-step flow. Close the browser tab. Reopen. "
            "Is progress saved? Is there a 'Resume' prompt? "
            "Start creating content. Refresh the page. Is the draft preserved? "
            "If no to any: implement auto-save."
        ),
        "related": ["Goal-Gradient Effect", "Flow", "Peak-End Rule"],
        "standards": "Bluma Zeigarnik (1927); WCAG 2.2.6 Timeouts (warn before session expires)",
    },
}

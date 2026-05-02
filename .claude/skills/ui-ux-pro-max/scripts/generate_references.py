#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate individual reference files for each Law of UX, Humane by Design principle,
and Deceptive Design type.

Usage:
    python generate_references.py

Outputs to:
    references/laws/<slug>.md         (30 files)
    references/humane/<slug>.md       (7 files)
    references/deceptive/<slug>.md    (16 files)
"""

import os
import re
import sys

# Enrichment modules (battle-hardened additions)
try:
    from enrich_laws import ENRICHMENT as LAW_ENRICH
    from enrich_humane import ENRICHMENT as HUMANE_ENRICH
    from enrich_deceptive import ENRICHMENT as DECEPTIVE_ENRICH
except ImportError:
    # Fallback: run from any cwd by adding scripts dir to path
    _scripts = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, _scripts)
    from enrich_laws import ENRICHMENT as LAW_ENRICH
    from enrich_humane import ENRICHMENT as HUMANE_ENRICH
    from enrich_deceptive import ENRICHMENT as DECEPTIVE_ENRICH

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF_DIR = os.path.join(SKILL_DIR, "references")

def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")

def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"  wrote {os.path.relpath(path, SKILL_DIR)}")


# ─── LAWS OF UX ──────────────────────────────────────────────────────────────

LAWS = [
    {
        "name": "Aesthetic-Usability Effect",
        "summary": "Users perceive aesthetically pleasing design as more usable, even when it isn't.",
        "apply": "Invest in visual polish — consistent spacing, refined typography, cohesive color. Beauty buys goodwill that covers minor UX roughness.",
        "anti": "Shipping ugly-but-functional and assuming users will adapt.",
        "evaluate": "Would a first-time user trust this interface within 3 seconds based on looks alone?",
        "notes": "This effect means visual investment has functional ROI — not just aesthetics for aesthetics' sake. A polished design is perceived as more reliable and professional, which increases tolerance for small friction.",
    },
    {
        "name": "Choice Overload",
        "summary": "Too many options overwhelm users and cause decision paralysis or abandonment.",
        "apply": "Limit visible options to 3–5 primary choices. Use progressive disclosure — reveal more on demand. Recommend defaults. Pre-select the best option.",
        "anti": "Displaying all 47 filter options at once; showing every plan tier simultaneously without a 'recommended' indicator.",
        "evaluate": "Count primary choices on each screen. If >7, audit for consolidation or grouping.",
        "notes": "Also called the Paradox of Choice. Reducing options doesn't just reduce cognitive load — it can actually increase conversion and satisfaction. Users prefer fewer, better-curated options.",
    },
    {
        "name": "Chunking",
        "summary": "Breaking information into meaningful groups reduces cognitive load and aids retention.",
        "apply": "Group related fields in forms. Use card layouts. Separate navigation sections with dividers. Use whitespace to cluster related items.",
        "anti": "A 20-field form with no visual grouping; a settings page that lists all options in a flat list.",
        "evaluate": "Can users identify the logical groups on each screen without reading labels?",
        "notes": "Chunking applies to time (breaking processes into steps), space (grouping UI elements), and data (organizing tables and lists). The goal is to reduce the number of items the brain must track simultaneously.",
    },
    {
        "name": "Cognitive Bias",
        "summary": "Systematic mental shortcuts affect perception and decisions. Design should account for them — not exploit them.",
        "apply": "Use anchoring ethically (show original price before discount only when real). Use social proof honestly. Be aware of confirmation bias in your own design decisions — test with users who aren't like you.",
        "anti": "Fake scarcity countdowns, manipulative default selections, misleading price anchors, dark patterns that exploit loss aversion.",
        "evaluate": "Does any element of this UI exploit a bias in a way the user would object to if they noticed?",
        "notes": "Common biases in UI: anchoring (first number seen sets expectations), framing (how options are presented), loss aversion (losses hurt more than gains feel good), status quo bias (users stick with defaults). Ethical design works with these biases, not against the user's interests.",
    },
    {
        "name": "Cognitive Load",
        "summary": "The mental effort required to use an interface — minimize it.",
        "apply": "Use familiar patterns (Jakob's Law). Reduce choices. Pre-fill where possible. Use progressive disclosure. Show status clearly. Label icons.",
        "anti": "Novel navigation patterns requiring learning; icon-only UIs with no labels; walls of text; requiring users to remember info from previous screens.",
        "evaluate": "Can a new user complete the primary task without instructions?",
        "notes": "Three types: intrinsic (task complexity — can't fully eliminate), extraneous (bad design — always eliminate), germane (useful mental work that builds skill). Good design eliminates extraneous load while preserving germane load when it benefits the user.",
    },
    {
        "name": "Doherty Threshold",
        "summary": "Productivity peaks when system response is under 400ms — above that, users disengage.",
        "apply": "Show skeleton screens or spinners for anything >100ms. Use optimistic UI updates. Prefetch next likely content. Target <400ms for all interactions.",
        "anti": "Blank screens during loading; blocking the UI while fetching; no loading feedback whatsoever.",
        "evaluate": "Measure interaction→response time. Flag anything >400ms for optimization or feedback UI.",
        "notes": "Below 100ms feels instant. 100–400ms feels responsive. 400ms–1s users notice delay. >1s users start thinking about other things. >10s users abandon. Even if the action takes 2s, showing immediate feedback (animation, optimistic state) keeps perceived responsiveness under threshold.",
    },
    {
        "name": "Fitts's Law",
        "summary": "Time to click a target = function of distance and size. Bigger and closer = faster.",
        "apply": "Make CTAs large. Put primary actions near the user's cursor/thumb. Expand click area beyond visual bounds with padding. On mobile, design for the thumb zone.",
        "anti": "Small close buttons in corners; tiny radio buttons; link text that's 2 words long; touch targets under 44px.",
        "evaluate": "Are the most important interactive elements the largest and most reachable on each screen? Is every touch target ≥44×44px?",
        "notes": "The formula is MT = a + b × log₂(2D/W) — movement time scales with distance and inversely with width. Key insight: edges and corners of the screen are effectively infinite size because the cursor can't overshoot them. Mac's menu bar exploits this: it's at the top edge so users just throw the cursor up.",
    },
    {
        "name": "Flow",
        "summary": "Users enter a state of focused engagement when challenge matches skill and feedback is immediate.",
        "apply": "Match task difficulty to user skill level. Provide immediate feedback on actions. Eliminate interruptions during key tasks. Progress indicators help maintain state.",
        "anti": "Checkout flows interrupted by popups; modal dialogs during form completion; unclear progress; error messages that reset the form.",
        "evaluate": "During the primary user journey, count interruptions. Goal: zero.",
        "notes": "Flow state (Mihaly Csikszentmihalyi) requires: clear goals, immediate feedback, challenge-skill balance, and freedom from distraction. Designing for flow means protecting the user's attention bubble, especially during high-stakes flows like checkout or onboarding.",
    },
    {
        "name": "Goal-Gradient Effect",
        "summary": "Motivation to complete a goal increases as users get closer to it.",
        "apply": "Show progress explicitly (step 2 of 5, 60% complete). Use progress bars. Show how many items remain. Reward milestones with micro-celebrations.",
        "anti": "Multi-step flows with no progress indication; infinite-seeming forms; profile completion with no meter.",
        "evaluate": "At every step of every multi-step flow, does the user know exactly how far they are from completion?",
        "notes": "Loyalty punch cards exploit this: people are more likely to complete a card after getting their first stamp. In UI, this means a partially-filled progress bar motivates more than an empty one — which is why some products give 'free' head-start progress in onboarding.",
    },
    {
        "name": "Hick's Law",
        "summary": "Decision time grows logarithmically with the number and complexity of choices.",
        "apply": "Reduce navigation items. Offer smart defaults. Use wizards for complex setups. Pre-select the most common option. Break complex decisions into sequential simpler ones.",
        "anti": "Mega-menus with 50 items; settings pages with 30 toggles displayed at once; choosing a plan with 8 tiers shown simultaneously.",
        "evaluate": "Count navigation items. Primary nav should be ≤7 items; ideally ≤5.",
        "notes": "The formula is RT = a + b × log₂(n). Crucially, this applies to recognition (choosing from a list) more than recall. Removing items from a menu doesn't mean users lose access — it means they need to think less. Use search or progressive filtering for large option sets.",
    },
    {
        "name": "Jakob's Law",
        "summary": "Users spend most of their time on other sites — they expect your site to work the same way.",
        "apply": "Follow platform conventions: logo top-left links home, hamburger = mobile menu, blue underline = link, X = close modal. Don't reinvent interaction patterns without strong reason.",
        "anti": "Custom scroll behavior; non-standard button placements; icons with unexpected meanings; submit buttons on the left.",
        "evaluate": "Does every interactive element behave the way users expect from prior experience on other sites?",
        "notes": "Named after Jakob Nielsen. The implication is that innovation in UI has a real cost: users must learn new patterns. Innovate only when the benefit clearly outweighs the learning cost. Familiarity is a feature, not a lack of creativity.",
    },
    {
        "name": "Law of Common Region",
        "summary": "Elements inside a bounded area are perceived as belonging together.",
        "apply": "Use cards, panels, borders, and background fills to group related UI elements. Avoid grouping unrelated items inside the same container.",
        "anti": "A card that contains both account settings and unrelated promotions; mixing navigation and content in one visually bounded region.",
        "evaluate": "Does each visually bounded region contain only related items? Could removing the boundary cause confusion about what belongs together?",
        "notes": "One of Gestalt's grouping principles. Works even without color — a simple border or subtle background change creates a perceived 'region'. Particularly important in data-dense interfaces like dashboards where visual regions guide scanning.",
    },
    {
        "name": "Law of Proximity",
        "summary": "Objects near each other are perceived as related.",
        "apply": "Put labels directly above or beside their inputs. Keep action buttons near the content they affect. Use consistent spacing scale (4/8/16/24/32px). More space = less related.",
        "anti": "A form label 40px above its input; a delete button 200px away from the item it deletes; action buttons placed in headers far from their targets.",
        "evaluate": "For each label/input pair and each action/target pair — are they visually adjacent?",
        "notes": "Proximity works even without visual containers. White space is as powerful as borders for grouping. Tight spacing signals 'these belong together'; open spacing signals 'these are separate'. Consistent spacing scale (8px grid) makes proximity relationships predictable.",
    },
    {
        "name": "Law of Prägnanz",
        "summary": "Users interpret ambiguous or complex images as the simplest possible form.",
        "apply": "Design clean, simple icons with clear silhouettes. Avoid visual noise. Use simple geometric shapes. Reduce detail to the minimum needed for recognition.",
        "anti": "Overly complex icons with 20 fine details; UI elements that can be interpreted multiple ways; illustrations that are ambiguous at small sizes.",
        "evaluate": "Can each icon or visual element be identified correctly in under 1 second? Remove or simplify anything that fails.",
        "notes": "Prägnanz is German for 'conciseness' or 'pithiness'. The Gestalt principle states the brain seeks order and simplicity — it will regularize irregular shapes. This means complex icons are mentally simplified, often losing meaning. Simple > detailed for recognition.",
    },
    {
        "name": "Law of Similarity",
        "summary": "Elements that look similar are perceived as belonging to the same group or having the same function.",
        "apply": "Use consistent styling for same-type elements (all primary buttons look identical). Make interactive elements visually distinct from decorative/static elements.",
        "anti": "Same visual treatment for clickable buttons and decorative boxes; mixing link styles (some underlined, some not, some colored differently).",
        "evaluate": "Pick any two elements — does their visual similarity or difference accurately signal their relationship and function?",
        "notes": "Similarity via color, shape, size, or texture. The most powerful implication: interactive elements must be visually distinct from non-interactive ones. If a card looks like a button, users will try to click it. If a button looks like a card, they won't.",
    },
    {
        "name": "Law of Uniform Connectedness",
        "summary": "Elements visually connected by lines, color, or shared background are perceived as more related than proximity alone.",
        "apply": "Connect related data points with lines in charts. Use color coding for categories across multiple charts. Show step relationships with visual connectors.",
        "anti": "Unconnected step indicators in a wizard that look like separate blocks; data that belongs together but has no visual link.",
        "evaluate": "For each set of related elements, is there a visible visual element (line, color, shared background) explicitly connecting them?",
        "notes": "Uniform connectedness is stronger than proximity — a line between two distant elements makes them feel more related than two adjacent elements without a connection. Use this for flowcharts, multi-step indicators, data series in charts, and related controls.",
    },
    {
        "name": "Mental Model",
        "summary": "Users approach interfaces with pre-existing expectations about how things work based on prior experience.",
        "apply": "Name features what users actually call them (not internal jargon). Structure flows to match the user's expected sequence. Use familiar metaphors (shopping cart, inbox, folder).",
        "anti": "Technical jargon labels that only engineers understand; flows that skip steps users expect; metaphors that don't map to real-world equivalents.",
        "evaluate": "Do user tests reveal surprise at any step? Surprise = mental model mismatch. Fix mismatches, not users.",
        "notes": "Users build mental models from past experience. When UI matches the mental model, it feels intuitive. When it doesn't, it feels broken — even if it's technically correct. Discovery: your mental model as a designer is almost certainly wrong about your users. Test early, test often.",
    },
    {
        "name": "Miller's Law",
        "summary": "The average person can keep about 7 (±2) items in working memory at once.",
        "apply": "Cap navigation items at 7. Break long lists with pagination or grouping. Group form sections. Show ≤7 options in dropdowns before scrolling.",
        "anti": "Navigation with 12 items; 15-item dropdown as the first interaction; 10-step form with no section headers.",
        "evaluate": "Count any list or set of simultaneous choices. If >9, break it up, paginate, or group.",
        "notes": "Miller's original 1956 paper was about working memory capacity ('The Magical Number Seven, Plus or Minus Two'). Note that chunked items (grouped categories) each count as one item — so a nav with 7 labeled groups is fine even with 30 total items underneath.",
    },
    {
        "name": "Occam's Razor",
        "summary": "Among solutions that work equally well, the simplest one is best.",
        "apply": "Cut features that don't serve core use cases. Prefer one clear interaction path over multiple convoluted ones. Remove any UI element that doesn't earn its space.",
        "anti": "Feature bloat; settings dialogs with 50 options; overcomplicated navigation; modals within modals.",
        "evaluate": "For each UI element: what happens if we remove it? If the answer is 'nothing important', remove it.",
        "notes": "Applied to UX: simplicity is not about fewer features — it's about fewer explanations needed. A feature is simple if the user doesn't need to think about it. Complexity accumulates silently; regular audits against Occam's Razor prevent feature bloat from compounding.",
    },
    {
        "name": "Paradox of the Active User",
        "summary": "Users never read manuals — they start using software immediately and learn by doing.",
        "apply": "Design for immediate success without documentation. Use inline hints, contextual tooltips, and empty states that teach by example. First-run experience must be walkthrough-free.",
        "anti": "Requiring users to watch a video or read a guide before using the product; expecting users to understand features before they try them.",
        "evaluate": "Can a brand-new user complete the primary task on their very first session with zero external instruction?",
        "notes": "Named by Carroll & Rosson (1987). Users are 'active' in that they dive in immediately — but this backfires when the UI requires knowledge they haven't acquired. The design solution is to make the correct action obvious at every step without requiring prior learning.",
    },
    {
        "name": "Pareto Principle",
        "summary": "Roughly 80% of effects come from 20% of causes. In UX: 80% of usage comes from 20% of features.",
        "apply": "Identify the top 20% of features (by usage) and optimize them relentlessly. Surface them prominently. Don't bury the most-used actions in menus.",
        "anti": "Giving equal prominence to all features; burying frequently used actions to 'keep the UI clean'; optimizing rarely-used edge cases.",
        "evaluate": "What are the 3 most-used actions in this product? Are they front and center?",
        "notes": "Use analytics to find your 20%. Common finding: the 'primary' features the product team thinks are most important aren't the features users actually use most. The Pareto Principle reframes design priority from 'what's most interesting' to 'what's most used'.",
    },
    {
        "name": "Parkinson's Law",
        "summary": "Work expands to fill the time available. Content and attention expand to fill available space.",
        "apply": "Constrain content density deliberately. Don't add content just because there's empty space. Define and respect white space as a design element.",
        "anti": "Padding pages with filler content; infinite scrolling that encourages endless consumption; filling every pixel because empty space 'feels wrong'.",
        "evaluate": "Does every element on screen serve the user's goal, or is it filling space?",
        "notes": "Originally about bureaucratic work expanding to fill time. In UX, the analog is: screen real estate expands to be filled — which creates density, noise, and distraction. Intentional white space is a signal of design maturity. Restraint is a skill.",
    },
    {
        "name": "Peak-End Rule",
        "summary": "People judge an experience by its most intense moment (peak) and its ending — not the total sum.",
        "apply": "Design memorable, delightful moments at key points (successful purchase, onboarding completion). Make the ending exceptional (confirmation screens, success states). Avoid bad peaks (error states) and bad endings.",
        "anti": "Generic '✓ Order Confirmed' text; anticlimactic completion screens; flows that just stop without closure or next steps.",
        "evaluate": "What's the peak moment of delight in this flow? What's the ending experience? Are both excellent?",
        "notes": "From Kahneman & Tversky. The 'remembering self' judges experiences differently than the 'experiencing self'. A mostly-painful experience with a great ending is remembered better than a mostly-pleasant one with a bad ending. Invest heavily in success states and error recovery.",
    },
    {
        "name": "Postel's Law",
        "summary": "Be liberal in what you accept (input formats), conservative in what you send (output).",
        "apply": "Accept phone numbers in any format (normalize before validating). Accept dates as text. Auto-correct obvious search typos. Accept and trim leading/trailing whitespace silently.",
        "anti": "Rejecting '555-123-4567' when you want '5551234567'; rejecting lowercase email addresses; failing on extra spaces.",
        "evaluate": "Does every form field accept reasonable format variations without throwing errors?",
        "notes": "Originally an internet protocol principle (Jon Postel, TCP/IP). Applied to UI: users type things differently. Normalizing input on the system side — rather than demanding a specific format from the user — reduces friction with zero feature cost.",
    },
    {
        "name": "Selective Attention",
        "summary": "Users focus on stimuli relevant to their current goal — everything else is effectively invisible.",
        "apply": "Put critical information in the user's focus path. Reduce visual noise. Use contrast and hierarchy to direct attention. Important warnings need to be impossible to miss.",
        "anti": "Important disclaimers in small gray text; critical alerts styled like secondary content; warnings below the fold.",
        "evaluate": "Where does the eye go first on this screen? Is that the most important element?",
        "notes": "The 'inattentional blindness' phenomenon (gorilla video experiment) shows users miss obvious things when focused on a task. This means: warnings placed outside the task flow will be missed, required fields buried in long forms will be skipped, and terms buried in dense text will not be read.",
    },
    {
        "name": "Serial Position Effect",
        "summary": "Users best remember the first and last items in a series — primacy and recency effects.",
        "apply": "Put the most important action or option first or last in a list. CTA at the bottom of a long page works via recency. Primary nav item goes first. Recommended plan first or last.",
        "anti": "Burying the most important plan option in the middle of a pricing table; key CTA hidden mid-page.",
        "evaluate": "In each list or sequence, are the first and last positions occupied by the most important items?",
        "notes": "Two components: primacy (first items encoded more thoroughly) and recency (last items still in working memory). Middle items are worst remembered. Implication for navigation: items 4–6 of a 7-item nav get the least attention. Put your most important items at positions 1 and 7.",
    },
    {
        "name": "Tesler's Law",
        "summary": "Every system has inherent complexity that cannot be eliminated — it can only be moved (to the system or to the user).",
        "apply": "Absorb complexity in the system, not the UI. Pre-fill what can be inferred. Use smart defaults. Automate repetitive choices. Don't make users provide data the system could determine.",
        "anti": "Making users enter data the system could infer (country when you have IP, timezone when you have location); exposing backend complexity in the UI.",
        "evaluate": "What complexity has been pushed onto the user that the system could handle instead?",
        "notes": "Also called the Law of Conservation of Complexity, coined by Larry Tesler at Xerox PARC. The practical question is always: who pays the complexity tax? Good design means the system pays, not the user. This is why 'one-click checkout' is hard engineering — but worth it.",
    },
    {
        "name": "Von Restorff Effect",
        "summary": "When multiple similar objects exist, the one that differs from the rest is most likely to be remembered and noticed.",
        "apply": "Style your primary CTA differently from secondary actions. Use a highlighted 'Recommended' plan. Use color to make critical alerts stand out from regular UI.",
        "anti": "All buttons the same color; all plan tiers identical styling; critical alerts styled identically to informational notices.",
        "evaluate": "Is the most important interactive element on each screen visually distinct from everything else around it?",
        "notes": "Also called the Isolation Effect. Named after psychiatrist Hedwig von Restorff (1933). The key design application: you can only have one 'most important thing' per screen. If everything is highlighted, nothing is. Use this sparingly — one primary CTA, one recommended option, one critical alert style.",
    },
    {
        "name": "Working Memory",
        "summary": "Short-term cognitive workspace holds and manipulates information temporarily — overloading it causes errors.",
        "apply": "Confirm user selections as they proceed through multi-step flows. Show a cart summary. Display breadcrumbs. Don't make users remember details from earlier steps.",
        "anti": "Multi-step flows where users must remember choices from step 1 when at step 4; no order summary until the very end.",
        "evaluate": "At each step of any multi-step flow, can the user see what they've already chosen without going back?",
        "notes": "Working memory (Baddeley & Hitch) is distinct from short-term memory — it actively manipulates information, not just stores it. Typical capacity: 4 chunks, 20–30 second duration. Designing to offload working memory to the interface (persistent summaries, breadcrumbs, auto-fill) directly reduces errors.",
    },
    {
        "name": "Zeigarnik Effect",
        "summary": "People remember uncompleted tasks better than completed ones — unfinished things demand mental attention.",
        "apply": "Use incomplete state and progress indicators to motivate completion (profile strength meters, setup checklists). Save progress so users can resume. Show 'X% complete' for onboarding.",
        "anti": "Losing all form progress on navigation; no incomplete profile/setup indicator; no 'resume where you left off'.",
        "evaluate": "Does the product surface incomplete state to motivate re-engagement? Does it save user progress?",
        "notes": "Bluma Zeigarnik (1927) found waiters remembered unpaid orders better than paid ones. Applied to UX: incomplete tasks create a mental 'open loop' that drives return visits. LinkedIn's profile completion meter and Duolingo's streak exploit this. Ethical application: use to help users accomplish their goals, not manufacture fake incompleteness.",
    },
]

LAWS_TEMPLATE = """\
# {name}

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

{summary}

## Apply

{apply}

## Anti-Pattern

{anti}

## Evaluate

{evaluate}

## Notes

{notes}

## Quantified Criteria

{criteria}

## Implementation

```html
{code}
```

## Test Method

{test}

## Standards & Citations

{standards}

## Related Laws

{related_laws}
"""

# ─── HUMANE BY DESIGN ────────────────────────────────────────────────────────

HUMANE = [
    {
        "name": "Empowering",
        "summary": "Products should enhance human agency, not replace or diminish it. Prioritize user value over engagement metrics.",
        "description": "Empowering design centers on delivering genuine utility while respecting user autonomy. Technology should strengthen human capability, not dictate the rhythm of daily life. Users deserve to understand and influence the systems that affect them.",
        "practices": [
            ("User-controlled algorithms", "Let users see and adjust what content/recommendations they see. Provide 'why am I seeing this?' explanations for feed items."),
            ("Privacy and anonymity controls", "Give users meaningful, granular control over what data is collected and shared. Make opt-out as easy as opt-in."),
            ("Invisible until needed", "Technology should fade into the background. Don't interrupt users unless genuinely needed for their goals."),
            ("Usage transparency", "Show users how much time they spend, how often they return, what they've consumed. Don't hide usage metrics from users who want them."),
            ("Human in the loop for AI", "When AI makes decisions affecting users, provide explanations and allow users to override or appeal."),
        ],
        "checklist": [
            "Users can see and modify algorithmic recommendations",
            "Privacy settings are accessible from main settings, not buried",
            "App does not send more notifications than necessary for user value",
            "Usage stats are visible if the user wants them",
            "AI-driven features explain their reasoning on request",
        ],
        "anti": [
            "Hiding data deletion behind multi-step flows",
            "Making privacy settings hard to find (buried in submenus)",
            "Using engagement-maximizing algorithms with no user override",
            "Sending notifications to drive DAU metrics rather than user value",
            "Removing user ability to see or edit recommendation signals",
        ],
        "related": ["Transparent", "Resilient", "Finite"],
    },
    {
        "name": "Finite",
        "summary": "Design experiences with natural endpoints. Resist compulsive consumption patterns.",
        "description": "Finite design acknowledges that platforms are purposely engineered to eliminate natural stopping points. Humane products fight this by designing clear endings and requiring intentional action to continue — letting users decide when they've had enough.",
        "practices": [
            ("All caught up indicator", "When users reach current content, say so clearly. Don't auto-fill with older content to perpetuate the feed."),
            ("Load more instead of infinite scroll", "Require a deliberate tap/click to load more content. The user decides — not the algorithm."),
            ("Explicit autoplay controls", "Never auto-play video without user intent. Require a click. Stop after 1 video without a signal to continue."),
            ("Session nudges", "After extended sessions, offer 'You've been here X minutes' — offered, not forced."),
            ("Daily digest mode", "Allow users to batch content into a finite daily summary rather than a continuous stream."),
        ],
        "checklist": [
            "Feed or list has a defined end state (not infinite by default)",
            "Autoplay is off by default",
            "'Load more' replaces infinite auto-scroll where possible",
            "Session time visibility offered in settings",
            "No algorithmic refill of 'completed' feeds",
        ],
        "anti": [
            "Infinite scroll with automatic content refresh",
            "Autoplay with no visible off switch",
            "Feeds that never reach an end state",
            "Variable reward loops designed to maximize session time",
            "Removing all natural stopping points from an experience",
        ],
        "related": ["Intentional", "Inclusive", "Resilient"],
    },
    {
        "name": "Inclusive",
        "summary": "Design for the full range of human diversity. Solutions built for people with disabilities benefit everyone.",
        "description": "Inclusive design is a methodology, not an afterthought. Diverse teams produce more inclusive designs. When you design for someone with a disability first, the resulting solution often improves the experience for all users — captions help in noisy environments, large targets help everyone.",
        "practices": [
            ("Build diverse teams", "Homogeneous teams produce narrow solutions. Include people with disabilities in research, testing, and design decisions."),
            ("Design for disabilities first", "Captions benefit non-native speakers and noisy environments. Large touch targets benefit elderly users and people with motor difficulties."),
            ("Preserve platform accessibility features", "Never disable pinch-to-zoom, system font scaling, high contrast mode, or reduced motion. These are user rights, not features to toggle."),
            ("User control over experience", "Allow disabling parallax, animations, infinite scrolling, and autoplay. Let users shape their experience."),
            ("Multiple modalities", "Provide audio descriptions for video, captions for audio, text alternatives for images, keyboard alternatives for mouse interactions."),
        ],
        "checklist": [
            "viewport meta does NOT include user-scalable=no",
            "prefers-reduced-motion honored in all animations",
            "prefers-color-scheme: high-contrast not broken",
            "All images have descriptive alt text",
            "All videos have captions",
            "Touch targets ≥44×44px",
            "Color is not the sole differentiator (use shape/label too)",
            "Tested with a screen reader (VoiceOver / TalkBack / NVDA)",
        ],
        "anti": [
            "Disabling browser zoom via viewport meta",
            "Animations with no reduced-motion alternative",
            "Images without alt text",
            "Color-only status indicators (red/green with no label)",
            "Requiring fine motor precision for small touch targets",
            "Designing and testing only with the modal user persona",
        ],
        "related": ["Finite", "Intentional", "Resilient"],
    },
    {
        "name": "Intentional",
        "summary": "Use friction deliberately to protect users from mistakes and manipulation. Prioritize long-term wellbeing over short-term conversion.",
        "description": "Intentional design treats friction as a tool, not an obstacle. Some decisions benefit from deliberate slowdown. By incorporating positive friction, protecting user data by default, and prioritizing long-term wellbeing over immediate gains, products earn trust.",
        "practices": [
            ("Manual speed bumps", "Confirmation dialogs for destructive or irreversible actions (delete, cancel subscription, send to all contacts). Make the user pause and confirm."),
            ("Algorithmic speed bumps", "Use ML or rules to flag potentially harmful content before posting — not just after. Slow down content showing signals of harassment."),
            ("Positive friction", "Make some important decisions slightly harder on purpose. 'Are you sure?' before unfriending, before bulk actions, before sharing sensitive data."),
            ("Moderation nudges", "'You've been scrolling for 30 minutes. Take a break?' Offer — don't force. Respect the user's choice to continue."),
            ("No dark enrollment", "Never enroll users in subscriptions, lists, or trials without explicit, informed, active consent."),
        ],
        "checklist": [
            "Destructive actions require a confirmation step",
            "Subscribe/trial enrollment is explicit opt-in with clear pricing",
            "Bulk actions have a confirmation step",
            "Take-a-break feature offered for long sessions",
            "No pre-checked consent boxes",
            "No subscription enrollment buried in fine print",
        ],
        "anti": [
            "One-click delete with no undo or confirmation",
            "Pre-checked 'add to mailing list' boxes at checkout",
            "Confirm/Cancel buttons where Cancel is styled to look primary",
            "Frictionless enrollment in recurring subscriptions without clear disclosure",
            "Hiding subscription terms in footnotes",
        ],
        "related": ["Finite", "Inclusive", "Resilient"],
    },
    {
        "name": "Resilient",
        "summary": "Protect vulnerable users. Design anticipates misuse and prioritizes edge cases over the happy path.",
        "description": "Resilient design acknowledges that technology, when scaled rapidly without safeguards, can harm groups that fall outside the 'happy path.' Designing for vulnerability and diversity — beyond the modal user — produces safer, more trustworthy products.",
        "practices": [
            ("Content controls", "Allow users to control who sees their content, who can contact them, and who can comment. Default to restrictive settings for new users."),
            ("Community moderation tools", "Give communities tools to protect themselves: keyword filters, block lists, report flows that visibly lead to action."),
            ("Edge case design", "Ask: what does this feature look like for a victim of domestic abuse? For a teenager? For someone in crisis? Design for those cases explicitly."),
            ("Data and research balance", "Quantitative metrics (DAU, retention) hide harm to minorities. Supplement with qualitative research focused on edge users."),
            ("Opt-in sensitive permissions", "Location, contacts, and biometric data are opt-in only, with clear rationale for why the feature needs them."),
        ],
        "checklist": [
            "Block, mute, and report features exist and function correctly",
            "Users can restrict who contacts or messages them",
            "Privacy settings default to most restrictive for new accounts",
            "Edge cases tested beyond the modal user persona",
            "Location, contacts, camera permissions are opt-in with clear rationale",
            "Report flows result in visible action or feedback to the reporter",
        ],
        "anti": [
            "Public-by-default settings for new user accounts",
            "No block or mute feature",
            "Report flows that go nowhere with no feedback",
            "Location tracking on by default",
            "Designing and testing only with the modal user persona",
            "Quantitative metrics as the only signal of product health",
        ],
        "related": ["Respectful", "Finite", "Inclusive"],
    },
    {
        "name": "Respectful",
        "summary": "Respect users' time, attention, and mental state. Technology should work alongside human priorities, not against them.",
        "description": "Respectful design draws from the concept of 'calm technology' — creating digital experiences that inform on the periphery of attention rather than demanding it. Notifications should match their urgency to their delivery method. Interactions should respect context and timing.",
        "practices": [
            ("Align urgency to delivery method", "Critical: push notification. Normal: in-app badge. Low: weekly digest email. Don't push-notify for 'someone liked your photo.'"),
            ("User-configurable notifications", "Let users choose what notifies them, when, and how. Granular per-type controls, not all-or-nothing toggles."),
            ("Full text in email notifications", "Don't send 'You have a new message. Click to read.' Include the actual content so users don't need to open the app."),
            ("Respect context", "No marketing emails at 3am. No 'you haven't visited in 2 days' guilt trips. Honor Do Not Disturb and quiet hours."),
            ("Calm technology", "Design to inform, not to demand. Information available at the periphery of attention when needed; invisible otherwise."),
        ],
        "checklist": [
            "Notification defaults are conservative (most off by default, opt-in for non-critical)",
            "Notification types can be configured individually per category",
            "Email digests include full content, not teasers that require app opens",
            "No re-engagement emails styled as personal messages from the team",
            "Marketing respects timezone and quiet hours",
            "Dismissed prompts respected for ≥30 days",
        ],
        "anti": [
            "Defaulting all notification types to ON",
            "Re-engagement emails with manufactured urgency ('Your account will be deleted!')",
            "Notification bait: notifying about trivial events to drive app opens",
            "Email subject lines designed to feel personal but are fully automated",
            "Interrupting users in the middle of tasks with unrelated prompts",
        ],
        "related": ["Resilient", "Transparent", "Empowering"],
    },
    {
        "name": "Transparent",
        "summary": "Be clear about intentions, honest in actions, and free of dark patterns.",
        "description": "Transparent design gives users the right to know what they're agreeing to — in plain language, before they sign up. Data collection is disclosed honestly. Users can access, export, and delete their data. Ads are labeled. Exits are easy. Interface changes don't confuse users into clicking the wrong thing.",
        "practices": [
            ("Right to know", "Explicit, plain-language disclosure of what a product does with user data. Before sign-up, not buried in ToS after account creation."),
            ("Data transparency", "Show users what data is collected, why, and how long it's kept. Accessible from settings — not a link to a 40-page privacy policy."),
            ("Access to data", "Let users download their data in a usable format. Not a cryptic JSON blob with no documentation."),
            ("Right to be forgotten", "Account deletion is permanent and complete within a reasonable timeframe. No hidden reactivation windows that delay full deletion."),
            ("No misdirection", "Ads are labeled as ads. Navigation is consistent and predictable. Interface doesn't change to trick users into clicking wrong things."),
            ("Easy exit", "Unsubscribe is one click. Account deletion is ≤3 steps and self-service. Cancellation flows are not obstacle courses."),
        ],
        "checklist": [
            "Data collection explained in plain language before sign-up",
            "Privacy dashboard accessible from main settings (not footer link only)",
            "Data export is self-service and available",
            "Account deletion is clearly documented and functional within ≤3 steps",
            "Ads are labeled as ads, visually distinct from content",
            "Unsubscribe is one click in all marketing emails",
            "Cancellation flow does not use manipulative retention tactics",
            "ToS changes are surfaced and highlighted on next login",
        ],
        "anti": [
            "Roach motel pattern: easy to enter, hard to leave",
            "'We may share your data with partners' without naming them",
            "Account 'deactivation' that isn't actual deletion",
            "Cancellation flows that require calling a phone number",
            "Cookie consent banners where 'Accept All' is the only easy option",
            "Interface changes designed to confuse users into clicking primary actions",
        ],
        "related": ["Empowering", "Resilient", "Respectful"],
    },
]

HUMANE_TEMPLATE = """\
# {name}

**Source:** https://humanebydesign.com/principles/{slug}
**Category:** Humane by Design

## Summary

{summary}

## Description

{description}

## Practices

{practices}

## Design Checklist

{checklist}

## Anti-Patterns (Avoid)

{anti}

## Related Principles

{related}

## Code Review Flags

Flag these patterns during code review:

{code_flags}

## Regulatory Context

{regulatory}

## Compliant Implementation

```jsx
{code_example}
```

## Metrics

{metrics}
"""

# ─── DECEPTIVE DESIGN ────────────────────────────────────────────────────────

DECEPTIVE = [
    {
        "name": "Comparison Prevention",
        "summary": "Products and pricing are structured to make meaningful comparison between options impossible.",
        "definition": "The user struggles to compare products because features and prices are deliberately combined in complex ways, bundled inconsistently, or presented with different terminology across tiers.",
        "harm": "Users can't make an informed choice — they default to impulse, inertia, or the vendor's preferred option. Decision-making is compromised by design.",
        "examples": [
            "Pricing tables where each tier uses different feature names for the same underlying capability",
            "Feature bundles that can't be broken apart for comparison",
            "Removing a free tier when launching premium to prevent comparison",
            "Presenting competitors' prices in the worst possible light with cherry-picked metrics",
        ],
        "avoid": "Provide a clear, consistent feature comparison table. Use the same feature names across all tiers. Allow side-by-side comparison. If your product is genuinely better, honest comparison will show that.",
        "ethical": "Highlight your genuine differentiators clearly. Honest comparison helps users who are right for you decide faster — and reduces churn from users who chose the wrong product.",
    },
    {
        "name": "Confirmshaming",
        "summary": "Opt-out buttons are written to emotionally manipulate users into accepting offers they would otherwise decline.",
        "definition": "The user is emotionally manipulated into accepting an offer by making the decline option feel shameful, stupid, or self-destructive (e.g., 'No thanks, I don't want to save money').",
        "harm": "Exploits emotional vulnerability to override rational decision-making. Users feel judged for exercising a legitimate choice. Damages brand trust when noticed.",
        "examples": [
            "'No thanks, I hate saving money.' as the dismiss button",
            "'I'll stay ignorant about my health' as opt-out of newsletter",
            "'No, I don't want to be a great parent' as decline for parenting app",
            "Exit intent popup with shame-framed dismiss copy",
        ],
        "avoid": "Write all opt-out and dismiss copy neutrally: 'No thanks', 'Maybe later', 'Decline', 'Not now'. Never editorialize the user's choice. The accept copy should carry the value proposition — not the decline copy.",
        "ethical": "Strong, honest accept copy is more persuasive than shame. 'Save 30% today' is better than shaming the alternative. Users who opt in voluntarily are better customers.",
    },
    {
        "name": "Disguised Ads",
        "summary": "Advertisements are styled to look like editorial content, organic search results, or navigation elements.",
        "definition": "The user mistakes an advertisement for genuine content — a disguised ad — because the visual treatment matches editorial or organic results without clear labeling.",
        "harm": "Users click paid placements believing they're getting neutral information or organic results. Trust collapses when discovered. Regulatory risk in many jurisdictions.",
        "examples": [
            "Search results with 'Ad' label in tiny, low-contrast text",
            "'Recommended articles' sections that are fully paid placements without disclosure",
            "Fake download buttons that trigger ads instead of downloads",
            "Sponsored content styled identically to editorial with no visible label",
        ],
        "avoid": "Label all advertisements clearly and prominently: 'Ad', 'Sponsored', 'Paid placement'. Style ads visually differently from organic content. Never place ads in navigation elements.",
        "ethical": "Native advertising can coexist with editorial content when clearly labeled and relevant. Honest labeling protects both user trust and legal compliance (FTC, ASA, etc.).",
    },
    {
        "name": "Fake Scarcity",
        "summary": "False indicators of limited supply are used to pressure users into purchasing decisions.",
        "definition": "The user is pressured into completing an action because they are shown a fake indication of limited supply or popularity — 'Only 3 left!' when there are thousands in stock.",
        "harm": "Triggers fear of missing out (FOMO) that overrides rational evaluation. Users make purchases they later regret. Discovered deception destroys trust and generates chargebacks.",
        "examples": [
            "Hotel booking sites showing 'Only 1 room left!' for every listing regardless of actual inventory",
            "E-commerce showing 'Low stock' for digital goods or items with unlimited inventory",
            "'Only 2 left at this price!' that resets daily",
            "Seat maps showing most seats as 'taken' to pressure seat upgrades",
        ],
        "avoid": "Only display scarcity messaging when inventory is genuinely limited. Verify actual stock before showing low-stock indicators. Never apply scarcity messaging to digital goods or unlimited inventory.",
        "ethical": "Real scarcity is a legitimate and compelling selling point. Surface it honestly when it genuinely exists — it's more persuasive because users trust it.",
    },
    {
        "name": "Fake Social Proof",
        "summary": "Fabricated reviews, inflated user counts, or fake activity notifications misrepresent product popularity.",
        "definition": "The user is misled into believing a product is more popular or credible than it really is, through fake reviews, purchased testimonials, inflated numbers, or fabricated real-time activity messages.",
        "harm": "Distorts user perception and decision-making. When discovered — and it often is — damages brand reputation severely. May constitute fraud in many jurisdictions.",
        "examples": [
            "Purchased 5-star reviews from review farms",
            "Fabricated '37 people viewing this right now' counters",
            "Stock photo testimonials with no real customers behind them",
            "Inflated download or user counts to create credibility",
        ],
        "avoid": "Use only verified, real customer reviews. Display real user counts. Label testimonials with real names and photos, or mark them as illustrative examples. 'Viewing now' counters must reflect real data.",
        "ethical": "Genuine social proof is more persuasive than fabricated proof because users can sense authenticity. Collect real reviews systematically. Real social proof compounds over time; fake proof is a liability.",
    },
    {
        "name": "Fake Urgency",
        "summary": "Countdown timers and deadline messaging are fabricated or reset to create artificial purchasing pressure.",
        "definition": "The user is pressured into completing an action because they are presented with a fake time limitation — a countdown that resets, a 'sale ends tonight' that runs year-round.",
        "harm": "Creates artificial pressure that bypasses deliberate decision-making. When users notice the timer resets, trust is permanently damaged. Increasingly illegal in many jurisdictions (UK, EU).",
        "examples": [
            "Countdown timer on a product page that resets on page refresh",
            "'Sale ends tonight!' banners that run 365 days per year",
            "'Offer expires in 2 hours' for evergreen pricing that never changes",
            "Flash sale with a timer that shows a different end time each visit",
        ],
        "avoid": "Only use countdown timers when the deadline is genuinely real and non-renewable. If you run the same 'sale' every week, it's not a sale — it's the price. Don't manufacture time pressure for decisions that have no real deadline.",
        "ethical": "Real limited-time offers — genuine flash sales, end-of-season discounts, actual limited quantities — create honest urgency that converts well because users can trust it. Save urgency for when it's real.",
    },
    {
        "name": "Forced Action",
        "summary": "Users must complete an undesirable or unrelated action before they can access what they came for.",
        "definition": "The user wants to do something (access content, use a feature, make a purchase), but they are required to first do something undesirable (register, share data, install an app, take a survey).",
        "harm": "Coerces users into data sharing or account creation they wouldn't freely choose. High abandonment rate at forced gates. Data collected this way has lower quality and consent validity.",
        "examples": [
            "'Sign up to see this article' for content that doesn't require personalization",
            "'Install the app to continue' blocking a web experience that could continue on web",
            "'Share your location to see results' for results that don't require location",
            "Mandatory survey before accessing content or download",
        ],
        "avoid": "Don't gate content behind registration when it doesn't need to be. Make app download optional. Ask for permissions only when needed for a specific feature, in context. Let users experience value before asking for commitment.",
        "ethical": "Earn account creation by demonstrating value first. Show a preview without registration. Request permissions at the moment they're needed for a specific feature the user has chosen to use.",
    },
    {
        "name": "Hard to Cancel",
        "summary": "Signing up is frictionless; cancelling requires excessive steps, phone calls, or deliberate obstruction.",
        "definition": "The user finds it easy to subscribe or sign up, but when they want to cancel, they encounter a deliberate obstacle course of extra steps, mandatory retention flows, phone requirements, or hidden options.",
        "harm": "Traps users in subscriptions through deliberate friction rather than genuine value. Generates chargebacks, complaints, and regulatory action. Damages brand reputation.",
        "examples": [
            "Cancel button hidden deep in account settings with no search visibility",
            "Cancellation requires calling customer support during business hours",
            "Mandatory retention flow of 4+ screens before cancellation is confirmed",
            "'Pause' option offered as the only visible choice when cancel is the goal",
        ],
        "avoid": "Cancellation must be as easy as subscription: online, self-service, ≤3 steps, no mandatory phone call. 'Pause' can be offered — as an option, after cancellation is confirmed.",
        "ethical": "Easy exit builds long-term trust. Users who leave on good terms come back. An optional exit survey (after cancellation is confirmed, not blocking it) gives genuine feedback without holding users hostage.",
    },
    {
        "name": "Hidden Costs",
        "summary": "Unexpected fees are revealed only at checkout, after the user has invested time and intent.",
        "definition": "The user reaches checkout to discover unexpected fees and charges — taxes, service fees, booking fees, delivery charges — that were not visible during browsing or product selection.",
        "harm": "Exploits sunk cost fallacy — users complete purchases they wouldn't have started knowing the real price. High cart abandonment when discovered late. Generates negative reviews and chargebacks.",
        "examples": [
            "Ticketmaster-style $15+ 'service fee' added only on the final checkout screen",
            "Shipping cost not shown until the last step of checkout",
            "Mandatory tip or 'resort fee' added at order confirmation",
            "Subscription showing monthly price but billing annually without clear disclosure",
        ],
        "avoid": "Show the total cost — including all fees, taxes, and shipping estimates — on product or listing pages. At minimum, show a cost estimate before checkout begins. Never add mandatory fees at the final step.",
        "ethical": "Upfront total pricing builds trust and reduces cart abandonment from genuine buyers. If your all-in price is competitive, there's no reason to hide fees.",
    },
    {
        "name": "Hidden Subscription",
        "summary": "Users are unknowingly enrolled in a recurring subscription, often through a free trial or one-time purchase.",
        "definition": "The user makes a one-time purchase, signs up for a free trial, or takes a promotional offer but is unknowingly enrolled in a recurring subscription or payment plan without clear disclosure.",
        "harm": "Users are charged repeatedly for something they didn't knowingly commit to. High chargeback rate. Regulatory risk (FTC, EU Consumer Rights Directive). Destroys trust when discovered.",
        "examples": [
            "Free trial requiring a credit card where recurring billing is disclosed only in footnote",
            "One-time 'starter kit' purchase that auto-enrolls in monthly product subscription",
            "App purchase that starts a subscription after 7 days without clear pre-trial notice",
            "Promotional bundle that converts to full-price recurring subscription after promotional period",
        ],
        "avoid": "Recurring charges require explicit, informed, active consent. Show the subscription price, billing cycle, and cancellation policy before collecting payment. Send an email reminder before the first charge after any free trial.",
        "ethical": "Be completely explicit: 'After your 30-day free trial, you'll be charged $9.99/month. Cancel anytime at [direct link].' Transparency on trial terms increases trial sign-ups from users who are genuinely interested.",
    },
    {
        "name": "Nagging",
        "summary": "Users are repeatedly interrupted by requests or prompts they have already dismissed.",
        "definition": "The user is persistently interrupted by the same prompts — review requests, upgrade upsells, notification permission requests, cookie banners — that reappear immediately or shortly after dismissal.",
        "harm": "Degrades user experience and increases frustration. Trains users to dismiss everything reflexively, including important messages. 'Notification fatigue' causes important prompts to be ignored.",
        "examples": [
            "App review prompt appearing after every 3rd session regardless of dismissal",
            "Cookie consent banner that reappears on every page load after dismissal",
            "Weekly 'upgrade to premium' modal that ignores previous dismissals",
            "Push notification permission request that reappears immediately after 'not now'",
        ],
        "avoid": "Respect dismissals. Log dismissals persistently. If a user dismisses a prompt, don't show it again for ≥30 days minimum. Limit to one interruptive prompt per session. Time prompts contextually, not by schedule.",
        "ethical": "Well-timed, contextual prompts shown once at the right moment (after a positive experience, at a natural pause) convert significantly better than repeated interruption. One good moment beats ten bad ones.",
    },
    {
        "name": "Obstruction",
        "summary": "Deliberate barriers are placed in the path of things users want to do — especially account deletion, data export, and opting out.",
        "definition": "The user is faced with barriers or hurdles that make it hard to complete a legitimate task or access information they're entitled to — particularly for exiting a service, accessing their own data, or exercising legal rights.",
        "harm": "Users give up on legitimate goals due to deliberate friction. Creates regulatory risk (GDPR, CCPA). Generates complaints and reputational damage. Traps users rather than retaining them through value.",
        "examples": [
            "GDPR data export request requires contacting support with 2-week wait",
            "Account deletion option missing from UI — requires emailing support",
            "Refund process requires sending a physical letter",
            "Data download results in an unexplained binary file with no documentation",
        ],
        "avoid": "Legal compliance flows (data export, account deletion) must be self-service and functional. Test them regularly. Don't hide account deletion. Make refund processes match purchase ease.",
        "ethical": "Easy exit builds trust and long-term loyalty. Users who can leave easily — and choose not to — are your best customers. Users who are trapped become critics.",
    },
    {
        "name": "Preselection",
        "summary": "Default options are pre-chosen to benefit the company rather than the user.",
        "definition": "The user is presented with a default option that has already been selected for them in order to influence their decision-making — usually in favor of the more expensive option, additional charges, or marketing consent.",
        "harm": "Exploits status quo bias and inertia. Users accept defaults they wouldn't choose if they thought about it. Marketing consent collected this way has low quality and legal validity.",
        "examples": [
            "'Add travel insurance' pre-checked by default at flight checkout",
            "'Subscribe to all marketing emails' pre-checked at account creation",
            "Most expensive plan pre-selected on pricing page",
            "Auto-renew enabled by default without prominent disclosure",
        ],
        "avoid": "Default to the option that best serves the user's expressed goals, not revenue. Don't pre-check marketing consent. Default to the most common/appropriate option, not the most profitable. Auto-renew requires explicit opt-in.",
        "ethical": "Smart defaults that genuinely serve users — pre-selecting the plan that matches what the user described needing — build trust and reduce support load. Pre-selection for user benefit is good design.",
    },
    {
        "name": "Sneaking",
        "summary": "Items or charges are added to a cart or agreement without explicit user action.",
        "definition": "The user is drawn into a transaction on false pretenses because pertinent information is hidden or delayed — items appear in the cart without the user adding them, or charges appear that weren't disclosed.",
        "harm": "Users agree to things they didn't knowingly choose. Generates chargebacks and complaints. Legally actionable in many jurisdictions. Destroys trust when discovered.",
        "examples": [
            "Charity donation pre-added to cart with small text; user must actively remove",
            "Upsell subscription silently added to cart during checkout flow",
            "'Bonus' product added to order without user action",
            "ToS change buried in app update notification with automatic consent",
        ],
        "avoid": "Never add anything to a cart or agreement without an explicit user action. Upsells and add-ons must be opt-in, not opt-out. ToS changes must be surfaced and acknowledged, not passively accepted.",
        "ethical": "Offer upsells as clear, explicit options at checkout with an opt-in checkbox. 'Add accident protection for $2?' with a checkbox is honest commerce; pre-adding it silently is deceptive.",
    },
    {
        "name": "Trick Wording",
        "summary": "Confusing, double-negative, or deliberately misleading language causes users to take unintended actions.",
        "definition": "The user is misled into taking an action due to confusing or misleading language — double negatives, ambiguous opt-in/opt-out phrasing, technical jargon, or copy designed to obscure rather than communicate.",
        "harm": "Users opt into things they thought they were opting out of. Users agree to terms they didn't understand. Legal challenge risk. Trust damage when users realize they were misled.",
        "examples": [
            "'Uncheck this box if you don't want to not receive marketing emails'",
            "'By signing up you agree to share data with our partners' in small print",
            "Privacy settings labeled with technical jargon unintelligible to general users",
            "'I agree to receive communications' where agreeing actually means opting out",
        ],
        "avoid": "Write all consent copy in plain, affirmative language. Test with users who aren't familiar with your product or industry. Avoid double negatives in any consent or preference context. Use consistent meaning for checkboxes (checked = active).",
        "ethical": "Clear language serves user trust and produces higher-quality consent. Users who genuinely understood what they agreed to don't chargeback, complain, or file regulatory complaints. Plain language is good legal hygiene.",
    },
    {
        "name": "Visual Interference",
        "summary": "Important information is hidden, obscured, or visually disguised so users miss it.",
        "definition": "The user expects to see information presented clearly and predictably, but critical content — terms, fees, consent language, cancel options — is hidden through low contrast, tiny text, visual camouflage, or placement outside the user's attention path.",
        "harm": "Users miss legally and practically significant information. Consent collected via hidden disclosure has weak legal standing. Chargeback and complaint risk. Regulatory challenge (WCAG, FTC guidelines).",
        "examples": [
            "'Recurring charges apply' in 8px light gray text on a white background",
            "Cancel button styled identically to the page background",
            "Important cancellation terms placed below the fold on the checkout confirmation page",
            "Key subscription terms in a horizontal scroll container that doesn't indicate scrollable content",
        ],
        "avoid": "All legally and practically significant text must meet WCAG AA contrast (4.5:1 for normal text). Destructive action buttons must be visually distinct. Critical terms must appear above the fold on their relevant screen. Don't use visual design to hide what users need to see.",
        "ethical": "If your terms are fair, making them legible doesn't hurt conversion — it builds trust. Readable terms are good legal hygiene and produce higher-quality, more defensible consent.",
    },
]

DECEPTIVE_TEMPLATE = """\
# {name}

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

{summary}

## Definition

{definition}

## How It Harms Users

{harm}

## Examples

{examples}

## How to Avoid It

{avoid}

## Ethical Alternative

{ethical}

## Detection in Code Review

Flag these patterns during audit:

{detection}

## Regulatory Risk

{regulatory_risk}

## Compliant Implementation

```html
{compliant}
```

## Known Enforcement Cases

{known_cases}
"""


def generate_laws():
    out_dir = os.path.join(REF_DIR, "laws")
    for law in LAWS:
        e = LAW_ENRICH.get(law["name"], {})
        related_laws_md = ", ".join(e.get("related", [])) or "_See related laws above_"
        content = LAWS_TEMPLATE.format(
            **law,
            criteria=e.get("criteria", "_No quantified criteria defined._"),
            code=e.get("code", "<!-- no example —>"),
            test=e.get("test", "_No test method defined._"),
            standards=e.get("standards", "_No standards cited._"),
            related_laws=related_laws_md,
        )
        path = os.path.join(out_dir, slug(law["name"]) + ".md")
        write(path, content)
    print(f"  {len(LAWS)} law files written")


def generate_humane():
    out_dir = os.path.join(REF_DIR, "humane")
    for p in HUMANE:
        e = HUMANE_ENRICH.get(p["name"], {})
        practices_md = "\n".join(
            f"### {title}\n{desc}\n" for title, desc in p["practices"]
        )
        checklist_md = "\n".join(f"- [ ] {item}" for item in p["checklist"])
        anti_md = "\n".join(f"- {item}" for item in p["anti"])
        related_md = ", ".join(p["related"])
        code_flags_md = "\n".join(f"- `{flag}`" for flag in e.get("code_flags", []))
        content = HUMANE_TEMPLATE.format(
            name=p["name"],
            slug=slug(p["name"]),
            summary=p["summary"],
            description=p["description"],
            practices=practices_md,
            checklist=checklist_md,
            anti=anti_md,
            related=related_md,
            code_flags=code_flags_md or "_No code flags defined._",
            regulatory=e.get("regulatory", "_No regulatory context defined._"),
            code_example=e.get("code_example", "// no example"),
            metrics=e.get("metrics", "_No metrics defined._"),
        )
        path = os.path.join(out_dir, slug(p["name"]) + ".md")
        write(path, content)
    print(f"  {len(HUMANE)} humane principle files written")


def generate_deceptive():
    out_dir = os.path.join(REF_DIR, "deceptive")
    for d in DECEPTIVE:
        e = DECEPTIVE_ENRICH.get(d["name"], {})
        examples_md = "\n".join(f"- {ex}" for ex in d["examples"])
        detection_md = "\n".join(f"- {flag}" for flag in e.get("detection", []))
        content = DECEPTIVE_TEMPLATE.format(
            name=d["name"],
            summary=d["summary"],
            definition=d["definition"],
            harm=d["harm"],
            examples=examples_md,
            avoid=d["avoid"],
            ethical=d["ethical"],
            detection=detection_md or "_No detection flags defined._",
            regulatory_risk=e.get("regulatory", "_No regulatory context defined._"),
            compliant=e.get("compliant", "<!-- no example -->"),
            known_cases=e.get("known_cases", "_No known enforcement cases on record._"),
        )
        path = os.path.join(out_dir, slug(d["name"]) + ".md")
        write(path, content)
    print(f"  {len(DECEPTIVE)} deceptive pattern files written")


def generate_index():
    """Write a combined index file for each category."""
    # Laws index
    lines = ["# Laws of UX — Index\n", "Source: https://lawsofux.com\n"]
    for law in LAWS:
        lines.append(f"- [{law['name']}](laws/{slug(law['name'])}.md) — {law['summary']}")
    write(os.path.join(REF_DIR, "laws-index.md"), "\n".join(lines))

    # Humane index
    lines = ["# Humane by Design — Index\n", "Source: https://humanebydesign.com/principles\n"]
    for p in HUMANE:
        lines.append(f"- [{p['name']}](humane/{slug(p['name'])}.md) — {p['summary']}")
    write(os.path.join(REF_DIR, "humane-index.md"), "\n".join(lines))

    # Deceptive index
    lines = ["# Deceptive Design Types — Index\n", "Source: https://www.deceptive.design/types\n"]
    for d in DECEPTIVE:
        lines.append(f"- [{d['name']}](deceptive/{slug(d['name'])}.md) — {d['summary']}")
    write(os.path.join(REF_DIR, "deceptive-index.md"), "\n".join(lines))

    print("  3 index files written")


if __name__ == "__main__":
    print("Generating Laws of UX files...")
    generate_laws()
    print("Generating Humane by Design files...")
    generate_humane()
    print("Generating Deceptive Design files...")
    generate_deceptive()
    print("Generating index files...")
    generate_index()
    total = len(LAWS) + len(HUMANE) + len(DECEPTIVE) + 3
    print(f"\nDone — {total} files written to {os.path.relpath(REF_DIR, SKILL_DIR)}/")

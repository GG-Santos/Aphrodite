#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UI/UX Ethics & Principles Checker

Surfaces relevant Laws of UX, Humane by Design principles, and
deceptive design patterns for a given UI component or feature.

Usage:
  python ethics_check.py "<component or feature description>"
  python ethics_check.py "checkout flow with subscription upsell"
  python ethics_check.py "notification settings page"
  python ethics_check.py "pricing page" --focus deceptive
  python ethics_check.py "onboarding flow" --focus humane
  python ethics_check.py "form design" --focus laws
  python ethics_check.py --audit-all   # full checklist, no filtering
"""

import sys
import io
import re
import argparse
import textwrap

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
if sys.stderr.encoding and sys.stderr.encoding.lower() != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


LAWS_OF_UX = [
    {
        "name": "Aesthetic-Usability Effect",
        "summary": "Visually pleasing = perceived as more usable. Polish builds goodwill.",
        "apply": "Invest in visual refinement. Consistent spacing, typography, color.",
        "anti": "Shipping functional-but-ugly assuming users will adapt.",
        "keywords": ["visual", "design", "appearance", "look", "style", "polish", "brand", "landing", "hero"],
    },
    {
        "name": "Choice Overload",
        "summary": "Too many options cause decision paralysis and abandonment.",
        "apply": "Limit to ≤7 primary choices. Progressive disclosure. Recommend defaults.",
        "anti": "Showing all options simultaneously (all 47 filters, all plan tiers).",
        "keywords": ["options", "plan", "pricing", "filter", "menu", "dropdown", "settings", "choice", "tier", "package"],
    },
    {
        "name": "Chunking",
        "summary": "Group related info into meaningful units to reduce cognitive load.",
        "apply": "Group form fields. Use cards. Separate sections with whitespace.",
        "anti": "20-field form with no visual grouping.",
        "keywords": ["form", "fields", "group", "section", "layout", "card", "dashboard", "data", "information"],
    },
    {
        "name": "Cognitive Bias",
        "summary": "Mental shortcuts affect decisions. Design with — not against — them ethically.",
        "apply": "Use anchoring, social proof, defaults ethically. Don't exploit biases.",
        "anti": "Fake scarcity, manipulative defaults, misleading anchors.",
        "keywords": ["pricing", "sale", "discount", "default", "anchor", "social proof", "review", "rating", "popular"],
    },
    {
        "name": "Cognitive Load",
        "summary": "Minimize mental effort required to understand and use the interface.",
        "apply": "Familiar patterns. Reduce choices. Pre-fill. Progressive disclosure.",
        "anti": "Novel nav patterns requiring learning; icon-only UIs; walls of text.",
        "keywords": ["complex", "confusing", "difficult", "learn", "navigate", "understand", "onboard", "new user"],
    },
    {
        "name": "Doherty Threshold",
        "summary": "Response must be <400ms or show feedback. Faster = more productive users.",
        "apply": "Skeleton screens for >100ms loads. Optimistic UI. Target <400ms.",
        "anti": "Blank screen during load; blocking UI; no loading feedback.",
        "keywords": ["loading", "performance", "slow", "fast", "response", "fetch", "async", "api", "wait", "skeleton"],
    },
    {
        "name": "Fitts's Law",
        "summary": "Bigger + closer = easier to click. Make important targets large.",
        "apply": "Large CTAs. Thumb-zone on mobile. Expand click area with padding.",
        "anti": "Tiny close buttons; small radio buttons; short link text.",
        "keywords": ["button", "click", "target", "touch", "mobile", "cta", "action", "tap", "close", "icon", "link"],
    },
    {
        "name": "Flow",
        "summary": "Users enter focused engagement when challenge matches skill and feedback is immediate.",
        "apply": "No interruptions during key tasks. Clear progress. Immediate feedback.",
        "anti": "Checkout popups; modal interruptions during form completion.",
        "keywords": ["checkout", "flow", "task", "progress", "step", "wizard", "onboarding", "purchase", "complete", "journey"],
    },
    {
        "name": "Goal-Gradient Effect",
        "summary": "Motivation increases closer to a goal. Show progress.",
        "apply": "Progress bars, step indicators, % complete. Reward milestones.",
        "anti": "Multi-step flows with no progress shown.",
        "keywords": ["progress", "step", "wizard", "multi-step", "onboarding", "checkout", "complete", "profile", "setup"],
    },
    {
        "name": "Hick's Law",
        "summary": "Decision time grows with number of choices. Fewer = faster decisions.",
        "apply": "Nav ≤7 items. Smart defaults. Wizards for complex setups.",
        "anti": "Mega-menus with 50 items; settings pages with 30+ toggles.",
        "keywords": ["navigation", "menu", "nav", "options", "items", "settings", "choices", "actions", "toolbar"],
    },
    {
        "name": "Jakob's Law",
        "summary": "Users expect your site to work like other sites they know.",
        "apply": "Follow platform conventions. Logo top-left. Hamburger = mobile menu.",
        "anti": "Custom scroll; non-standard button placement; unexpected icon meanings.",
        "keywords": ["convention", "standard", "familiar", "pattern", "navigation", "layout", "header", "footer", "sidebar"],
    },
    {
        "name": "Law of Common Region",
        "summary": "Elements inside a bounded area are perceived as related.",
        "apply": "Cards, panels, borders to group related elements.",
        "anti": "Card mixing account settings with unrelated promotions.",
        "keywords": ["card", "panel", "group", "border", "container", "region", "box", "section", "layout"],
    },
    {
        "name": "Law of Proximity",
        "summary": "Closer elements are perceived as related. Use spacing intentionally.",
        "apply": "Labels adjacent to inputs. Actions near their targets.",
        "anti": "Form label 40px from its input; delete button far from its item.",
        "keywords": ["label", "input", "form", "spacing", "layout", "field", "button", "action"],
    },
    {
        "name": "Law of Prägnanz",
        "summary": "Users interpret ambiguous visuals as the simplest form.",
        "apply": "Simple, clear icon silhouettes. Reduce visual noise.",
        "anti": "Overly complex icons; elements with multiple interpretations.",
        "keywords": ["icon", "visual", "graphic", "image", "shape", "symbol", "illustration"],
    },
    {
        "name": "Law of Similarity",
        "summary": "Similar-looking elements are perceived as the same type.",
        "apply": "All primary buttons look the same. Interactive ≠ decorative visually.",
        "anti": "Same visual style for clickable buttons and decorative boxes.",
        "keywords": ["button", "style", "consistent", "visual", "design system", "component", "interactive", "link"],
    },
    {
        "name": "Law of Uniform Connectedness",
        "summary": "Visually connected elements are perceived as more related.",
        "apply": "Lines between data points in charts. Color coding for categories.",
        "anti": "Unconnected step indicators; related data with no visual link.",
        "keywords": ["chart", "graph", "data", "category", "group", "connect", "relate", "step", "flow"],
    },
    {
        "name": "Mental Model",
        "summary": "Users have pre-existing expectations of how things work.",
        "apply": "Name features what users call them. Use familiar metaphors.",
        "anti": "Jargon labels; technical naming; flows that skip expected steps.",
        "keywords": ["label", "name", "terminology", "flow", "user research", "expectation", "intuitive", "confusing"],
    },
    {
        "name": "Miller's Law",
        "summary": "Working memory holds ~7 items. Chunk and limit lists.",
        "apply": "Nav ≤7 items. Paginate long lists. Group form sections.",
        "anti": "Navigation with 12 items; 15-item first dropdown; 10-section form.",
        "keywords": ["list", "navigation", "items", "dropdown", "options", "choices", "form", "section", "menu"],
    },
    {
        "name": "Occam's Razor",
        "summary": "Simplest solution with fewest assumptions is usually best.",
        "apply": "Cut features without core value. One clear path over multiple convoluted ones.",
        "anti": "Feature bloat; 50-option settings dialogs; overcomplicated flows.",
        "keywords": ["feature", "complex", "simple", "simplify", "reduce", "settings", "options", "clean"],
    },
    {
        "name": "Paradox of the Active User",
        "summary": "Users never read docs — they start immediately.",
        "apply": "Design for immediate success. Inline hints. Empty states that teach.",
        "anti": "Requiring users to watch a video or read a guide first.",
        "keywords": ["onboarding", "new user", "first time", "empty state", "tutorial", "help", "guide", "tooltip"],
    },
    {
        "name": "Pareto Principle",
        "summary": "80% of usage comes from 20% of features. Optimize the important 20%.",
        "apply": "Surface your top 3 most-used actions prominently.",
        "anti": "Giving equal prominence to all features; burying frequent actions.",
        "keywords": ["dashboard", "home", "main", "primary", "action", "feature", "workflow", "common", "frequent"],
    },
    {
        "name": "Parkinson's Law",
        "summary": "Work (and content) expands to fill available space. Constrain deliberately.",
        "apply": "Don't fill space with filler. Every element must serve user goal.",
        "anti": "Infinite scroll designed to fill time; padding pages with filler.",
        "keywords": ["feed", "scroll", "content", "filler", "padding", "space", "density", "infinite"],
    },
    {
        "name": "Peak-End Rule",
        "summary": "People judge by the peak moment and ending — not the average.",
        "apply": "Design delightful peaks (success states). Make endings excellent.",
        "anti": "Generic success screen; anticlimactic confirmation; flows that just stop.",
        "keywords": ["success", "confirmation", "complete", "finish", "end", "result", "thank you", "onboarding", "purchase"],
    },
    {
        "name": "Postel's Law",
        "summary": "Accept input liberally (any format); output conservatively (precise).",
        "apply": "Accept phone/date in any format; normalize before validating.",
        "anti": "Rejecting '555-123-4567' when wanting '5551234567'.",
        "keywords": ["form", "input", "validation", "phone", "date", "email", "format", "field", "error"],
    },
    {
        "name": "Selective Attention",
        "summary": "Users focus only on what's relevant to their goal. Everything else is invisible.",
        "apply": "Put critical info in the user's focus path. High contrast for important elements.",
        "anti": "Important disclaimers in small gray text; critical alerts styled as secondary.",
        "keywords": ["attention", "focus", "hierarchy", "contrast", "important", "alert", "warning", "highlight", "notice"],
    },
    {
        "name": "Serial Position Effect",
        "summary": "Users remember first and last items best.",
        "apply": "Put most important action first or last in lists. CTA at bottom of long pages.",
        "anti": "Key option buried in the middle of a pricing table.",
        "keywords": ["list", "pricing", "navigation", "menu", "order", "position", "first", "last", "cta", "table"],
    },
    {
        "name": "Tesler's Law",
        "summary": "Every system has inherent complexity — absorb it in the system, not the UI.",
        "apply": "Pre-fill what can be inferred. Smart defaults. Automate repetitive choices.",
        "anti": "Making users enter data the system could infer; exposing backend complexity.",
        "keywords": ["form", "fill", "default", "complex", "manual", "automate", "smart", "prefill", "simplify"],
    },
    {
        "name": "Von Restorff Effect",
        "summary": "The element that differs from similar ones is best remembered.",
        "apply": "Style primary CTA differently. Highlight recommended plan. Use color for critical alerts.",
        "anti": "All buttons same color; all plan tiers identical; critical alerts like regular info.",
        "keywords": ["cta", "button", "pricing", "plan", "highlight", "recommended", "primary", "action", "alert", "badge"],
    },
    {
        "name": "Working Memory",
        "summary": "Short-term memory is limited — don't make users remember earlier steps.",
        "apply": "Show cart summary. Display breadcrumbs. Confirm selections as user proceeds.",
        "anti": "Multi-step flows where users must remember step 1 choices at step 4.",
        "keywords": ["checkout", "wizard", "multi-step", "form", "breadcrumb", "summary", "cart", "confirm", "step"],
    },
    {
        "name": "Zeigarnik Effect",
        "summary": "Incomplete tasks are remembered better than completed ones.",
        "apply": "Progress indicators, profile completion meters. Save progress. 'Resume' flows.",
        "anti": "Losing form progress on navigation; no incomplete state shown.",
        "keywords": ["progress", "complete", "profile", "onboarding", "resume", "save", "draft", "incomplete", "setup"],
    },
]

HUMANE_PRINCIPLES = [
    {
        "name": "Empowering",
        "summary": "Enhance human agency. Users control their experience.",
        "practices": [
            "User-controlled algorithms and recommendations",
            "Granular privacy controls, easy to find",
            "Usage transparency (time spent, content consumed)",
            "AI decisions are explainable and overridable",
        ],
        "keywords": ["algorithm", "recommendation", "feed", "privacy", "data", "settings", "ai", "personalization", "control", "notification"],
    },
    {
        "name": "Finite",
        "summary": "Design natural stopping points. Fight compulsive use.",
        "practices": [
            '"All caught up" indicator at end of feed',
            "Load more button instead of infinite scroll",
            "Explicit autoplay controls (off by default)",
            "Session duration visibility",
        ],
        "keywords": ["feed", "scroll", "infinite", "video", "autoplay", "content", "stream", "news", "social", "media", "watch"],
    },
    {
        "name": "Inclusive",
        "summary": "Design for full human diversity. Disabilities first.",
        "practices": [
            "Never disable browser zoom",
            "Honor prefers-reduced-motion",
            "Screen reader tested",
            "Color is not the sole differentiator",
            "Touch targets ≥44px",
        ],
        "keywords": ["accessibility", "a11y", "screen reader", "motion", "zoom", "contrast", "aria", "keyboard", "disability", "inclusive"],
    },
    {
        "name": "Intentional",
        "summary": "Use friction deliberately to protect users from mistakes.",
        "practices": [
            "Confirmation dialogs for destructive actions",
            "Explicit opt-in for subscriptions",
            "No pre-checked consent boxes",
            "Break nudges for long sessions",
        ],
        "keywords": ["delete", "cancel", "subscribe", "consent", "opt-in", "confirm", "irreversible", "destructive", "subscription", "trial"],
    },
    {
        "name": "Resilient",
        "summary": "Protect vulnerable users. Design for edge cases and misuse.",
        "practices": [
            "Block, mute, report features that work",
            "Privacy defaults to restrictive for new users",
            "Design for users beyond the happy path",
            "Permissions are opt-in with clear rationale",
        ],
        "keywords": ["block", "mute", "report", "privacy", "safety", "vulnerable", "permission", "location", "contact", "moderation"],
    },
    {
        "name": "Respectful",
        "summary": "Respect time, attention, and mental state. Calm technology.",
        "practices": [
            "Notifications match urgency (no push for low-priority)",
            "User-configurable notification types",
            "Full text in email notifications (not teasers)",
            "No manufactured urgency in re-engagement",
        ],
        "keywords": ["notification", "email", "push", "alert", "re-engagement", "marketing", "badge", "message", "interrupt", "attention"],
    },
    {
        "name": "Transparent",
        "summary": "Clear about intentions. Honest actions. No dark patterns.",
        "practices": [
            "Plain-language data disclosure before sign-up",
            "Account deletion ≤3 steps, self-service",
            "Ads clearly labeled as ads",
            "Unsubscribe is one click",
            "Data export self-service",
        ],
        "keywords": ["privacy", "data", "terms", "delete", "account", "unsubscribe", "cancel", "ad", "sponsored", "disclosure", "gdpr"],
    },
]

DECEPTIVE_PATTERNS = [
    {
        "name": "Comparison Prevention",
        "summary": "Pricing/features structured to prevent meaningful comparison.",
        "avoid": "Use consistent feature names. Provide clear comparison table.",
        "keywords": ["pricing", "plan", "tier", "feature", "compare", "package", "subscription", "table"],
    },
    {
        "name": "Confirmshaming",
        "summary": "Opt-out copy shames users for declining (\"No thanks, I hate saving money\").",
        "avoid": "Write neutral opt-out copy: \"No thanks\" / \"Maybe later\".",
        "keywords": ["opt-out", "decline", "dismiss", "no thanks", "modal", "popup", "offer", "newsletter", "subscription"],
    },
    {
        "name": "Disguised Ads",
        "summary": "Ads styled to look like editorial content or organic results.",
        "avoid": "Label all ads clearly. Distinguish ads from content visually.",
        "keywords": ["ad", "advertisement", "sponsored", "native", "content", "article", "recommendation", "search", "download"],
    },
    {
        "name": "Fake Scarcity",
        "summary": "False \"Only 3 left!\" or \"Low stock\" pressure messages.",
        "avoid": "Only show scarcity when real. Verify inventory. Don't fake it for digital goods.",
        "keywords": ["stock", "availability", "limited", "scarcity", "left", "quantity", "inventory", "seats", "slots"],
    },
    {
        "name": "Fake Social Proof",
        "summary": "Fake reviews, inflated ratings, fabricated activity counters.",
        "avoid": "Use verified reviews only. No fake \"X viewing now\" counters.",
        "keywords": ["review", "rating", "testimonial", "social proof", "viewing", "popular", "users", "trust", "star"],
    },
    {
        "name": "Fake Urgency",
        "summary": "Countdown timers that reset; \"limited time\" offers that never end.",
        "avoid": "Only use timers for real deadlines. If it runs every week, it's the price.",
        "keywords": ["countdown", "timer", "sale", "expires", "deadline", "limited time", "offer", "ends", "hurry", "urgency"],
    },
    {
        "name": "Forced Action",
        "summary": "Users forced to register, share data, or install app before accessing value.",
        "avoid": "Gate content only when necessary. Request permissions in context.",
        "keywords": ["register", "sign up", "login", "app", "install", "download", "permission", "gate", "paywall", "access"],
    },
    {
        "name": "Hard to Cancel",
        "summary": "Easy signup, deliberately frustrating cancellation.",
        "avoid": "Cancel must be as easy as subscribe. Online, ≤3 steps, no phone call required.",
        "keywords": ["cancel", "unsubscribe", "delete", "close account", "subscription", "membership", "plan", "exit"],
    },
    {
        "name": "Hidden Costs",
        "summary": "Fees revealed only at checkout after user has invested time.",
        "avoid": "Show total cost (including fees) on product pages. Estimate upfront.",
        "keywords": ["fee", "cost", "price", "shipping", "tax", "checkout", "total", "charge", "service fee"],
    },
    {
        "name": "Hidden Subscription",
        "summary": "One-time purchase or free trial secretly enrolls users in recurring charge.",
        "avoid": "Recurring charges require explicit informed consent. Show price, cadence, cancel policy.",
        "keywords": ["trial", "free trial", "subscribe", "recurring", "billing", "charge", "monthly", "annual", "enrollment"],
    },
    {
        "name": "Nagging",
        "summary": "Repeated prompts/popups after user has already dismissed them.",
        "avoid": "Respect dismissals. Wait ≥30 days before re-showing. ≤1 interrupt per session.",
        "keywords": ["popup", "modal", "prompt", "notification", "review", "rating", "upgrade", "premium", "dismiss", "remind"],
    },
    {
        "name": "Obstruction",
        "summary": "Barriers placed in path of account deletion, data export, opt-out.",
        "avoid": "GDPR/data flows must be self-service. Test them. Don't hide deletion.",
        "keywords": ["delete", "export", "download", "data", "account", "cancel", "gdpr", "refund", "support", "contact"],
    },
    {
        "name": "Preselection",
        "summary": "Defaults chosen to benefit company, not user (pre-checked marketing, expensive plans).",
        "avoid": "Default to option that serves the user. Don't pre-check marketing consent.",
        "keywords": ["default", "pre-selected", "checked", "checkbox", "plan", "option", "marketing", "consent", "newsletter"],
    },
    {
        "name": "Sneaking",
        "summary": "Items added to cart or agreement without explicit user action.",
        "avoid": "Never add anything to cart without user action. Upsells must be opt-in.",
        "keywords": ["cart", "checkout", "upsell", "add-on", "insurance", "extra", "bundle", "added", "include", "hidden"],
    },
    {
        "name": "Trick Wording",
        "summary": "Double negatives or confusing language cause unintended agreement.",
        "avoid": "Plain language. Affirmative phrasing. No double negatives in consent.",
        "keywords": ["consent", "agree", "terms", "privacy", "opt", "uncheck", "marketing", "share", "third party"],
    },
    {
        "name": "Visual Interference",
        "summary": "Important info hidden via low contrast, tiny text, or visual obscuring.",
        "avoid": "Critical text must meet 4.5:1 contrast. Important terms visible above the fold.",
        "keywords": ["contrast", "text", "small", "fine print", "gray", "hidden", "disclaimer", "terms", "disclosure", "label"],
    },
]


def score(item_keywords, query_tokens):
    return sum(1 for kw in item_keywords if any(kw in token for token in query_tokens))


def check_ethics(query, focus=None, top_n=5):
    query_lower = query.lower()
    query_tokens = query_lower.split()

    results = {
        "query": query,
        "laws": [],
        "humane": [],
        "deceptive": [],
    }

    if focus in (None, "laws"):
        scored = [(score(law["keywords"], query_tokens), law) for law in LAWS_OF_UX]
        scored.sort(key=lambda x: -x[0])
        results["laws"] = [(s, l) for s, l in scored if s > 0][:top_n]
        if not results["laws"]:
            results["laws"] = [(0, l) for l in LAWS_OF_UX[:3]]

    if focus in (None, "humane"):
        scored = [(score(p["keywords"], query_tokens), p) for p in HUMANE_PRINCIPLES]
        scored.sort(key=lambda x: -x[0])
        results["humane"] = [(s, p) for s, p in scored if s > 0][:top_n]
        if not results["humane"]:
            results["humane"] = [(0, p) for p in HUMANE_PRINCIPLES[:3]]

    if focus in (None, "deceptive"):
        scored = [(score(d["keywords"], query_tokens), d) for d in DECEPTIVE_PATTERNS]
        scored.sort(key=lambda x: -x[0])
        results["deceptive"] = [(s, d) for s, d in scored if s > 0][:top_n]
        if not results["deceptive"]:
            results["deceptive"] = [(0, d) for d in DECEPTIVE_PATTERNS[:3]]

    return results


def format_results(results, focus=None):
    lines = []
    lines.append(f"## Ethics & Principles Check")
    lines.append(f"Query: \"{results['query']}\"\n")

    if results["laws"]:
        lines.append("### Laws of UX — Apply These")
        for score_val, law in results["laws"]:
            ref = "references/laws/" + re.sub(r"[^a-z0-9]+", "-", law["name"].lower()).strip("-") + ".md"
            lines.append(f"**{law['name']}** ({ref})")
            lines.append(f"  Summary: {law['summary']}")
            lines.append(f"  Apply: {law['apply']}")
            lines.append(f"  Anti-pattern: {law['anti']}")
            lines.append("")

    if results["humane"]:
        lines.append("### Humane by Design — Implement These")
        for score_val, principle in results["humane"]:
            ref = "references/humane/" + re.sub(r"[^a-z0-9]+", "-", principle["name"].lower()).strip("-") + ".md"
            lines.append(f"**{principle['name']}** ({ref})")
            lines.append(f"  Summary: {principle['summary']}")
            for p in principle["practices"]:
                lines.append(f"  - {p}")
            lines.append("")

    if results["deceptive"]:
        lines.append("### Deceptive Design — Avoid These")
        for score_val, dp in results["deceptive"]:
            ref = "references/deceptive/" + re.sub(r"[^a-z0-9]+", "-", dp["name"].lower()).strip("-") + ".md"
            lines.append(f"**{dp['name']}** ({ref}) — {dp['summary']}")
            lines.append(f"  Instead: {dp['avoid']}")
            lines.append("")

    return "\n".join(lines)


def audit_all():
    lines = []
    lines.append("## Full Ethics Audit Checklist\n")

    lines.append("### Laws of UX — All 30")
    for law in LAWS_OF_UX:
        lines.append(f"- [ ] **{law['name']}**: {law['apply']}")
    lines.append("")

    lines.append("### Humane by Design — All 7 Principles")
    for p in HUMANE_PRINCIPLES:
        lines.append(f"\n**{p['name']}** — {p['summary']}")
        for practice in p["practices"]:
            lines.append(f"  - [ ] {practice}")
    lines.append("")

    lines.append("### Deceptive Design — Avoid All 16 Types")
    for d in DECEPTIVE_PATTERNS:
        lines.append(f"- [ ] No **{d['name']}**: {d['avoid']}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Ethics & principles checker for UI/UX design decisions"
    )
    parser.add_argument("query", nargs="?", default="", help="Component or feature description")
    parser.add_argument("--focus", choices=["laws", "humane", "deceptive"],
                        help="Focus on one framework only")
    parser.add_argument("--top", type=int, default=5,
                        help="Max results per category (default: 5)")
    parser.add_argument("--audit-all", action="store_true",
                        help="Print full checklist for all frameworks")
    args = parser.parse_args()

    if args.audit_all:
        print(audit_all())
        return

    if not args.query:
        parser.print_help()
        sys.exit(1)

    results = check_ethics(args.query, focus=args.focus, top_n=args.top)
    print(format_results(results, focus=args.focus))


if __name__ == "__main__":
    main()

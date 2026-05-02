"""
Compiled detection patterns for the ui-ux-pro-max code auditor.

Each pattern maps a detectable code signature to a specific violation.
Consumed by audit.py — do not import in generate_references.py.

Fields:
  id             — unique slug
  category       — "accessibility" | "humane" | "deceptive" | "laws"
  name           — the law/principle/pattern violated
  severity       — "critical" | "high" | "medium"
  filetypes      — file extensions this applies to (without dot)
  pattern        — regex string (compiled case-insensitive)
  message        — what the violation means (one sentence)
  fix            — one-line remediation
  reference      — relative path from skill root to the reference file
  requires_absent — (optional) if this string appears anywhere in the file, suppress the flag
                    used for context-sensitive checks like "animation without reduced-motion"
"""

PATTERNS = [

    # ═══════════════════════════════════════════════════════════════════════════
    # CRITICAL — Legal risk, hard blocking accessibility, or confirmed deception
    # ═══════════════════════════════════════════════════════════════════════════

    {
        "id": "viewport-no-scale",
        "category": "accessibility",
        "name": "Inclusive",
        "severity": "critical",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"user-scalable\s*=\s*[\"']?\s*no",
        "message": "Viewport disables user zoom — violates WCAG 1.4.4; prohibited under EU Accessibility Act 2025 and Apple App Store review",
        "fix": "Remove user-scalable=no from <meta name='viewport'>",
        "reference": "references/humane/inclusive.md",
    },
    {
        "id": "preselected-checkbox",
        "category": "deceptive",
        "name": "Preselection",
        "severity": "critical",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"<input[^>]+type\s*=\s*[\"']checkbox[\"'][^>]*\bchecked(?!\s*=\s*\{false\}|\s*=\s*\"false\"|\s*=\s*'false')",
        "message": "Pre-checked checkbox — GDPR requires unchecked consent by default; FTC Act Section 5 considers this deceptive",
        "fix": "Remove 'checked' / 'defaultChecked'; require explicit user opt-in",
        "reference": "references/deceptive/preselection.md",
    },
    {
        "id": "preselected-checkbox-attr-first",
        "category": "deceptive",
        "name": "Preselection",
        "severity": "critical",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"<input[^>]+\bchecked(?!\s*=\s*\{false\}|\s*=\s*\"false\"|\s*=\s*'false')[^>]*type\s*=\s*[\"']checkbox[\"']",
        "message": "Pre-checked checkbox — GDPR requires unchecked consent by default; FTC Act Section 5 considers this deceptive",
        "fix": "Remove 'checked' / 'defaultChecked'; require explicit user opt-in",
        "reference": "references/deceptive/preselection.md",
    },

    # ═══════════════════════════════════════════════════════════════════════════
    # HIGH — Accessibility violations, strong humane design violations
    # ═══════════════════════════════════════════════════════════════════════════

    {
        "id": "empty-alt-text",
        "category": "accessibility",
        "name": "Inclusive",
        "severity": "high",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"<img\b[^>]+\balt\s*=\s*[\"']\s*[\"']",
        "message": "Empty alt='' marks image as decorative — if image conveys meaning, add descriptive alt text (WCAG 1.1.1)",
        "fix": "Add descriptive alt text; only use alt='' for purely decorative images with role='presentation'",
        "reference": "references/humane/inclusive.md",
    },
    {
        "id": "div-onclick-no-role",
        "category": "accessibility",
        "name": "Inclusive",
        "severity": "high",
        "filetypes": ["jsx", "tsx", "vue", "svelte"],
        "pattern": r"<(?:div|span)\b[^>]*\bonClick\b[^>]*>",
        "message": "onClick on <div>/<span> — keyboard users and screen readers cannot activate it without role='button' + tabIndex",
        "fix": "Add role='button' tabIndex={0} onKeyDown={handler}, or replace with <button>",
        "reference": "references/humane/inclusive.md",
    },
    {
        "id": "video-autoplay-attr",
        "category": "humane",
        "name": "Finite",
        "severity": "high",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"<video\b[^>]*\bautoplay\b",
        "message": "Video autoplay without user intent — violates Humane Finite principle; also problematic for vestibular disorder users",
        "fix": "Remove autoplay; require user click to play; use a 10-second countdown-to-next if advancing automatically",
        "reference": "references/humane/finite.md",
    },
    {
        "id": "autoplay-true-js",
        "category": "humane",
        "name": "Finite",
        "severity": "high",
        "filetypes": ["js", "ts", "jsx", "tsx", "vue"],
        "pattern": r"\bautoplay\s*:\s*true\b",
        "message": "autoplay: true in config — auto-advances content without user intent (Finite principle violation)",
        "fix": "Default autoplay: false; offer opt-in or countdown-to-cancel",
        "reference": "references/humane/finite.md",
    },
    {
        "id": "animation-no-reduced-motion",
        "category": "accessibility",
        "name": "Inclusive",
        "severity": "high",
        "filetypes": ["css"],
        "pattern": r"^\s*animation\s*:",
        "message": "CSS animation without prefers-reduced-motion guard in this file — may trigger vestibular disorders",
        "fix": "Add @media (prefers-reduced-motion: reduce) { * { animation-duration: 0.01ms !important; } }",
        "reference": "references/humane/inclusive.md",
        "requires_absent": "prefers-reduced-motion",
    },
    {
        "id": "small-touch-target-tailwind",
        "category": "laws",
        "name": "Fitts's Law",
        "severity": "high",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"class(?:Name)?\s*=\s*[\"'][^\"']*\b(?:w-6|w-7|h-6|h-7|p-0\.5|p-1)\b[^\"']*[\"']",
        "message": "Likely touch target under 44px (w-6=24px, w-7=28px) — below WCAG 2.5.5 and Apple HIG minimum",
        "fix": "Icon buttons: min p-3 padding or w-11 h-11 (44px). Use padding to extend hit area beyond visual bounds",
        "reference": "references/laws/fitts-s-law.md",
    },
    {
        "id": "intersection-observer-auto-load",
        "category": "humane",
        "name": "Finite",
        "severity": "high",
        "filetypes": ["js", "ts", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"\bnew IntersectionObserver\b",
        "message": "IntersectionObserver — verify this is NOT auto-loading content without user action (infinite scroll violation)",
        "fix": "If used for pagination: replace auto-load with explicit 'Load more' button; show 'You're all caught up ✓' when empty",
        "reference": "references/humane/finite.md",
    },
    {
        "id": "confirmshaming",
        "category": "deceptive",
        "name": "Confirmshaming",
        "severity": "high",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte", "js", "ts"],
        "pattern": r"(?i)(?:no[,\s]+thanks[,\s]+i[^\"'<\n]{0,50}(?:hate|don.t want|miss out|never|stay (?:ignorant|poor|behind|stuck|unhealthy)))|(?:i.ll remain ignorant|i don.t want to save)",
        "message": "Confirmshaming — opt-out copy is shame-framed. Norwegian Consumer Authority (2021) ruled this unlawful",
        "fix": "Replace with neutral: 'No thanks', 'Maybe later', 'Decline'. Value prop goes in accept copy, not shame in decline copy",
        "reference": "references/deceptive/confirmshaming.md",
    },
    {
        "id": "input-no-label",
        "category": "accessibility",
        "name": "Inclusive",
        "severity": "high",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"<input\b(?![^>]*aria-label)[^>]*>(?!\s*</label>)",
        "message": "Input may lack an associated label — screen readers cannot identify unlabeled inputs (WCAG 1.3.1)",
        "fix": "Add <label for='id'> or aria-label attribute to every input",
        "reference": "references/humane/inclusive.md",
    },

    # ═══════════════════════════════════════════════════════════════════════════
    # MEDIUM — Design smell, compliance risk, contextual issues
    # ═══════════════════════════════════════════════════════════════════════════

    {
        "id": "dismissed-no-expiry",
        "category": "humane",
        "name": "Respectful",
        "severity": "medium",
        "filetypes": ["js", "ts", "jsx", "tsx"],
        "pattern": r"localStorage\.setItem\s*\([^)]*dismiss",
        "message": "localStorage dismissal stored without expiry — prompt will reappear every session (Nagging pattern)",
        "fix": "Store { value: true, expiry: Date.now() + 30*24*60*60*1000 }; check expiry before showing prompt",
        "reference": "references/humane/respectful.md",
    },
    {
        "id": "privacy-public-default",
        "category": "humane",
        "name": "Resilient",
        "severity": "medium",
        "filetypes": ["js", "ts", "jsx", "tsx"],
        "pattern": r"(?:visibility|privacy|profileVisibility|showInSearch|discoverable)\s*:\s*[\"'](?:public|everyone|all)[\"']",
        "message": "Privacy default is public — GDPR Art. 25 requires most restrictive default for new accounts",
        "fix": "profileVisibility: 'private', showInSearch: false, allowMessagesFrom: 'following'",
        "reference": "references/humane/resilient.md",
    },
    {
        "id": "notifications-all-on",
        "category": "humane",
        "name": "Respectful",
        "severity": "medium",
        "filetypes": ["js", "ts", "jsx", "tsx"],
        "pattern": r"(?:push|email|sms|marketing|newsletter)\w*\s*:\s*\{[^}]{0,60}(?:enabled|active)\s*:\s*true",
        "message": "Notification defaults are ON — GDPR requires opt-in for marketing; opt-out rate >20% in first week means defaults too aggressive",
        "fix": "Default social/marketing notifications to false; only security_alerts and purchase_confirmations default to true",
        "reference": "references/humane/respectful.md",
    },
    {
        "id": "free-trial-cta",
        "category": "deceptive",
        "name": "Hidden Subscription",
        "severity": "medium",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"(?i)(?:start.{0,15}free|free.{0,15}trial|try.{0,20}free|get.{0,15}started.{0,15}free)",
        "message": "Free trial CTA — verify subscription price, billing cycle, and cancellation link appear ABOVE this CTA (not in footnote)",
        "fix": "Show 'Free for 14 days, then $X/month. Cancel anytime at [link]' before the CTA button",
        "reference": "references/deceptive/hidden-subscription.md",
    },
    {
        "id": "countdown-timer",
        "category": "deceptive",
        "name": "Fake Urgency",
        "severity": "medium",
        "filetypes": ["js", "ts", "jsx", "tsx", "html"],
        "pattern": r"\b(?:countdown|timeLeft|expiresAt|saleEnds|offerEnds|dealEnds)\b",
        "message": "Countdown timer — verify deadline is genuine and non-renewable (not reset on page load/daily). Fake urgency is illegal in UK, EU",
        "fix": "Validate expiry server-side; never reset timer on refresh; only use for genuinely limited-time offers",
        "reference": "references/deceptive/fake-urgency.md",
    },
    {
        "id": "cancel-requires-phone",
        "category": "deceptive",
        "name": "Hard to Cancel",
        "severity": "medium",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"(?i)(?:call\s+(?:us\s+)?to\s+cancel|cancel.*call.*\d{3}|phone.*cancel|cancel.*phone)",
        "message": "Phone required to cancel — FTC 'click-to-cancel' rule (2024) requires self-service online cancellation",
        "fix": "Provide online self-service cancellation in account settings, ≤3 steps",
        "reference": "references/deceptive/hard-to-cancel.md",
    },
    {
        "id": "low-contrast-gray-css",
        "category": "accessibility",
        "name": "Inclusive",
        "severity": "medium",
        "filetypes": ["css", "html", "jsx", "tsx", "vue"],
        "pattern": r"(?:^|;|\s)color\s*:\s*#(?:aaa|bbb|ccc|999|888|aaaaaa|bbbbbb|cccccc|999999|888888)\b",
        "message": "Light gray text likely fails WCAG 4.5:1 contrast against white backgrounds",
        "fix": "Use #6B7280 (gray-500) minimum for secondary text on white; #374151 (gray-700) for body",
        "reference": "references/humane/inclusive.md",
    },
    {
        "id": "low-contrast-tailwind",
        "category": "accessibility",
        "name": "Inclusive",
        "severity": "medium",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"class(?:Name)?\s*=\s*[\"'][^\"']*\btext-(?:gray|slate|zinc|neutral)-[123]00\b[^\"']*[\"']",
        "message": "text-*-100/200/300 likely fails 4.5:1 contrast on white — WCAG 1.4.3",
        "fix": "Use text-*-600 minimum for body text on white; text-*-500 for secondary/muted",
        "reference": "references/humane/inclusive.md",
    },
    {
        "id": "fake-scarcity-digital",
        "category": "deceptive",
        "name": "Fake Scarcity",
        "severity": "medium",
        "filetypes": ["html", "jsx", "tsx", "vue", "svelte"],
        "pattern": r"(?i)only\s+\d+\s+(?:left|remaining|available|spots?)\b",
        "message": "Scarcity claim — verify this reflects actual inventory. Fake scarcity is FTC Act Section 5 violation",
        "fix": "Only show low-stock messaging when inventory is genuinely limited; never apply to digital goods",
        "reference": "references/deceptive/fake-scarcity.md",
    },
    {
        "id": "delete-deactivate-mismatch",
        "category": "humane",
        "name": "Transparent",
        "severity": "medium",
        "filetypes": ["js", "ts"],
        "pattern": r"(?i)(?:deactivat|isActive\s*=\s*false|active\s*:\s*false|status\s*=\s*[\"']inactive)",
        "message": "Account deactivation instead of deletion — if this is triggered by a 'delete account' flow, it violates GDPR Art. 17",
        "fix": "DELETE endpoint must permanently remove user data; schedule backup purge within 30 days (GDPR)",
        "reference": "references/humane/transparent.md",
    },
    {
        "id": "hidden-costs-fee",
        "category": "deceptive",
        "name": "Hidden Costs",
        "severity": "medium",
        "filetypes": ["js", "ts", "jsx", "tsx"],
        "pattern": r"(?i)(?:serviceFee|convenienceFee|processingFee|bookingFee|resortFee)\s*[=:]",
        "message": "Fee variable in checkout — verify this fee is visible on product/listing pages, not revealed only at final checkout step",
        "fix": "Show total-including-fees on listing pages; no mandatory fees added on final checkout screen only",
        "reference": "references/deceptive/hidden-costs.md",
    },
    {
        "id": "obstruction-data-export",
        "category": "humane",
        "name": "Transparent",
        "severity": "medium",
        "filetypes": ["js", "ts"],
        "pattern": r"(?i)(?:exportData|dataExport|downloadData|gdprExport)\s*(?:=|:|\()",
        "message": "Data export endpoint — verify output is a human-readable format (CSV/JSON with docs), not a binary blob",
        "fix": "Data export must be self-service, documented format; GDPR Art. 20 requires machine-readable portability",
        "reference": "references/humane/transparent.md",
    },
]

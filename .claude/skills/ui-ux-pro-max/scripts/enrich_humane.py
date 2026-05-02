"""
Enrichment data for Humane by Design reference files.
Keyed by principle name (exact match).

Each entry adds:
  code_flags   — specific code patterns / review flags
  regulatory   — relevant laws, standards, enforcement notes
  code_example — compliant implementation snippet
  metrics      — how to measure compliance
"""

ENRICHMENT = {
    "Empowering": {
        "code_flags": [
            "Hardcoded algorithm with no user-facing controls or explanation",
            "Privacy settings buried at: Settings > Account > Advanced > Privacy",
            "Notifications all defaulting to `enabled: true` in config",
            "AI recommendation engine with no `whyAmISeeingThis` endpoint",
            "Usage analytics collected but never surfaced to the user",
            "`localStorage` storing behavioral data with no expiry or deletion path",
        ],
        "regulatory": (
            "GDPR Art. 22: automated decision-making affecting users must be explainable. "
            "CCPA (California): users must be able to opt out of sale of personal info. "
            "EU AI Act (2024): high-risk AI systems require human oversight mechanisms. "
            "Apple App Store: apps must not degrade user experience if permissions denied."
        ),
        "code_example": """\
<!-- Recommendation with visible explanation and control -->
<article class="relative">
  <div class="absolute top-3 right-3">
    <button
      aria-label="Why am I seeing this?"
      class="text-xs text-slate-400 hover:text-slate-600 underline"
      onClick={() => showRecommendationReason(item.id)}
    >
      Why this?
    </button>
  </div>
  <ItemCard item={item} />
</article>

<!-- Usage transparency widget in settings -->
<section class="p-4 border rounded-lg">
  <h3 class="font-medium mb-2">Your usage this week</h3>
  <p class="text-2xl font-bold">{weeklyMinutes} min</p>
  <p class="text-sm text-slate-500">↑ 12% from last week</p>
  <button class="text-sm text-indigo-600 mt-2">Set daily limit</button>
</section>""",
        "metrics": (
            "% of users who have accessed privacy settings (>10% = discoverable). "
            "Support tickets containing 'why am I seeing' or 'how do I turn off' (goal: trending down). "
            "Opt-out completion rate for data collection (if high, controls are working)."
        ),
    },

    "Finite": {
        "code_flags": [
            "`IntersectionObserver` triggering `fetchNextPage()` with no user confirmation",
            "`autoplay: true` on any video element without a visible, functional off switch",
            "Feed component with no end state or 'caught up' message",
            "Auto-playing the next episode/video after 0 seconds (no countdown to cancel)",
            "Infinite scroll re-fetching older content after new content runs out",
            "No `prefers-reduced-motion` check on auto-advancing content",
        ],
        "regulatory": (
            "UK Online Safety Act (2023): platforms must mitigate harmful design including addictive features for children. "
            "EU Digital Services Act (2022): very large platforms must assess systemic risks from addictive design. "
            "California Age-Appropriate Design Code (2022): prohibits design features that encourage children to overshare or extend time online. "
            "French law LCEN: certain dark patterns in digital interfaces are prohibited."
        ),
        "code_example": """\
// Load more — user controls pagination
const Feed = () => {
  const [page, setPage] = useState(1);
  const { data, hasMore } = useFeed(page);

  return (
    <>
      {data.map(item => <FeedItem key={item.id} {...item} />)}

      {hasMore ? (
        <div class="text-center py-8">
          <button onClick={() => setPage(p => p + 1)} class="btn-secondary">
            Load more
          </button>
        </div>
      ) : (
        <div class="text-center py-8 text-slate-400 text-sm">
          You're all caught up ✓
        </div>
      )}
    </>
  );
};

// Video autoplay: opt-in, countdown to cancel
const VideoPlayer = ({ src, nextVideo }) => {
  const [countdown, setCountdown] = useState(null);
  const handleEnd = () => setCountdown(10); // 10s to cancel

  return (
    <>
      <video src={src} onEnded={handleEnd} controls />
      {countdown !== null && (
        <div class="bg-black/80 text-white p-4 rounded-lg">
          <p>Next video in {countdown}s</p>
          <button onClick={() => setCountdown(null)}>Cancel</button>
        </div>
      )}
    </>
  );
};""",
        "metrics": (
            "Average session length (if goal is finite engagement: should stabilize, not grow indefinitely). "
            "% of users who reach 'all caught up' state (measures finite design is working). "
            "Autoplay cancellation rate (if >30%, users don't want autoplay — disable by default)."
        ),
    },

    "Inclusive": {
        "code_flags": [
            "`<meta name='viewport' content='width=device-width, user-scalable=no'>`",
            "`animation: spin 1s linear infinite` with no `prefers-reduced-motion` media query",
            "`<img src='...' alt=''>` on non-decorative images (empty alt = decorative = wrong)",
            "`color: #aaa` or any gray text on white background (likely fails 4.5:1 contrast)",
            "`onClick` handler on `<div>` without `role='button'` and `tabIndex='0'`",
            "`<input type='checkbox'>` with no associated `<label>`",
            "Touch targets smaller than 44px: `class='w-8 h-8'` (32px)",
            "`position: fixed` overlay with no focus trap (keyboard users get stranded)",
        ],
        "regulatory": (
            "WCAG 2.1 AA: legal requirement in EU (EN 301 549), UK (Equality Act), US (ADA/Section 508). "
            "WCAG 2.5.5 Target Size: AAA (44×44px). WCAG 2.5.8: AA in WCAG 2.2 (24×24px minimum). "
            "Apple App Store: accessibility features must not be disabled or degraded. "
            "EU Accessibility Act (2025): mandatory for many digital products sold in EU."
        ),
        "code_example": """\
/* prefers-reduced-motion: disable all transitions and animations */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

<!-- Accessible checkbox with visible label -->
<label class="flex items-center gap-2 cursor-pointer">
  <input
    type="checkbox"
    id="terms"
    class="w-4 h-4 rounded border-slate-300 text-indigo-600
           focus:ring-2 focus:ring-indigo-500"
  />
  <span class="text-sm text-slate-700">I agree to the terms</span>
</label>

<!-- Focus trap in modal -->
<dialog ref={dialogRef} onKeyDown={trapFocus}>
  {/* all focusable children contained */}
</dialog>""",
        "metrics": (
            "axe DevTools automated scan: 0 critical violations. "
            "Lighthouse Accessibility score: ≥90. "
            "Manual screen reader test: VoiceOver (Mac/iOS) and NVDA (Windows) — complete primary task. "
            "Keyboard-only navigation: tab through entire flow without mouse."
        ),
    },

    "Intentional": {
        "code_flags": [
            "DELETE/destroy endpoint called immediately on button click, no confirmation",
            "`<input type='checkbox' checked>` for marketing subscription at account creation",
            "Trial enrollment with `autoEnroll: true` and no pre-trial disclosure",
            "Cancel button with `aria-label` containing 'dismiss' on a destructive confirmation dialog",
            "Subscription upgrade with no visible billing cycle or next charge date",
            "`window.location = '/subscribe'` triggered without user gesture",
            "Pre-selected upsell at checkout with no way to deselect without reading fine print",
        ],
        "regulatory": (
            "FTC Act Section 5: unfair or deceptive acts (pre-checked boxes, buried terms). "
            "EU Consumer Rights Directive (2011/83/EU): requires explicit consent for additional charges. "
            "Restore Online Shoppers' Confidence Act (ROSCA, US): prohibits negative-option marketing without explicit consent. "
            "GDPR: consent must be freely given, specific, informed, and unambiguous — pre-ticked boxes invalid."
        ),
        "code_example": """\
// Confirmation dialog for destructive actions
const DeleteButton = ({ onDelete }) => {
  const [confirming, setConfirming] = useState(false);

  if (confirming) return (
    <div class="p-4 border border-red-200 bg-red-50 rounded-lg">
      <p class="text-sm font-medium text-red-900 mb-3">
        Delete this project? This cannot be undone.
      </p>
      <div class="flex gap-2">
        <button onClick={() => setConfirming(false)} class="btn-secondary text-sm">
          Cancel
        </button>
        <button onClick={onDelete} class="btn-danger text-sm">
          Yes, delete
        </button>
      </div>
    </div>
  );

  return (
    <button onClick={() => setConfirming(true)} class="text-sm text-red-600 hover:text-red-700">
      Delete project
    </button>
  );
};

<!-- Trial sign-up: terms before payment, not after -->
<div class="bg-amber-50 border border-amber-200 rounded-lg p-4 mb-4 text-sm">
  <p class="font-medium text-amber-900">Free for 14 days, then $12/month</p>
  <p class="text-amber-700 mt-1">
    Cancel anytime before {trialEndDate} to avoid charges.
    <a href="/cancel" class="underline ml-1">How to cancel</a>
  </p>
</div>""",
        "metrics": (
            "Chargeback rate: <0.5% of transactions (industry baseline; higher = hidden subscription issues). "
            "Pre-checked box conversion vs opt-in conversion quality (opt-in users have lower churn). "
            "Support tickets containing 'I didn't know I was subscribing' (goal: zero)."
        ),
    },

    "Resilient": {
        "code_flags": [
            "New user default: `privacy: 'public'` or `discoverable: true`",
            "No block/mute functionality in any user-to-user interaction feature",
            "Report button absent or hidden 3+ levels deep in UI",
            "Location permission requested at app launch with no contextual justification",
            "Contacts permission requested for features that don't require it",
            "`isVerified: user.email === adminEmail` (fragile privilege check)",
            "User profile public by default with full name, location, and photo exposed",
        ],
        "regulatory": (
            "Children's Online Privacy Protection Act (COPPA, US): strict consent for users under 13. "
            "UK Children's Code (Age Appropriate Design Code, 2021): privacy by default for children. "
            "GDPR Art. 25: data protection by design and by default — most restrictive default required. "
            "EU Digital Services Act: transparent reporting on content moderation; accessible reporting mechanisms."
        ),
        "code_example": """\
// Privacy defaults: most restrictive for new accounts
const defaultUserSettings = {
  profileVisibility: 'private',        // NOT 'public'
  allowMessagesFrom: 'following',      // NOT 'everyone'
  showInSearch: false,                 // NOT true
  locationSharing: false,
  dataAnalytics: false,
};

// Block/mute always accessible from user context menu
<DropdownMenu>
  <DropdownItem onClick={() => follow(user.id)}>Follow</DropdownItem>
  <DropdownItem onClick={() => mute(user.id)}>Mute</DropdownItem>
  <DropdownItem onClick={() => block(user.id)} class="text-red-600">
    Block
  </DropdownItem>
  <DropdownItem onClick={() => report(user.id)} class="text-red-600">
    Report
  </DropdownItem>
</DropdownMenu>""",
        "metrics": (
            "Report flow completion rate (if low, flow is too complex). "
            "Time from report to first action taken (goal: <24h for serious violations). "
            "% of new users who change default privacy settings within 7 days (if >40%, defaults are wrong). "
            "Permission request accept rate (if <30% for non-essential permission, remove or reframe)."
        ),
    },

    "Respectful": {
        "code_flags": [
            "Notification config: `pushEnabled: true, emailEnabled: true` as defaults",
            "All notification types under single 'Notifications: ON/OFF' toggle (no granularity)",
            "Re-engagement email subject: 'We miss you!' or 'Are you still there?' (guilt framing)",
            "Email notification that says 'You have a new message' without the message content",
            "Prompt dismissed via `localStorage.setItem('dismissed', true)` but no expiry date",
            "Marketing email sent at UTC midnight (hits users at arbitrary local times)",
            "Push notification for 'Someone viewed your profile' (low urgency, high interruption)",
        ],
        "regulatory": (
            "CAN-SPAM Act (US): commercial email must have one-click unsubscribe, honored within 10 days. "
            "CASL (Canada): express or implied consent required before sending commercial messages. "
            "GDPR: marketing emails require explicit opt-in (soft opt-in exception narrow). "
            "EU ePrivacy Directive: electronic marketing requires prior consent."
        ),
        "code_example": """\
// Granular notification defaults — most OFF, critical ON
const defaultNotifications = {
  // Critical — on by default
  security_alerts: { push: true, email: true },
  purchase_confirmations: { push: true, email: true },
  // Social — off by default, user opts in
  new_follower: { push: false, email: false },
  likes: { push: false, email: false },
  // Marketing — always off by default
  product_updates: { push: false, email: false },
  newsletters: { push: false, email: false },
};

// Respect dismissals — 30-day expiry
const dismiss = (key) => {
  const expiry = Date.now() + 30 * 24 * 60 * 60 * 1000; // 30 days
  localStorage.setItem(`dismissed_${key}`, JSON.stringify({ expiry }));
};
const isDismissed = (key) => {
  const stored = JSON.parse(localStorage.getItem(`dismissed_${key}`) ?? 'null');
  return stored && stored.expiry > Date.now();
};""",
        "metrics": (
            "Email unsubscribe rate per campaign (>0.5% = content not meeting expectations). "
            "Push notification opt-out rate (if >20% opt out in first week, defaults too aggressive). "
            "App notification permission grant rate (iOS: <50% grant = prompting too early or too broadly). "
            "Support tickets about 'too many emails/notifications' (goal: trending to zero)."
        ),
    },

    "Transparent": {
        "code_flags": [
            "Account deletion route: `DELETE /api/user` returns 200 but only deactivates (doesn't delete)",
            "Privacy policy link only in footer, 8px gray text",
            "Cookie consent: Accept button styled as `.btn-primary`, Reject styled as plain text link",
            "ToS changes: version bump with no diff or changelog shown to existing users",
            "Subscription cancel flow: 4+ screens, last screen has 'Are you sure?' with no confirm option",
            "Ad unit with class `sponsored-content` but no visible 'Sponsored' label in the UI",
            "Data export: `GET /export` returns a 500 MB unexplained binary blob",
        ],
        "regulatory": (
            "GDPR Art. 17: right to erasure — must be complete, verifiable, within 30 days. "
            "GDPR Art. 13/14: data collection must be disclosed at point of collection. "
            "CCPA: must disclose data categories collected; right to deletion; right to know. "
            "FTC Act: deceptive practices include burying material terms. "
            "EU Dark Patterns Regulation (DSA Art. 25): prohibits interfaces that deceive or manipulate users. "
            "UK Competition and Markets Authority: guidance on subscription traps and cancellation friction."
        ),
        "code_example": """\
// Account deletion: actual deletion, not deactivation
router.delete('/api/user/:id', authenticate, async (req, res) => {
  await db.user.delete({ where: { id: req.params.id } });
  await db.session.deleteMany({ where: { userId: req.params.id } });
  await auditLog.record('user_deleted', req.params.id);
  // schedule data purge from backups within 30 days (GDPR)
  await backupPurgeQueue.add({ userId: req.params.id, purgeAfter: '30d' });
  res.json({ deleted: true, purgeDate: addDays(new Date(), 30) });
});

<!-- Cookie consent: balanced affordance -->
<div class="fixed bottom-4 left-4 right-4 bg-white border border-slate-200
            rounded-xl shadow-lg p-4 max-w-lg mx-auto">
  <p class="text-sm text-slate-700 mb-4">
    We use cookies to improve your experience.
    <a href="/privacy" class="underline text-indigo-600">Learn more</a>
  </p>
  <div class="flex gap-2">
    {/* Both buttons same visual weight */}
    <button class="btn-secondary flex-1 text-sm">Decline</button>
    <button class="btn-primary flex-1 text-sm">Accept</button>
  </div>
</div>""",
        "metrics": (
            "Deletion request completion rate (must be 100% — partial deletion = GDPR violation). "
            "Time to account deletion (must be ≤30 days per GDPR). "
            "Unsubscribe click-to-done steps (target: 1 click, max: 2). "
            "Support tickets about 'can't cancel', 'still being charged' (goal: zero). "
            "Cookie consent: accept vs decline ratio (if <5% decline, reject button may not be functional)."
        ),
    },
}

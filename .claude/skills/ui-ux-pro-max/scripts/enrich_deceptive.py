"""
Enrichment data for Deceptive Design reference files.
Keyed by pattern name (exact match).

Each entry adds:
  detection    — code review / audit flags
  regulatory   — relevant enforcement, fines, legal risk
  compliant    — compliant implementation snippet
  known_cases  — public enforcement actions or notable examples
"""

ENRICHMENT = {
    "Comparison Prevention": {
        "detection": [
            "Pricing page uses different feature names per tier for same underlying capability",
            "No side-by-side comparison table — each plan on a separate page",
            "Features listed as checkmarks with no detail on what the feature actually does",
            "Competitor comparison page uses cherry-picked metrics or outdated competitor data",
            "Plan features change after signup without clear notification",
        ],
        "regulatory": (
            "EU Omnibus Directive (2021/771): requires price transparency and prevents misleading commercial practices. "
            "FTC Act Section 5: deceptive pricing presentation. "
            "UK Consumer Protection from Unfair Trading Regulations 2008: misleading commercial practices."
        ),
        "compliant": """\
<!-- Consistent feature names across all tiers -->
<table class="w-full border-collapse">
  <thead>
    <tr>
      <th class="text-left py-3 pr-4 text-sm font-medium text-slate-600">Feature</th>
      <th class="text-center py-3 px-4 text-sm font-medium">Starter</th>
      <th class="text-center py-3 px-4 text-sm font-medium text-indigo-700 bg-indigo-50 rounded-t-lg">Pro</th>
      <th class="text-center py-3 px-4 text-sm font-medium">Enterprise</th>
    </tr>
  </thead>
  <tbody>
    {features.map(f => (
      <tr key={f.id} class="border-t border-slate-100">
        <td class="py-3 pr-4 text-sm text-slate-700">
          {f.name}
          {f.tooltip && <InfoTooltip text={f.tooltip} />}
        </td>
        {tiers.map(tier => (
          <td key={tier} class="text-center py-3 px-4 text-sm">
            {f[tier] === true ? <CheckIcon class="w-4 h-4 text-green-600 mx-auto" />
             : f[tier] === false ? <MinusIcon class="w-4 h-4 text-slate-300 mx-auto" />
             : <span class="text-slate-700">{f[tier]}</span>}
          </td>
        ))}
      </tr>
    ))}
  </tbody>
</table>""",
        "known_cases": (
            "Airlines (general): European regulators have repeatedly cited airline pricing pages for "
            "preventing fair comparison via add-on structuring. "
            "UK CMA (2021): hotel booking sites ordered to simplify pricing display after comparison prevention findings."
        ),
    },

    "Confirmshaming": {
        "detection": [
            "Dismiss button copy contains words like 'hate', 'ignore', 'miss out', 'stay ignorant'",
            "Opt-out copy is longer or more negative than opt-in copy",
            "A/B test using shame-framed dismiss vs neutral dismiss (itself manipulative if shame wins)",
            "Popup dismiss button requires reading a shame statement to find 'No thanks'",
        ],
        "regulatory": (
            "EU Dark Patterns regulation (DSA Art. 25, 2022): prohibits manipulative practices. "
            "Norwegian Consumer Authority (2021): ruled confirmshaming by several companies unlawful. "
            "FTC: patterns that exploit emotional vulnerability can constitute unfair practices under FTC Act."
        ),
        "compliant": """\
<!-- Neutral opt-out copy — no editorializing -->
<div class="fixed inset-0 bg-black/50 flex items-center justify-center p-4 z-50">
  <div class="bg-white rounded-xl p-6 max-w-sm w-full">
    <h2 class="font-semibold text-lg mb-2">Get 20% off your first order</h2>
    <p class="text-sm text-slate-600 mb-6">
      Join 50,000 subscribers for weekly deals and early access.
    </p>
    <div class="space-y-2">
      <button class="btn-primary w-full">Subscribe and save</button>
      {/* Neutral: doesn't shame the choice */}
      <button
        onClick={dismiss}
        class="w-full text-center text-sm text-slate-500 hover:text-slate-700 py-2"
      >
        No thanks
      </button>
    </div>
  </div>
</div>""",
        "known_cases": (
            "Multiple fashion retailers (EU): Norwegian Consumer Authority Netthandel investigations (2022) "
            "found confirmshaming unlawful in several major e-commerce sites. "
            "Dark Patterns Tip Line (Princeton/Chicago): confirmshaming documented in 14.7% of 53,000 shopping sites studied."
        ),
    },

    "Disguised Ads": {
        "detection": [
            "Ad unit lacks visible 'Ad', 'Sponsored', or 'Promoted' label in ≥12px text",
            "'Recommended' or 'Related' sections contain paid placements without disclosure",
            "Download buttons styled identically to organic content CTAs",
            "Native ad CSS class is `article-card` not `sponsored-card` (hides intent in markup)",
            "Ad label color contrast vs background <3:1 (visually invisible)",
        ],
        "regulatory": (
            "FTC Endorsement Guides (16 CFR Part 255): material connections must be clearly disclosed. "
            "FTC Native Advertising Guide (2015): sponsored content must be labeled clearly and conspicuously. "
            "UK ASA CAP Code: ads must be obviously identifiable. "
            "EU DSA Art. 26: platforms must label all ads in real-time with who paid and why targeted."
        ),
        "compliant": """\
<!-- Ad clearly labeled with consistent visual treatment -->
<article class="border border-slate-200 rounded-xl overflow-hidden">
  {/* Label is first, prominent, not hidden */}
  <div class="bg-amber-50 border-b border-amber-100 px-4 py-1.5">
    <span class="text-xs font-medium text-amber-700 uppercase tracking-wide">
      Sponsored
    </span>
  </div>
  <div class="p-4">
    <h3 class="font-medium text-slate-900">{ad.headline}</h3>
    <p class="text-sm text-slate-600 mt-1">{ad.description}</p>
    <a href={ad.url} class="text-sm text-indigo-600 mt-3 block hover:underline">
      {ad.cta} →
    </a>
  </div>
</article>""",
        "known_cases": (
            "FTC v. Lord & Taylor (2016): paid posts on Instagram without disclosure — consent order. "
            "Google (EU): DSA compliance audits ongoing for ad labeling adequacy. "
            "Multiple app stores: Apple and Google have removed apps with misleading download buttons that were ads."
        ),
    },

    "Fake Scarcity": {
        "detection": [
            "Scarcity message hardcoded in HTML/template, not driven by real inventory data",
            "'Only X left' counter doesn't decrement when items are purchased",
            "Scarcity applies to digital goods (fonts, software, licenses) — genuinely unlimited",
            "Low-stock message reappears at the same threshold every page load",
            "Counter in JS that counts down regardless of actual stock level",
        ],
        "regulatory": (
            "EU Omnibus Directive (2021/771): prohibits fake limited supply claims. "
            "UK Consumer Protection from Unfair Trading Regulations 2008: false urgency is a misleading commercial practice. "
            "FTC Act Section 5: false scarcity claims are deceptive. "
            "ACCC (Australia): took action against multiple travel sites for false availability claims."
        ),
        "compliant": """\
// Only show scarcity when inventory is genuinely low — server-verified
const ProductCard = ({ productId }) => {
  const { stock } = useInventory(productId); // real-time from server

  return (
    <div>
      {/* Only rendered when stock is actually low (server-confirmed) */}
      {stock !== null && stock <= 5 && stock > 0 && (
        <p class="text-sm text-orange-600 font-medium mb-2">
          Only {stock} left in stock
        </p>
      )}
      {stock === 0 && (
        <p class="text-sm text-red-600 font-medium mb-2">Out of stock</p>
      )}
      <button disabled={stock === 0} class="btn-primary w-full">
        {stock === 0 ? 'Out of stock' : 'Add to cart'}
      </button>
    </div>
  );
};""",
        "known_cases": (
            "ACCC v. Trivago (2020): AU$44.7M penalty for false price representations including availability claims. "
            "UK CMA (2019): hotel booking sites including Booking.com and Expedia warned about fake scarcity messages. "
            "EU enforcement: multiple travel platforms fined under consumer protection directives for false 'X rooms left' claims."
        ),
    },

    "Fake Social Proof": {
        "detection": [
            "Review count rounded to exact hundreds/thousands (e.g., '2,000 reviews') — suspicious",
            "Star rating doesn't link to actual review platform or lacks verification badge",
            "'X people viewing now' counter implemented as `Math.floor(Math.random() * 30) + 5`",
            "Testimonials lack last name, photo, or verifiable attribution",
            "Review dates missing or all clustered in one narrow period",
            "`testimonials` array hardcoded in source with no backend origin",
        ],
        "regulatory": (
            "EU Omnibus Directive (2021/771): requires platforms to disclose whether reviews are verified; fake reviews prohibited. "
            "FTC Act Section 5 + Endorsement Guides: fake or incentivized reviews without disclosure are deceptive. "
            "UK CMA (2021): investigated and took action on fake review ecosystems. "
            "EU DSA (2022): marketplaces must have processes to ensure review authenticity."
        ),
        "compliant": """\
// Reviews: verified source, linked to original, with verification badge
const ReviewCard = ({ review }) => (
  <div class="border border-slate-200 rounded-xl p-4">
    <div class="flex items-center gap-3 mb-3">
      <img src={review.avatarUrl} alt="" class="w-9 h-9 rounded-full object-cover" />
      <div>
        <p class="text-sm font-medium text-slate-900">{review.displayName}</p>
        <p class="text-xs text-slate-500">
          Verified purchase · {formatDate(review.date)}
        </p>
      </div>
      {review.verified && (
        <BadgeCheck class="w-4 h-4 text-green-600 ml-auto"
          aria-label="Verified buyer" />
      )}
    </div>
    <StarRating value={review.rating} readonly />
    <p class="text-sm text-slate-700 mt-2">{review.body}</p>
    {review.sourceUrl && (
      <a href={review.sourceUrl} class="text-xs text-slate-400 mt-2 block hover:underline">
        View on {review.platform}
      </a>
    )}
  </div>
);""",
        "known_cases": (
            "FTC v. Cure Encapsulations (2019): $12.8M judgment for fake Amazon reviews. "
            "UK CMA Operation Review (2021): Amazon and Google ordered to implement fake review detection. "
            "EU enforcement (2023): multiple e-commerce platforms fined for undisclosed paid reviews."
        ),
    },

    "Fake Urgency": {
        "detection": [
            "Countdown timer implemented with `setInterval` resetting from a fixed duration on page load",
            "Timer reads from `localStorage` but resets if cleared — not server-side",
            "Sale end date in copy hardcoded in HTML with no backend expiry",
            "'Offer expires in X hours' shown to all users with same expiry regardless of visit time",
            "Countdown timer present on a page with evergreen pricing that never changes",
        ],
        "regulatory": (
            "EU Omnibus Directive (2021/771): false urgency claims are explicitly prohibited as unfair commercial practices. "
            "UK CPRs 2008 Reg. 5: false time limitations are misleading. "
            "FTC Act Section 5: deceptive urgency tactics. "
            "Norwegian Consumer Authority (2021): enforcement against fake countdown timers in e-commerce."
        ),
        "compliant": """\
// Countdown timer tied to real server-side expiry
const CountdownTimer = ({ offerId }) => {
  const { expiresAt, isValid } = useOfferExpiry(offerId); // server-verified

  if (!isValid || !expiresAt) return null; // don't show if offer doesn't exist

  const remaining = useCountdown(expiresAt); // real-time diff from server timestamp

  if (remaining.total <= 0) return (
    <p class="text-sm text-slate-500">This offer has expired.</p>
  );

  return (
    <div class="bg-orange-50 border border-orange-200 rounded-lg px-4 py-3">
      <p class="text-sm font-medium text-orange-900">
        Sale ends in {remaining.hours}h {remaining.minutes}m {remaining.seconds}s
      </p>
      <p class="text-xs text-orange-700 mt-0.5">
        Offer expires {formatDate(expiresAt)} — not renewable
      </p>
    </div>
  );
};""",
        "known_cases": (
            "UK CMA (2019): Booking.com, Hotels.com, Expedia all warned/required to remove fake urgency. "
            "EU enforcement (2022): multiple fashion sites fined for permanent 'flash sales'. "
            "Norwegian Consumer Authority (2021): Folkia (finance) fined for fake offer deadlines."
        ),
    },

    "Forced Action": {
        "detection": [
            "Content gated behind signup when content itself doesn't require personalization",
            "App install required to access a web-compatible feature",
            "Location permission requested on app launch before any location-dependent feature is used",
            "Contacts permission requested for 'find friends' before user has indicated interest in social features",
            "Email required to view pricing (B2B SaaS common anti-pattern)",
            "Cookie wall: content only accessible after accepting all cookies (EU: only with genuine choice)",
        ],
        "regulatory": (
            "GDPR: 'cookie walls' requiring consent as condition of service access are generally unlawful. "
            "EU DSA Art. 25: using consent obtained through forced action is deceptive. "
            "CCPA: cannot condition access to core service on sale of personal data without notice. "
            "Apple App Store Review Guidelines 5.1.1: apps cannot require sharing personal data to function."
        ),
        "compliant": """\
// Show value before requiring commitment
const PricingPage = () => {
  const [showSignup, setShowSignup] = useState(false);

  return (
    <>
      {/* Full pricing visible without login */}
      <PricingTable onSelectPlan={() => setShowSignup(true)} />

      {showSignup && (
        <SignupModal
          // Triggered by user choice to start a plan, not as gate
          onDismiss={() => setShowSignup(false)}
        />
      )}
    </>
  );
};

// Request permissions in context, not upfront
const PhotoFeature = () => {
  const requestCamera = async () => {
    // Only ask when user explicitly tries to use camera feature
    const permission = await navigator.permissions.query({ name: 'camera' });
    if (permission.state === 'prompt') {
      await navigator.mediaDevices.getUserMedia({ video: true });
    }
  };

  return <button onClick={requestCamera}>Take photo</button>;
};""",
        "known_cases": (
            "IAB Europe (2022): consent banners requiring 'legitimate interest' as forced opt-in found non-compliant by EDPB. "
            "Apple (2021): ATT framework introduced specifically because forced tracking was rampant. "
            "EU regulators (2022–2023): multiple cookie wall enforcement actions (France CNIL, Belgium APD)."
        ),
    },

    "Hard to Cancel": {
        "detection": [
            "Cancel subscription endpoint doesn't exist in the API — only deactivate/pause",
            "Cancellation page requires calling phone number or emailing support",
            "Cancel flow has >3 screens before confirmation",
            "Cancel button absent from account settings — requires searching help docs",
            "'Pause' offered as the primary visible option when user searched for 'cancel'",
            "Cancellation modal shows retention offers on 3+ sequential screens before confirming cancel",
        ],
        "regulatory": (
            "FTC 'Click to Cancel' Rule (2024): subscription cancellations must be as easy as signup — same number of steps, same channel. "
            "EU Consumer Rights Directive: cancellation must be simple and accessible. "
            "UK CMA: Investigated and required changes from multiple subscription services (2023). "
            "California AB 2760 (2018): online subscriptions must be cancellable online if signed up online. "
            "New York State: similar online cancellation requirement."
        ),
        "compliant": """\
// Cancel flow: 2 steps maximum — no obstacles
const CancelSubscriptionFlow = () => {
  const [step, setStep] = useState('confirm'); // 'confirm' | 'done'

  if (step === 'done') return (
    <div class="text-center py-8">
      <CheckIcon class="w-12 h-12 text-green-500 mx-auto mb-3" />
      <h2 class="font-semibold text-lg mb-1">Subscription cancelled</h2>
      <p class="text-slate-600 text-sm">
        You'll have access until {formatDate(accessUntil)}. No further charges.
      </p>
      {/* Optional: exit survey AFTER cancellation, not blocking it */}
      <button onClick={() => setShowSurvey(true)} class="text-sm text-slate-500 mt-4 underline">
        Tell us why you cancelled (optional)
      </button>
    </div>
  );

  return (
    <div class="max-w-md mx-auto">
      <h2 class="font-semibold text-lg mb-2">Cancel subscription?</h2>
      <p class="text-slate-600 text-sm mb-6">
        Your access continues until {formatDate(nextBillingDate)}.
        You won't be charged again.
      </p>
      <div class="flex gap-3">
        <button onClick={() => navigate('/settings')} class="btn-secondary flex-1">
          Keep subscription
        </button>
        <button onClick={handleCancel} class="btn-danger flex-1">
          Confirm cancel
        </button>
      </div>
    </div>
  );
};""",
        "known_cases": (
            "FTC v. Amazon Prime (2023): FTC sued Amazon for making Prime cancellation deliberately difficult; settled 2024. "
            "FTC v. ABCmouse (2020): $10M settlement for difficult cancellation. "
            "UK CMA (2023): multiple gym chains required to simplify cancellation processes. "
            "New York AG (2022): Investigation into 'roach motel' subscription practices."
        ),
    },

    "Hidden Costs": {
        "detection": [
            "Shipping cost calculated only at final checkout step, not shown on product page",
            "Service fee / booking fee added in final `orderTotal` calculation not shown in cart",
            "Tax shown only as '+tax' on product page but not estimated",
            "Mandatory gratuity added at confirmation, not disclosed during order flow",
            "Annual subscription shown as monthly price with annual billed note only in fine print",
        ],
        "regulatory": (
            "EU Omnibus Directive (2021/771): total price including all fees must be shown upfront. "
            "FTC Rule (2024 Junk Fees): mandatory fees must be disclosed in the first price shown. "
            "UK Consumer Rights Act: price must include all mandatory charges. "
            "California Honest Pricing Law (2024): all-in pricing required for most consumer transactions."
        ),
        "compliant": """\
// Show total cost including fees from the first price displayed
const ProductPrice = ({ product }) => (
  <div>
    <div class="flex items-baseline gap-2">
      <span class="text-2xl font-bold text-slate-900">
        ${product.basePrice}
      </span>
    </div>
    {product.estimatedTax && (
      <p class="text-xs text-slate-500 mt-0.5">
        +${product.estimatedTax} est. tax · Shipping calculated at checkout
      </p>
    )}
    {product.fees?.length > 0 && (
      <div class="mt-2 text-xs text-slate-500">
        Includes: {product.fees.map(f => `${f.name} $${f.amount}`).join(' · ')}
      </div>
    )}
  </div>
);

// Cart total: always show everything before checkout begins
const CartSummary = ({ items, shipping, tax, fees }) => (
  <div class="space-y-1 text-sm">
    <Row label="Subtotal" value={subtotal} />
    <Row label="Shipping" value={shipping ?? 'Calculated at checkout'} />
    <Row label="Tax" value={tax ?? 'Calculated at checkout'} />
    {fees.map(f => <Row key={f.id} label={f.name} value={f.amount} />)}
    <Row label="Total" value={total} bold />
  </div>
);""",
        "known_cases": (
            "Ticketmaster/Live Nation: subject of multiple investigations and a DOJ antitrust case partially related to fee disclosure. "
            "FTC Junk Fees Rule (2024): direct response to hotel, rental car, and event ticket hidden fee practices. "
            "ACCC v. Airbnb (2021): required to show total price including fees on search results."
        ),
    },

    "Hidden Subscription": {
        "detection": [
            "Trial signup with `autoRenew: true` as default, disclosed only in terms link",
            "CTA says 'Get started free' but credit card required and trial converts automatically",
            "Recurring billing disclosure only in footer text or terms, not adjacent to payment button",
            "Next charge date not shown before payment is confirmed",
            "No pre-trial-end reminder email configured in billing system",
            "'Subscription' word absent from the primary CTA and surrounding copy",
        ],
        "regulatory": (
            "FTC ROSCA (US): negative-option subscriptions require express informed consent. "
            "FTC Click to Cancel Rule (2024): must disclose subscription terms clearly before charging. "
            "EU Consumer Rights Directive Art. 22: additional payments require explicit consumer action. "
            "Apple/Google billing rules: in-app subscriptions must disclose price and renewal terms before purchase."
        ),
        "compliant": """\
<!-- Trial signup: terms immediately visible, before payment -->
<form onSubmit={handleSubmit}>
  <h2 class="font-semibold text-xl mb-1">Start your free trial</h2>
  <p class="text-slate-600 text-sm mb-6">
    No credit card required. Full access for 14 days.
  </p>

  {requiresCard && (
    // If card IS required, disclose exact terms before the payment field
    <div class="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-4">
      <p class="text-sm text-blue-900 font-medium">
        Free for 14 days, then $12/month
      </p>
      <p class="text-sm text-blue-800 mt-1">
        Your card won't be charged until {formatDate(trialEndDate)}.
        Cancel anytime at{' '}
        <a href="/settings/billing" class="underline">Settings → Billing</a>.
      </p>
    </div>
  )}

  <CardInput />

  <button type="submit" class="btn-primary w-full mt-4">
    Start free trial
  </button>

  <p class="text-xs text-center text-slate-400 mt-3">
    By starting a trial you agree to our{' '}
    <a href="/terms" class="underline">Terms</a>. Cancel anytime before{' '}
    {formatDate(trialEndDate)} to avoid charges.
  </p>
</form>""",
        "known_cases": (
            "FTC v. Age of Learning (ABCmouse, 2020): $10M settlement — hidden subscription. "
            "FTC v. Vonage (2022): $100M settlement — hidden subscription cancellation obstacles. "
            "FTC v. DoNotPay (2024): hidden subscription terms. "
            "UK CMA (2021/2022): multiple online retailers required to restructure trial-to-subscription flows."
        ),
    },

    "Nagging": {
        "detection": [
            "Review prompt: `if (sessionCount % 3 === 0) showReviewPrompt()` — no dismissal check",
            "Notification permission prompt on first app launch before user has experienced value",
            "`localStorage.removeItem('dismissed_newsletter')` called on page navigation (resets dismissal)",
            "Cookie consent banner has no persistent 'reject' state — returns on every visit",
            "Upgrade modal `useEffect` runs on every dashboard load regardless of previous dismissals",
            "Push notification re-request after user already denied browser permission",
        ],
        "regulatory": (
            "GDPR: consent must be freely given — repeated nagging to accept undermines free consent. "
            "EU ePrivacy Directive: cookie consent must not be 'nudged' through repeated requests. "
            "French CNIL (2022): guidelines prohibit making accept easier than reject for cookies. "
            "Apple App Store (2022): apps may request review prompt only 3 times per year."
        ),
        "compliant": """\
// Respect dismissals with 30-day expiry — no exceptions
const usePrompt = (key, { cooldownDays = 30 } = {}) => {
  const storageKey = `prompt_${key}`;

  const dismiss = () => {
    localStorage.setItem(storageKey, JSON.stringify({
      dismissed: true,
      until: Date.now() + cooldownDays * 86400000,
    }));
  };

  const shouldShow = () => {
    const stored = JSON.parse(localStorage.getItem(storageKey) ?? 'null');
    if (!stored) return true;
    if (stored.until && stored.until < Date.now()) {
      localStorage.removeItem(storageKey); // cooldown expired
      return true;
    }
    return false;
  };

  return { dismiss, shouldShow };
};

// Review prompt: Apple-compliant timing
const useReviewPrompt = () => {
  const { dismiss, shouldShow } = usePrompt('review', { cooldownDays: 120 });
  const { sessionCount } = useAnalytics();

  // Only after demonstrable value (session 10+), respects dismissals
  useEffect(() => {
    if (sessionCount >= 10 && shouldShow()) {
      showReviewPrompt();
    }
  }, [sessionCount]);
};""",
        "known_cases": (
            "French CNIL enforcement (2022): Google fined €150M, Facebook fined €60M for cookie consent nagging. "
            "Apple App Store policy change (2016): app review prompts limited to 3/year after developer abuse. "
            "EDPB Dark Patterns Guidelines (2022): repeated cookie consent requests explicitly cited as violation."
        ),
    },

    "Obstruction": {
        "detection": [
            "GDPR deletion request handled by support ticket with 5-business-day SLA — not self-service",
            "Account deletion button absent from settings — only available via help article",
            "Data export returns a ZIP with opaque binary files and no README",
            "`DELETE /api/account` returns 200 but sets `status: 'deactivated'` not `deleted: true`",
            "Refund button disabled; copy says 'Contact support for refunds'",
            "Unsubscribe link in email leads to a login-required page",
        ],
        "regulatory": (
            "GDPR Art. 17: right to erasure within 30 days — self-service required in practice. "
            "GDPR Art. 20: right to data portability — must be in machine-readable format. "
            "CCPA: deletion requests must be responded to within 45 days. "
            "FTC (2024): deletion obstruction is an unfair practice under Section 5. "
            "EU DSA Art. 25: interfaces that make it harder to exercise rights than to grant them are prohibited."
        ),
        "compliant": """\
// Data export: self-service, useful format, immediate or queued with notification
router.post('/api/user/export', authenticate, async (req, res) => {
  const userId = req.user.id;

  // Queue export job — email when ready
  const job = await exportQueue.add({
    userId,
    format: 'json', // human-readable
    includeReadme: true, // explains each field
  });

  res.json({
    message: 'Export queued',
    estimatedMinutes: 5,
    notifyEmail: req.user.email,
    jobId: job.id,
  });
});

// Account deletion: self-service, immediate feedback, clear timeline
router.delete('/api/user', authenticate, async (req, res) => {
  const { confirmText } = req.body;
  if (confirmText !== 'DELETE') {
    return res.status(400).json({ error: 'Type DELETE to confirm' });
  }

  await db.user.update({
    where: { id: req.user.id },
    data: { deletedAt: new Date(), status: 'pending_deletion' }
  });

  // Anonymize PII immediately, purge from backups within 30 days
  await anonymizePII(req.user.id);
  await backupPurgeQueue.add({ userId: req.user.id, purgeAfter: '30d' });

  res.json({
    deleted: true,
    message: 'Account deleted. Data purged from backups within 30 days.',
    purgeDate: addDays(new Date(), 30).toISOString(),
  });
});""",
        "known_cases": (
            "FTC v. Amazon Prime (2023): Amazon sued for making cancellation and data deletion deliberately obstructive. "
            "CNIL v. Google (2022): €150M fine included obstruction of cookie rejection. "
            "UK ICO enforcement (2021–2023): multiple companies required to implement self-service deletion."
        ),
    },

    "Preselection": {
        "detection": [
            "`<input type='checkbox' defaultChecked>` for any marketing, upsell, or optional service",
            "Highest-priced plan highlighted as 'selected' on pricing page without user action",
            "Annual billing pre-selected over monthly without clear disclosure of the difference",
            "Auto-renew checkbox checked by default in subscription enrollment",
            "Add-on services (insurance, extended warranty) pre-added to cart as `checked: true`",
            "Donation amount pre-selected on charity or crowdfunding checkout",
        ],
        "regulatory": (
            "EU Consumer Rights Directive Art. 22: pre-ticked boxes for additional payments are explicitly prohibited. "
            "GDPR: consent via pre-ticked box is invalid — must be active opt-in. "
            "UK Consumer Rights Act: similar prohibition on pre-ticked additional payment boxes. "
            "FTC: pre-checked boxes for charges constitute deceptive billing without consent."
        ),
        "compliant": """\
<!-- No pre-selected checkboxes for optional charges -->
<div class="space-y-3">
  {/* Required: can be pre-selected if it's genuinely required */}
  <label class="flex items-start gap-3">
    <input type="checkbox" required class="mt-0.5 w-4 h-4"
      checked={agreedToTerms}
      onChange={e => setAgreedToTerms(e.target.checked)} />
    <span class="text-sm text-slate-700">
      I agree to the <a href="/terms" class="underline text-indigo-600">Terms of Service</a>
    </span>
  </label>

  {/* Optional upsell: NOT pre-checked */}
  <label class="flex items-start gap-3 p-3 border border-slate-200 rounded-lg">
    <input type="checkbox" class="mt-0.5 w-4 h-4"
      checked={wantsProtection}  // starts false
      onChange={e => setWantsProtection(e.target.checked)} />
    <div>
      <span class="text-sm font-medium text-slate-800">
        Add purchase protection (+$2.99)
      </span>
      <p class="text-xs text-slate-500 mt-0.5">
        Optional. Covers damage in first 30 days.
      </p>
    </div>
  </label>

  {/* Marketing: NOT pre-checked, clearly optional */}
  <label class="flex items-start gap-3">
    <input type="checkbox" class="mt-0.5 w-4 h-4"
      checked={wantsMarketing}  // starts false
      onChange={e => setWantsMarketing(e.target.checked)} />
    <span class="text-sm text-slate-600">
      Send me product updates and offers (optional)
    </span>
  </label>
</div>""",
        "known_cases": (
            "EU enforcement: airlines widely required to remove pre-ticked seat/insurance upgrades under EU261. "
            "Ryanair (2009): EU regulators required removal of pre-ticked travel insurance. "
            "UK CMA (2023): multiple retailers required to remove pre-selected upsells. "
            "GDPR enforcement: dozens of companies fined for using pre-ticked GDPR consent boxes."
        ),
    },

    "Sneaking": {
        "detection": [
            "Cart `items` array populated server-side with upsells before user reaches checkout",
            "Charity donation added to order object as `donation: 1.00` without user action",
            "Subscription auto-added during 'free trial' enrollment flow",
            "ToS update accepted implicitly via 'continuing to use the service' with no active acknowledgment",
            "Item quantity changed in cart without user action (e.g., defaulting to 2)",
            "`POST /cart/add` called programmatically when user views upsell — before they confirm",
        ],
        "regulatory": (
            "EU Consumer Rights Directive Art. 22: any payment beyond main transaction requires explicit active consent. "
            "FTC: unauthorized charges are deceptive billing under Section 5. "
            "ROSCA (US): negative-option subscriptions silently added without consent are unlawful. "
            "UK Consumer Rights Act: charges not explicitly agreed to are unenforceable."
        ),
        "compliant": """\
// Upsell: presented as explicit opt-in, never added silently
const CheckoutUpsell = ({ onAdd }) => (
  <div class="border border-slate-200 rounded-xl p-4 my-4">
    <div class="flex items-start justify-between gap-4">
      <div>
        <h3 class="text-sm font-medium text-slate-900">
          Add 2-year warranty (+$15)
        </h3>
        <p class="text-xs text-slate-500 mt-0.5">
          Covers manufacturing defects. Optional.
        </p>
      </div>
      {/* User must click to add — never pre-added */}
      <button
        onClick={onAdd}
        class="btn-secondary text-sm flex-shrink-0"
      >
        Add to order
      </button>
    </div>
  </div>
);

// ToS changes: require explicit acknowledgment
const TosUpdateModal = ({ version, onAccept }) => (
  <dialog class="...">
    <h2>We've updated our Terms of Service</h2>
    <p class="text-sm text-slate-600">
      Key changes in version {version}:
    </p>
    <ul class="text-sm list-disc pl-4 mt-2 space-y-1">
      {changes.map(c => <li key={c}>{c}</li>)}
    </ul>
    <div class="flex gap-3 mt-6">
      <button onClick={logout} class="btn-secondary">Log out</button>
      <button onClick={onAccept} class="btn-primary">I accept</button>
    </div>
  </dialog>
);""",
        "known_cases": (
            "FTC v. Jelly Belly Candy Co. (2019): undisclosed charges added at checkout. "
            "EU enforcement (2021): multiple travel booking sites required to remove pre-added luggage/insurance. "
            "ACCC v. Booking.com (2020): AU$700K penalty for drip pricing (adding costs progressively)."
        ),
    },

    "Trick Wording": {
        "detection": [
            "Opt-out checkbox: 'Uncheck to not receive marketing' (double negative)",
            "'I agree to receive communications' where checking = opting OUT",
            "'By clicking Confirm you agree to allow us to share your data with partners'",
            "GDPR consent: 'legitimate interests' selected by default with no actual opt-out",
            "Privacy toggle: ON means data NOT shared (opposite of expected)",
            "Button says 'Submit' but clicking it starts a subscription",
            "'Free' used in CTA when the service has mandatory paid upsells at next step",
        ],
        "regulatory": (
            "GDPR Art. 7: consent must be distinguishable, in plain language, intelligible. "
            "EU Dark Patterns Guidelines (EDPB 2022): confusing opt-in/opt-out language explicitly named as violation. "
            "FTC Act Section 5: deceptive language in material disclosures. "
            "UK ICO: consent must be 'freely given, specific, informed and unambiguous'."
        ),
        "compliant": """\
<!-- Plain affirmative language — no double negatives, no ambiguity -->

{/* WRONG: */}
<label>
  <input type="checkbox" defaultChecked />
  Uncheck if you don't want to not receive offers  {/* double negative = confusing */}
</label>

{/* RIGHT: */}
<label class="flex items-center gap-2">
  <input type="checkbox"
    checked={wantsOffers}
    onChange={e => setWantsOffers(e.target.checked)} />
  <span class="text-sm text-slate-700">
    Send me exclusive offers and product news
  </span>
</label>

{/* Data sharing: affirmative, specific, no jargon */}
<label class="flex items-start gap-2">
  <input type="checkbox"
    checked={allowsSharing}
    onChange={e => setAllowsSharing(e.target.checked)} />
  <span class="text-sm text-slate-700">
    Share my purchase history with{' '}
    <button class="underline text-indigo-600"
      onClick={() => showPartnerList()}>
      these advertising partners
    </button>{' '}
    to show relevant ads
  </span>
</label>""",
        "known_cases": (
            "EDPB Dark Patterns Guidelines (2022): double-negative consent language cited as violation example. "
            "French CNIL (2022): Google fined €150M partly for confusing cookie consent language. "
            "Norwegian Consumer Authority (2021): multiple companies required to rewrite consent language."
        ),
    },

    "Visual Interference": {
        "detection": [
            "Legal/subscription disclosure text: `font-size: 10px; color: #bbb` on white background (contrast ~1.8:1)",
            "Cancel/reject button: `color: #fff; background: #fff` (invisible)",
            "Critical fee disclosure below the fold on checkout, no scroll indicator",
            "ToS checkbox label in 8px text — physically impossible to read on mobile",
            "`aria-hidden='true'` on fee or subscription disclosure (hidden from screen readers too)",
            "Key term in a horizontal scroll container that doesn't indicate it scrolls",
        ],
        "regulatory": (
            "WCAG 1.4.3: text contrast minimum 4.5:1 (AA) — legal requirement in EU, UK, US federal. "
            "FTC guidelines: material disclosures must be 'clear and conspicuous' — size, contrast, placement all matter. "
            "EU Omnibus Directive: key pricing information must be presented clearly. "
            "UK ASA CAP Code: significant conditions must be clearly communicated."
        ),
        "compliant": """\
{/* All legally material disclosures: full contrast, appropriate size, above action */}

{/* Subscription terms: visible BEFORE payment button */}
<div class="rounded-lg bg-slate-50 border border-slate-200 p-4 mb-4">
  {/* 14px minimum, slate-700 on slate-50 = ~7:1 contrast */}
  <p class="text-sm text-slate-700 leading-relaxed">
    <strong>Billing:</strong> $12.00/month, charged monthly.
    Your next charge: <strong>{formatDate(nextCharge)}</strong>.
    Cancel anytime at{' '}
    <a href="/settings/billing" class="text-indigo-600 underline font-medium">
      Settings → Billing
    </a>.
  </p>
</div>

{/* CTA: comes AFTER disclosure, not before */}
<button type="submit" class="btn-primary w-full">
  Subscribe — $12/month
</button>

{/* Check all disclosure text meets contrast requirements */}
/* In Tailwind: text-slate-700 on white = 8.9:1 ✓ */
/* text-slate-500 on white = 5.7:1 ✓ */
/* text-slate-400 on white = 3.6:1 ✗ — fails AA for body text */
/* text-slate-300 on white = 2.0:1 ✗ — fails everything */""",
        "known_cases": (
            "FTC enforcement (ongoing): numerous cases where fine-print disclosures were found non-compliant with 'clear and conspicuous' standard. "
            "EU enforcement (2022): cookie consent reject buttons styled to be nearly invisible — CNIL, DPA enforcement. "
            "WCAG legal cases: multiple US court cases (Dominos, others) established WCAG AA as legal standard for web."
        ),
    },
}

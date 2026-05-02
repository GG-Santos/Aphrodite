# Transparent

**Source:** https://humanebydesign.com/principles/transparent
**Category:** Humane by Design

## Summary

Be clear about intentions, honest in actions, and free of dark patterns.

## Description

Transparent design gives users the right to know what they're agreeing to — in plain language, before they sign up. Data collection is disclosed honestly. Users can access, export, and delete their data. Ads are labeled. Exits are easy. Interface changes don't confuse users into clicking the wrong thing.

## Practices

### Right to know
Explicit, plain-language disclosure of what a product does with user data. Before sign-up, not buried in ToS after account creation.

### Data transparency
Show users what data is collected, why, and how long it's kept. Accessible from settings — not a link to a 40-page privacy policy.

### Access to data
Let users download their data in a usable format. Not a cryptic JSON blob with no documentation.

### Right to be forgotten
Account deletion is permanent and complete within a reasonable timeframe. No hidden reactivation windows that delay full deletion.

### No misdirection
Ads are labeled as ads. Navigation is consistent and predictable. Interface doesn't change to trick users into clicking wrong things.

### Easy exit
Unsubscribe is one click. Account deletion is ≤3 steps and self-service. Cancellation flows are not obstacle courses.


## Design Checklist

- [ ] Data collection explained in plain language before sign-up
- [ ] Privacy dashboard accessible from main settings (not footer link only)
- [ ] Data export is self-service and available
- [ ] Account deletion is clearly documented and functional within ≤3 steps
- [ ] Ads are labeled as ads, visually distinct from content
- [ ] Unsubscribe is one click in all marketing emails
- [ ] Cancellation flow does not use manipulative retention tactics
- [ ] ToS changes are surfaced and highlighted on next login

## Anti-Patterns (Avoid)

- Roach motel pattern: easy to enter, hard to leave
- 'We may share your data with partners' without naming them
- Account 'deactivation' that isn't actual deletion
- Cancellation flows that require calling a phone number
- Cookie consent banners where 'Accept All' is the only easy option
- Interface changes designed to confuse users into clicking primary actions

## Related Principles

Empowering, Resilient, Respectful

## Code Review Flags

Flag these patterns during code review:

- `Account deletion route: `DELETE /api/user` returns 200 but only deactivates (doesn't delete)`
- `Privacy policy link only in footer, 8px gray text`
- `Cookie consent: Accept button styled as `.btn-primary`, Reject styled as plain text link`
- `ToS changes: version bump with no diff or changelog shown to existing users`
- `Subscription cancel flow: 4+ screens, last screen has 'Are you sure?' with no confirm option`
- `Ad unit with class `sponsored-content` but no visible 'Sponsored' label in the UI`
- `Data export: `GET /export` returns a 500 MB unexplained binary blob`

## Regulatory Context

GDPR Art. 17: right to erasure — must be complete, verifiable, within 30 days. GDPR Art. 13/14: data collection must be disclosed at point of collection. CCPA: must disclose data categories collected; right to deletion; right to know. FTC Act: deceptive practices include burying material terms. EU Dark Patterns Regulation (DSA Art. 25): prohibits interfaces that deceive or manipulate users. UK Competition and Markets Authority: guidance on subscription traps and cancellation friction.

## Compliant Implementation

```jsx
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
</div>
```

## Metrics

Deletion request completion rate (must be 100% — partial deletion = GDPR violation). Time to account deletion (must be ≤30 days per GDPR). Unsubscribe click-to-done steps (target: 1 click, max: 2). Support tickets about 'can't cancel', 'still being charged' (goal: zero). Cookie consent: accept vs decline ratio (if <5% decline, reject button may not be functional).

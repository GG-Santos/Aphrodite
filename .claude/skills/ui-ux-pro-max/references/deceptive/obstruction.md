# Obstruction

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Deliberate barriers are placed in the path of things users want to do — especially account deletion, data export, and opting out.

## Definition

The user is faced with barriers or hurdles that make it hard to complete a legitimate task or access information they're entitled to — particularly for exiting a service, accessing their own data, or exercising legal rights.

## How It Harms Users

Users give up on legitimate goals due to deliberate friction. Creates regulatory risk (GDPR, CCPA). Generates complaints and reputational damage. Traps users rather than retaining them through value.

## Examples

- GDPR data export request requires contacting support with 2-week wait
- Account deletion option missing from UI — requires emailing support
- Refund process requires sending a physical letter
- Data download results in an unexplained binary file with no documentation

## How to Avoid It

Legal compliance flows (data export, account deletion) must be self-service and functional. Test them regularly. Don't hide account deletion. Make refund processes match purchase ease.

## Ethical Alternative

Easy exit builds trust and long-term loyalty. Users who can leave easily — and choose not to — are your best customers. Users who are trapped become critics.

## Detection in Code Review

Flag these patterns during audit:

- GDPR deletion request handled by support ticket with 5-business-day SLA — not self-service
- Account deletion button absent from settings — only available via help article
- Data export returns a ZIP with opaque binary files and no README
- `DELETE /api/account` returns 200 but sets `status: 'deactivated'` not `deleted: true`
- Refund button disabled; copy says 'Contact support for refunds'
- Unsubscribe link in email leads to a login-required page

## Regulatory Risk

GDPR Art. 17: right to erasure within 30 days — self-service required in practice. GDPR Art. 20: right to data portability — must be in machine-readable format. CCPA: deletion requests must be responded to within 45 days. FTC (2024): deletion obstruction is an unfair practice under Section 5. EU DSA Art. 25: interfaces that make it harder to exercise rights than to grant them are prohibited.

## Compliant Implementation

```html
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
});
```

## Known Enforcement Cases

FTC v. Amazon Prime (2023): Amazon sued for making cancellation and data deletion deliberately obstructive. CNIL v. Google (2022): €150M fine included obstruction of cookie rejection. UK ICO enforcement (2021–2023): multiple companies required to implement self-service deletion.

# Trick Wording

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Confusing, double-negative, or deliberately misleading language causes users to take unintended actions.

## Definition

The user is misled into taking an action due to confusing or misleading language — double negatives, ambiguous opt-in/opt-out phrasing, technical jargon, or copy designed to obscure rather than communicate.

## How It Harms Users

Users opt into things they thought they were opting out of. Users agree to terms they didn't understand. Legal challenge risk. Trust damage when users realize they were misled.

## Examples

- 'Uncheck this box if you don't want to not receive marketing emails'
- 'By signing up you agree to share data with our partners' in small print
- Privacy settings labeled with technical jargon unintelligible to general users
- 'I agree to receive communications' where agreeing actually means opting out

## How to Avoid It

Write all consent copy in plain, affirmative language. Test with users who aren't familiar with your product or industry. Avoid double negatives in any consent or preference context. Use consistent meaning for checkboxes (checked = active).

## Ethical Alternative

Clear language serves user trust and produces higher-quality consent. Users who genuinely understood what they agreed to don't chargeback, complain, or file regulatory complaints. Plain language is good legal hygiene.

## Detection in Code Review

Flag these patterns during audit:

- Opt-out checkbox: 'Uncheck to not receive marketing' (double negative)
- 'I agree to receive communications' where checking = opting OUT
- 'By clicking Confirm you agree to allow us to share your data with partners'
- GDPR consent: 'legitimate interests' selected by default with no actual opt-out
- Privacy toggle: ON means data NOT shared (opposite of expected)
- Button says 'Submit' but clicking it starts a subscription
- 'Free' used in CTA when the service has mandatory paid upsells at next step

## Regulatory Risk

GDPR Art. 7: consent must be distinguishable, in plain language, intelligible. EU Dark Patterns Guidelines (EDPB 2022): confusing opt-in/opt-out language explicitly named as violation. FTC Act Section 5: deceptive language in material disclosures. UK ICO: consent must be 'freely given, specific, informed and unambiguous'.

## Compliant Implementation

```html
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
</label>
```

## Known Enforcement Cases

EDPB Dark Patterns Guidelines (2022): double-negative consent language cited as violation example. French CNIL (2022): Google fined €150M partly for confusing cookie consent language. Norwegian Consumer Authority (2021): multiple companies required to rewrite consent language.

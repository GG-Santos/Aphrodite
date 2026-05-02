# Tesler's Law

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Every system has inherent complexity that cannot be eliminated — it can only be moved (to the system or to the user).

## Apply

Absorb complexity in the system, not the UI. Pre-fill what can be inferred. Use smart defaults. Automate repetitive choices. Don't make users provide data the system could determine.

## Anti-Pattern

Making users enter data the system could infer (country when you have IP, timezone when you have location); exposing backend complexity in the UI.

## Evaluate

What complexity has been pushed onto the user that the system could handle instead?

## Notes

Also called the Law of Conservation of Complexity, coined by Larry Tesler at Xerox PARC. The practical question is always: who pays the complexity tax? Good design means the system pays, not the user. This is why 'one-click checkout' is hard engineering — but worth it.

## Quantified Criteria

Forms: pre-fill any field that can be inferred (country from IP, timezone from browser, name from account). Repeat purchases: remember shipping address, payment method. Settings: 80/20 defaults — the right choice for 80% of users requires no interaction. No field should ask for data the system already has.

## Implementation

```html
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
const tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
```

## Test Method

Create a test account. Complete checkout. Return for a second purchase — how many fields are pre-filled? Every blank field on second purchase = a Tesler's Law failure. For every form field: can the system determine this value without asking? If yes, pre-fill it.

## Standards & Citations

Larry Tesler, Xerox PARC; WCAG 1.3.5 Identify Input Purpose (autocomplete attributes)

## Related Laws

Postel's Law, Paradox of the Active User, Cognitive Load

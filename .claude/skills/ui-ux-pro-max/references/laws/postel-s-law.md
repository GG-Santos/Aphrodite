# Postel's Law

**Source:** https://lawsofux.com
**Category:** Laws of UX

## Summary

Be liberal in what you accept (input formats), conservative in what you send (output).

## Apply

Accept phone numbers in any format (normalize before validating). Accept dates as text. Auto-correct obvious search typos. Accept and trim leading/trailing whitespace silently.

## Anti-Pattern

Rejecting '555-123-4567' when you want '5551234567'; rejecting lowercase email addresses; failing on extra spaces.

## Evaluate

Does every form field accept reasonable format variations without throwing errors?

## Notes

Originally an internet protocol principle (Jon Postel, TCP/IP). Applied to UI: users type things differently. Normalizing input on the system side — rather than demanding a specific format from the user — reduces friction with zero feature cost.

## Quantified Criteria

Phone: accept with or without country code, spaces, dashes, parentheses. Email: accept any case. Date: accept MM/DD/YYYY, YYYY-MM-DD, 'Jan 5 2025', natural language where possible. Names: accept accented characters, hyphens, apostrophes, spaces. URL: prepend https:// if user omits protocol. Search: strip leading/trailing whitespace before querying.

## Implementation

```html
// Normalize phone before validation — accept any human-readable format
function normalizePhone(raw) {
  return raw.replace(/[^\d+]/g, ''); // strip everything except digits and +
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
}, null);
```

## Test Method

For every form field: test with 5 valid-but-oddly-formatted inputs. Phone: '(555) 123-4567', '+1 555 123 4567', '5551234567'. All should be accepted. Email: 'User@Example.COM' — should normalize, not reject. Name: 'O'Brien', 'José', 'Mary-Jane' — all valid, must not trigger errors.

## Standards & Citations

RFC 5321 (email); E.164 (phone); WCAG 3.3.4 Error Prevention

## Related Laws

Cognitive Load, Tesler's Law, Mental Model

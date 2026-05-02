# Forced Action

**Source:** https://www.deceptive.design/types
**Category:** Deceptive Design

## Summary

Users must complete an undesirable or unrelated action before they can access what they came for.

## Definition

The user wants to do something (access content, use a feature, make a purchase), but they are required to first do something undesirable (register, share data, install an app, take a survey).

## How It Harms Users

Coerces users into data sharing or account creation they wouldn't freely choose. High abandonment rate at forced gates. Data collected this way has lower quality and consent validity.

## Examples

- 'Sign up to see this article' for content that doesn't require personalization
- 'Install the app to continue' blocking a web experience that could continue on web
- 'Share your location to see results' for results that don't require location
- Mandatory survey before accessing content or download

## How to Avoid It

Don't gate content behind registration when it doesn't need to be. Make app download optional. Ask for permissions only when needed for a specific feature, in context. Let users experience value before asking for commitment.

## Ethical Alternative

Earn account creation by demonstrating value first. Show a preview without registration. Request permissions at the moment they're needed for a specific feature the user has chosen to use.

## Detection in Code Review

Flag these patterns during audit:

- Content gated behind signup when content itself doesn't require personalization
- App install required to access a web-compatible feature
- Location permission requested on app launch before any location-dependent feature is used
- Contacts permission requested for 'find friends' before user has indicated interest in social features
- Email required to view pricing (B2B SaaS common anti-pattern)
- Cookie wall: content only accessible after accepting all cookies (EU: only with genuine choice)

## Regulatory Risk

GDPR: 'cookie walls' requiring consent as condition of service access are generally unlawful. EU DSA Art. 25: using consent obtained through forced action is deceptive. CCPA: cannot condition access to core service on sale of personal data without notice. Apple App Store Review Guidelines 5.1.1: apps cannot require sharing personal data to function.

## Compliant Implementation

```html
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
};
```

## Known Enforcement Cases

IAB Europe (2022): consent banners requiring 'legitimate interest' as forced opt-in found non-compliant by EDPB. Apple (2021): ATT framework introduced specifically because forced tracking was rampant. EU regulators (2022–2023): multiple cookie wall enforcement actions (France CNIL, Belgium APD).

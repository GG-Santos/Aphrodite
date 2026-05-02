# Resilient

**Source:** https://humanebydesign.com/principles/resilient
**Category:** Humane by Design

## Summary

Protect vulnerable users. Design anticipates misuse and prioritizes edge cases over the happy path.

## Description

Resilient design acknowledges that technology, when scaled rapidly without safeguards, can harm groups that fall outside the 'happy path.' Designing for vulnerability and diversity — beyond the modal user — produces safer, more trustworthy products.

## Practices

### Content controls
Allow users to control who sees their content, who can contact them, and who can comment. Default to restrictive settings for new users.

### Community moderation tools
Give communities tools to protect themselves: keyword filters, block lists, report flows that visibly lead to action.

### Edge case design
Ask: what does this feature look like for a victim of domestic abuse? For a teenager? For someone in crisis? Design for those cases explicitly.

### Data and research balance
Quantitative metrics (DAU, retention) hide harm to minorities. Supplement with qualitative research focused on edge users.

### Opt-in sensitive permissions
Location, contacts, and biometric data are opt-in only, with clear rationale for why the feature needs them.


## Design Checklist

- [ ] Block, mute, and report features exist and function correctly
- [ ] Users can restrict who contacts or messages them
- [ ] Privacy settings default to most restrictive for new accounts
- [ ] Edge cases tested beyond the modal user persona
- [ ] Location, contacts, camera permissions are opt-in with clear rationale
- [ ] Report flows result in visible action or feedback to the reporter

## Anti-Patterns (Avoid)

- Public-by-default settings for new user accounts
- No block or mute feature
- Report flows that go nowhere with no feedback
- Location tracking on by default
- Designing and testing only with the modal user persona
- Quantitative metrics as the only signal of product health

## Related Principles

Respectful, Finite, Inclusive

## Code Review Flags

Flag these patterns during code review:

- `New user default: `privacy: 'public'` or `discoverable: true``
- `No block/mute functionality in any user-to-user interaction feature`
- `Report button absent or hidden 3+ levels deep in UI`
- `Location permission requested at app launch with no contextual justification`
- `Contacts permission requested for features that don't require it`
- ``isVerified: user.email === adminEmail` (fragile privilege check)`
- `User profile public by default with full name, location, and photo exposed`

## Regulatory Context

Children's Online Privacy Protection Act (COPPA, US): strict consent for users under 13. UK Children's Code (Age Appropriate Design Code, 2021): privacy by default for children. GDPR Art. 25: data protection by design and by default — most restrictive default required. EU Digital Services Act: transparent reporting on content moderation; accessible reporting mechanisms.

## Compliant Implementation

```jsx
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
</DropdownMenu>
```

## Metrics

Report flow completion rate (if low, flow is too complex). Time from report to first action taken (goal: <24h for serious violations). % of new users who change default privacy settings within 7 days (if >40%, defaults are wrong). Permission request accept rate (if <30% for non-essential permission, remove or reframe).

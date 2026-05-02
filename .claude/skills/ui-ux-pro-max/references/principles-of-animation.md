# Principles of Animation

**Source:** Disney's 12 Principles of Animation (Frank Thomas & Ollie Johnston, "The Illusion of Life", 1981) — adapted for UI/UX motion design
**Category:** Design Foundations

The 12 Principles of Animation define what makes motion feel **alive and believable**. They were developed for film animation but they explain exactly why some UI animations feel natural while others feel mechanical, cheap, or wrong. These are the conceptual layer beneath any specific animation pattern — understanding them lets you design motion from first principles rather than copying animation code.

These principles are **not** a list of specific animation patterns (see `animations.csv` for those). They are the underlying physics and psychology that determine whether any animation feels right.

---

## 1. Squash and Stretch

### Core Concept

Objects with physical mass deform under acceleration and compression. A bouncing ball squashes when it hits the ground and stretches as it launches back up. This deformation signals mass, elasticity, and life — rigid objects that never deform read as mechanical or dead.

### UI/UX Translation

In UI, Squash and Stretch manifests as **scale variation** — elements that slightly compress on press and spring back with a small overshoot. This communicates that the element has physical mass and responds to force.

- **Button press:** Scale down slightly on `mousedown`, spring back to full size on release — not to exactly 1.0, but to 1.0 via a brief overshoot to 1.02–1.05
- **Modal entrance:** Enters at scale(0.95), springs to scale(1.05), settles at scale(1.0) — the overshoot is the stretch
- **Elastic sidebar:** Slides in and bounces slightly past its final position before settling
- **Like/heart button:** Scale punch (squash then stretch) on activation — the element "pops"
- **Notification badge:** Count updates with a scale pulse: scale(0.8) → scale(1.15) → scale(1.0)

The magnitude of squash/stretch signals personality: subtle (scale 0.97–1.03) = professional, restrained; dramatic (scale 0.9–1.15) = playful, expressive.

```css
/* Button press — squash on down, spring back */
button {
  transition: transform 100ms ease-out;
}
button:active {
  transform: scale(0.97);
}
```

```javascript
// Framer Motion — spring overshoot = stretch phase
import { motion } from 'framer-motion';

// Modal entrance with squash (start small) and stretch (overshoot)
<motion.div
  initial={{ scale: 0.92, opacity: 0 }}
  animate={{ scale: 1, opacity: 1 }}
  transition={{
    type: 'spring',
    stiffness: 300,
    damping: 20,  // low damping = more overshoot (more stretch)
  }}
/>

// Button press with tactile squash
<motion.button
  whileTap={{ scale: 0.96 }}
  transition={{ type: 'spring', stiffness: 500, damping: 30 }}
/>

// Like button — dramatic squash and stretch
<motion.div
  animate={isLiked ? {
    scale: [1, 0.85, 1.2, 1],  // squash → stretch → settle
    transition: { duration: 0.4, ease: 'easeOut' }
  } : {}}
/>
```

### When to Use / When to Avoid

**Use when:** Consumer apps, social platforms, games, onboarding flows, celebration states, confirmation feedback. Any context where delight is a product value.

**Avoid when:** Enterprise dashboards, medical/financial data entry, accessibility-critical flows where distraction is harmful, any context where users are in a high-cognitive-load task.

### prefers-reduced-motion

Squash and stretch is one of the most motion-intense principles. Wrap all scale animations in a reduced-motion check:

```css
@media (prefers-reduced-motion: reduce) {
  button:active { transform: none; }
}
```

```javascript
// Framer Motion — reduced motion hook
const { reducedMotion } = useReducedMotion();
const springConfig = reducedMotion
  ? { duration: 0 }
  : { type: 'spring', stiffness: 300, damping: 20 };
```

---

## 2. Anticipation

### Core Concept

Before a major action, a small preparatory movement in the opposite direction prepares the viewer for what's coming. A baseball pitcher winds back before throwing; a cat crouches before pouncing. Anticipation says "something is about to happen" and focuses attention on the action.

### UI/UX Translation

In UI, anticipation works at two scales:

**Micro anticipation — interaction feedback:**
- **Hover lift (−2px translateY):** The element slightly rises before the user clicks, anticipating the click action
- **Button shadow expansion on hover:** Shadow grows before the click — the element "winding up"
- **Loading pulse before skeleton:** A subtle breathing pulse on content placeholders anticipates the incoming content
- **Drag handle thumb enlargement:** Handle grows on hover before drag — anticipating the drag gesture

**Macro anticipation — sequence preparation:**
- **Progress indicator appears before content:** The loading state anticipates the content delivery
- **Badge pulse before notification arrives:** The badge area pulses to draw attention before the count increments
- **Skeleton layout before content:** Shows the shape of incoming content as anticipation for the real thing
- **Tab underline slides to new tab before content switches:** The indicator moves first, content follows

Anticipation sets expectations. Without it, transitions feel abrupt and jarring — the user wasn't prepared.

```css
/* Hover anticipation — micro lift before click */
.interactive-card {
  transform: translateY(0);
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.07);
  transition: transform 200ms ease-out, box-shadow 200ms ease-out;
}
.interactive-card:hover {
  transform: translateY(-2px);  /* anticipatory lift */
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.12);
}
.interactive-card:active {
  transform: translateY(0);     /* snaps back on click */
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.08);
}
```

```javascript
// Framer Motion — tab indicator anticipation
<motion.div
  className="tab-indicator"
  layoutId="tab-indicator"
  transition={{ type: 'spring', stiffness: 400, damping: 35 }}
/>
// The layout animation moves the indicator before the content transitions —
// eye follows the indicator, reducing surprise when content changes
```

### When to Use / When to Avoid

**Use when:** Any interactive element that benefits from "warmup" feedback (buttons, cards, drag handles). Loading sequences where anticipation reduces perceived wait time.

**Avoid when:** Anticipation adds latency perception if the "windup" delay feels like lag. The anticipatory motion must complete in ≤150ms or it becomes a perceived delay, not a design choice.

### prefers-reduced-motion

Hover lift is safe to keep with reduced motion (it's a state change, not a persistent animation). Pulse animations must be disabled:

```css
@media (prefers-reduced-motion: reduce) {
  .loading-pulse { animation: none; }
  .interactive-card:hover { transform: none; }
}
```

---

## 3. Staging

### Core Concept

Staging is the deliberate composition and sequencing of a scene to direct the viewer's attention to what matters most. In film, a director frames, lights, and times events to guide the eye. Nothing important happens off-screen or at the same time as something more important.

### UI/UX Translation

Staging in UI is about **directing attention through sequence and hierarchy**:

**Entrance staging — what enters first signals what matters most:**
- Hero heading enters before subheading, subheading before body copy, body copy before CTA
- Staggering children at 50ms intervals guides the eye from top to bottom, element by element
- Elements with higher z-index (modals, toasts, tooltips) interrupt and override the current staging

**Z-depth as staging:** Elevation (via shadow) is a staging tool. The highest-elevation element demands the most attention. When a modal opens, it stages itself as the only thing that matters by: (1) elevating to z-50, (2) dimming everything behind it, (3) entering with emphasis animation.

**Exit staging:** What exits last is what the eye remembers. Exit animations should mirror enter staging — if content entered staggered top-to-bottom, it should exit staggered as well, reinforcing the hierarchy.

```css
/* Stagger entrance — staging with CSS animation-delay */
.stagger-child:nth-child(1) { animation-delay: 0ms; }
.stagger-child:nth-child(2) { animation-delay: 50ms; }
.stagger-child:nth-child(3) { animation-delay: 100ms; }
.stagger-child:nth-child(4) { animation-delay: 150ms; }
.stagger-child:nth-child(5) { animation-delay: 200ms; }

.fade-up {
  animation: fadeUp 300ms ease-out both;
}
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(16px); }
  to   { opacity: 1; transform: translateY(0); }
}
```

```javascript
// Framer Motion — staggerChildren for automatic staging
import { motion } from 'framer-motion';

const containerVariants = {
  hidden: {},
  visible: {
    transition: {
      staggerChildren: 0.05,  // 50ms between each child
      delayChildren: 0.1,     // wait 100ms before first child starts
    }
  }
};

const itemVariants = {
  hidden: { opacity: 0, y: 16 },
  visible: { opacity: 1, y: 0, transition: { duration: 0.3, ease: 'easeOut' } }
};

<motion.ul variants={containerVariants} initial="hidden" animate="visible">
  {items.map((item) => (
    <motion.li key={item.id} variants={itemVariants}>{item.content}</motion.li>
  ))}
</motion.ul>
```

### When to Use / When to Avoid

**Use when:** Page loads, list renders, onboarding sequences, dashboard initial population, hero sections. Any time multiple elements arrive simultaneously and you need to establish reading order.

**Avoid when:** Data tables with 50+ rows (staggering 50 items is visual noise, not staging). Real-time updates (staggering live data makes the interface feel sluggish). High-frequency interactions like search results (each keystroke should not trigger a stagger sequence).

### prefers-reduced-motion

Reduce stagger delays to near-zero and simplify entrance to opacity-only:

```javascript
const itemVariants = prefersReducedMotion
  ? { hidden: { opacity: 0 }, visible: { opacity: 1 } }
  : { hidden: { opacity: 0, y: 16 }, visible: { opacity: 1, y: 0 } };
```

---

## 4. Straight Ahead and Pose to Pose

### Core Concept

**Straight ahead** animation is drawn frame-by-frame from start to finish — the animator discovers the motion as they go. It produces fluid, spontaneous, slightly unpredictable motion. **Pose to pose** defines key positions (poses) and fills the frames between — it's more controlled, deliberate, and predictable.

### UI/UX Translation

In UI, this maps directly to two animation paradigms:

**CSS keyframe animations = Straight Ahead.** You define the full path frame by frame (or at explicit percentages). The animation follows exactly the frames you specified, no variation, no responsiveness to physics. Good for looping animations, loading spinners, and decorative motion.

**Spring physics = Pose to Pose.** You define the start state and the end state (two "poses"), and the physics engine fills in the motion between them — accounting for velocity, mass, stiffness, and damping. The path between poses adapts naturally. This is why spring animations feel more lifelike than CSS cubic-bezier.

**Key insight:** Pose-to-pose (spring) is almost always the better choice for interactive UI state transitions. The user's action sets the start pose; the result sets the end pose; spring physics fills the motion between. This mirrors how physical objects actually behave and is why spring feels more natural for UI.

Use Straight Ahead (keyframes) for: looping animations, loading states, decorative background motion, anything that doesn't start from a variable state.

Use Pose to Pose (spring) for: element entrance/exit, state transitions, hover effects, drag-and-drop, anything that responds to user interaction.

```css
/* Straight Ahead — CSS keyframes define every step */
@keyframes spin {
  from { transform: rotate(0deg); }
  to   { transform: rotate(360deg); }
}
.spinner { animation: spin 1s linear infinite; }

/* Straight Ahead — loading skeleton shimmer */
@keyframes shimmer {
  0%   { background-position: -200% 0; }
  100% { background-position: 200% 0; }
}
.skeleton {
  background: linear-gradient(90deg, #f0f0f0 25%, #e0e0e0 50%, #f0f0f0 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}
```

```javascript
// Pose to Pose — spring physics between two states
import { motion, useSpring, useTransform } from 'framer-motion';

// Just define start and end — spring fills the middle
<motion.div
  initial={{ x: -300, opacity: 0 }}   // pose 1
  animate={{ x: 0,    opacity: 1 }}   // pose 2
  transition={{ type: 'spring', stiffness: 260, damping: 20 }}
/>

// Drag — start pose is wherever the user grabs; end pose adapts to release
<motion.div
  drag
  dragConstraints={constraintsRef}
  transition={{ type: 'spring', stiffness: 300, damping: 30 }}
/>
```

### When to Use / When to Avoid

CSS keyframes for all looping/decorative motion. Spring for all interactive/responsive transitions. There is almost no situation where CSS `cubic-bezier` transitions are better than springs for interactive UI elements — springs are strictly more natural.

---

## 5. Follow Through and Overlapping Action

### Core Concept

When a character stops moving, not all parts stop at the same time. Hair, clothing, and loose elements continue past the stopping point before settling back. **Follow through** is the continuation of motion after the primary movement stops. **Overlapping action** is the offset timing of different body parts — they move at different rates, creating organic variation.

### UI/UX Translation

**Follow through in UI:**
- **Spring overshoot** is the most common UI follow through — the element passes its target position, then bounces back. This is natural; in physics, an object with momentum cannot instantly stop.
- **Exit momentum** — a dismissed toast or closing sidebar should continue its exit direction for 1–2 frames past "gone" before the element is removed from layout, rather than snapping to display:none at exactly the viewport edge.
- **Scroll deceleration** — momentum-based scrolling continues past the point where the user stops swiping, decelerates, and may bounce at the edges. This is iOS rubber-band scroll (follow through at boundaries).

**Overlapping action in UI:**
- **Staggered exit** — when a list exits, the first item starts moving first; the last item follows 150–300ms later. Each item "follows through" on the momentum of the exit wave.
- **Secondary elements overshoot** — when a sidebar opens, the primary content (sidebar panel) arrives first; secondary elements within it (nav items, header) stagger in 30–50ms later. The panel moves, the contents follow through.
- **Breadcrumb + content** — as the user navigates, the breadcrumb updates slightly after the main content transition completes — overlapping the two actions rather than making them perfectly simultaneous.

```javascript
// Framer Motion — follow through via spring with overshoot
<motion.div
  animate={{ x: 0 }}
  transition={{
    type: 'spring',
    stiffness: 200,
    damping: 15,   // lower damping = more overshoot (more follow through)
    mass: 0.8,
  }}
/>

// Overlapping action — staggered exit
const listVariants = {
  hidden: {
    transition: {
      staggerChildren: 0.04,
      staggerDirection: -1,  // reverse stagger on exit (last item exits first is an option)
    }
  },
  visible: {
    transition: { staggerChildren: 0.05 }
  }
};

const itemVariants = {
  hidden: { opacity: 0, x: -20, transition: { duration: 0.2, ease: 'easeIn' } },
  visible: { opacity: 1, x: 0,  transition: { duration: 0.3, ease: 'easeOut' } },
};
```

```css
/* Follow through — momentum-based exit with CSS */
.toast-exit {
  animation: slideOutRight 300ms cubic-bezier(0.4, 0, 1, 0.6) forwards;
  /* ease-in curves give the element "momentum" as it exits */
}
@keyframes slideOutRight {
  from { transform: translateX(0); opacity: 1; }
  to   { transform: translateX(120%); opacity: 0; }
  /* 120% not 100% — element exits slightly past the viewport edge (follow through) */
}
```

### When to Use / When to Avoid

**Use when:** Any exit/dismissal animation; multi-element panels and drawers; lists that enter or exit as groups. Spring physics provides follow through automatically — it's the default, not an extra.

**Avoid when:** Real-time data updates (every new row of data following through with spring physics creates visual chaos). High-frequency list mutations like search autocomplete.

### prefers-reduced-motion

Disable the overshoot and stagger; keep opacity transitions:

```css
@media (prefers-reduced-motion: reduce) {
  .panel { transition: opacity 200ms ease; }  /* no transform, no overshoot */
}
```

---

## 6. Slow In and Slow Out (Ease)

### Core Concept

Physical objects don't move at constant speed. They accelerate from a stop and decelerate to a stop — they ease in at the start and ease out at the end. Linear motion looks mechanical because nothing in the physical world moves at constant velocity.

### UI/UX Translation

Easing is the most impactful animation principle for UI because **every animation has an easing curve**. Using the wrong curve makes otherwise correct animations feel wrong.

**The cardinal rules:**
- **Enter (appear) → ease-out:** Fast start, decelerates to a gentle landing. The element rushes in confidently and settles. `cubic-bezier(0.25, 0, 0, 1)` or `ease-out`.
- **Exit (disappear) → ease-in:** Slow start, accelerates and exits quickly. The element hesitates then moves away swiftly — it's "leaving." `cubic-bezier(0.3, 0, 1, 0.3)` or `ease-in`.
- **State change (hover/interaction) → ease-in-out or spring:** Symmetrical acceleration/deceleration for transitions between two persistent states. `cubic-bezier(0.4, 0, 0.2, 1)` (Material Design standard).
- **Never linear for UI elements.** Linear motion reads as mechanical, robotic, and unpolished. The only valid use cases for linear are: progress bars (where linear represents actual linear progress), loading spinners (where constant speed represents waiting), and color transitions.

**Standard easing vocabulary:**
```
ease-out:  cubic-bezier(0.25, 0.46, 0.45, 0.94)  — enter
ease-in:   cubic-bezier(0.55, 0.085, 0.68, 0.53)  — exit
ease-in-out: cubic-bezier(0.645, 0.045, 0.355, 1)  — state change
standard:  cubic-bezier(0.4, 0, 0.2, 1)           — Material Design standard
decelerate: cubic-bezier(0.0, 0.0, 0.2, 1)        — enter from edge
accelerate: cubic-bezier(0.4, 0.0, 1, 1)          — exit to edge
spring:    type: 'spring' (no cubic-bezier — different physics entirely)
```

```css
/* Easing system as CSS custom properties */
:root {
  --ease-enter:       cubic-bezier(0.25, 0.46, 0.45, 0.94);
  --ease-exit:        cubic-bezier(0.55, 0.085, 0.68, 0.53);
  --ease-state:       cubic-bezier(0.4, 0, 0.2, 1);
  --ease-decelerate:  cubic-bezier(0.0, 0.0, 0.2, 1);
  --ease-accelerate:  cubic-bezier(0.4, 0.0, 1, 1);
}

/* Modal backdrop — fade in with ease-out */
.backdrop-enter {
  animation: fadeIn 200ms var(--ease-enter) forwards;
}
.backdrop-exit {
  animation: fadeOut 150ms var(--ease-exit) forwards;
}

/* Dropdown — enters from edge, fast to settle */
.dropdown-enter {
  animation: slideDown 200ms var(--ease-decelerate) forwards;
}
.dropdown-exit {
  animation: slideUp 150ms var(--ease-accelerate) forwards;
}
```

```javascript
// Framer Motion — easing applied correctly per direction
const enterTransition = { duration: 0.25, ease: [0.25, 0.46, 0.45, 0.94] };
const exitTransition  = { duration: 0.15, ease: [0.55, 0.085, 0.68, 0.53] };

<AnimatePresence>
  {isOpen && (
    <motion.div
      initial={{ opacity: 0, y: -8 }}
      animate={{ opacity: 1, y: 0, transition: enterTransition }}
      exit={{ opacity: 0, y: -8, transition: exitTransition }}
    />
  )}
</AnimatePresence>
```

### When to Use / When to Avoid

Easing applies to every single animation. There is no animation that benefits from linear. The only choice is **which non-linear easing** to use.

### prefers-reduced-motion

Easing is safe to keep even with reduced motion (it's applied to micro-duration fades). If you reduce duration to near-zero, the easing curve doesn't matter:

```css
@media (prefers-reduced-motion: reduce) {
  * { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
```

---

## 7. Arcs

### Core Concept

Natural movement follows curved paths, not straight lines. A hand wave traces an arc; a thrown ball travels a parabola; a head nod follows a rotational arc. Straight-line motion is mechanical and rare in biology. Arc motion is the default of the physical world.

### UI/UX Translation

Most UI motion is axis-aligned translation (moving left-right or up-down in straight lines), which is appropriate — pure spatial repositioning is correctly linear. Arcs become important when elements **rotate, orbit, or follow curved paths.**

**Where arcs matter in UI:**

- **Dropdown caret rotation:** A caret that flips from pointing-down to pointing-up should rotate (arc) around its center — not translate, not scale. `transform: rotate(180deg)` on the caret SVG. The `transform-origin` determines the arc's pivot point.
- **Toggle/switch thumb:** The toggle switch thumb slides on a straight track (correct — it's constrained). But a custom animated checkbox might rotate its checkmark into place along an arc.
- **Circular progress:** Progress around a circle is literally an arc — `stroke-dashoffset` animation on an SVG circle, not a linear bar (use a linear bar for linear progress, a circular arc for cyclical/percentage progress).
- **Radial menus and dial controls:** Items that arrange around a center point should animate in/out along arcs radiating from the center, not in straight lines.
- **Page transitions (mobile):** Cards flying off-screen in a native iOS pattern follow a very slight arc rather than a pure X-axis translate — the card rotates minimally as it exits, simulating physical card tossing.

**transform-origin is the center of the arc.** A caret rotating from down to up with `transform-origin: center` rotates around its middle — the natural arc. With `transform-origin: top center` it flips down, which may look like the caret is falling. Always set `transform-origin` deliberately for rotational arcs.

```css
/* Caret rotation — arc around the center */
.caret {
  transform: rotate(0deg);
  transition: transform 200ms var(--ease-state);
  transform-origin: center;  /* arc pivots around middle */
}
.open .caret {
  transform: rotate(180deg); /* arc to upward-pointing */
}

/* Circular progress — SVG arc */
.progress-circle {
  stroke-dasharray: 251.2;   /* 2π × 40 (radius) */
  stroke-dashoffset: 251.2;  /* fully hidden */
  transform: rotate(-90deg); /* start arc at top, not right */
  transform-origin: center;
  transition: stroke-dashoffset 500ms var(--ease-decelerate);
}
/* At 75% progress: stroke-dashoffset = 251.2 × (1 - 0.75) = 62.8 */
```

```javascript
// Framer Motion — rotate on arc with transform-origin
<motion.svg
  animate={{ rotate: isOpen ? 180 : 0 }}
  transition={{ type: 'spring', stiffness: 300, damping: 25 }}
  style={{ originX: '50%', originY: '50%' }}  // arc pivot = center
/>

// Radial menu — items enter along arcs from center
const radialVariants = (angle, radius) => ({
  hidden: { x: 0, y: 0, opacity: 0 },
  visible: {
    x: Math.cos(angle) * radius,
    y: Math.sin(angle) * radius,
    opacity: 1,
    transition: { type: 'spring', stiffness: 200, damping: 18 }
  }
});
```

### When to Use / When to Avoid

**Use when:** Any rotation-based animation (carets, toggles, spinners, dials). Circular/radial layouts. SVG path animations.

**Avoid when:** Standard modal enter/exit (straight-line axis translation is correct here). Simple fade transitions (no path, no arc needed). Navigation between pages (slide left/right is straight — correct for simulating navigation stack depth).

---

## 8. Secondary Action

### Core Concept

A secondary action supports and reinforces the main action without competing with it. When a character walks, their arms swing — the arm swing is a secondary action. It adds life and complexity without distracting from the primary motion.

### UI/UX Translation

Secondary actions in UI are the **supporting animations that happen in response to a primary UI event** — not the event itself, but the environmental response to it.

- **Modal opens (primary) → backdrop dims (secondary):** The backdrop dimming is not the main event. The modal is. The backdrop dims as a supporting action that reinforces the modal's importance by reducing visual noise behind it.
- **Sidebar slides in (primary) → main content shifts/scales (secondary):** The main content slightly compresses or shifts to accommodate the sidebar. This secondary action communicates that the sidebar has physical mass and has pushed the content.
- **Page loads (primary) → breadcrumb updates (secondary):** The breadcrumb updates slightly after the main content arrives — it's supporting information, not the headline.
- **Image loads (primary) → placeholder fades out (secondary):** The fade of the placeholder is secondary to the image appearing.
- **Button submits (primary) → form dims to indicate processing (secondary):** The form becoming semi-transparent or adding a loading overlay is secondary to the actual submission.
- **Notification appears (primary) → counter badge animates (secondary):** The badge update follows the notification display.

**Rule:** Secondary actions are always slower and less prominent than primary actions. If the secondary action draws more attention than the primary, the staging is wrong.

```css
/* Primary: modal enters. Secondary: backdrop dims. */
.backdrop {
  opacity: 0;
  background: rgba(0, 0, 0, 0.5);
  transition: opacity 300ms ease-out;  /* secondary — same duration, lower visual prominence */
}
.modal-open .backdrop { opacity: 1; }

.modal {
  transform: translateY(20px);
  opacity: 0;
  transition:
    transform 300ms cubic-bezier(0.0, 0.0, 0.2, 1),
    opacity 200ms ease-out;
}
.modal-open .modal {
  transform: translateY(0);
  opacity: 1;
}
```

```javascript
// Framer Motion — sidebar push as secondary action on main content
function Layout({ sidebarOpen }) {
  return (
    <div style={{ display: 'flex' }}>
      <AnimatePresence>
        {sidebarOpen && (
          <motion.aside
            initial={{ x: -280, opacity: 0 }}
            animate={{ x: 0, opacity: 1 }}       // primary action
            exit={{ x: -280, opacity: 0 }}
            transition={{ type: 'spring', stiffness: 300, damping: 30 }}
          />
        )}
      </AnimatePresence>

      <motion.main
        animate={{ marginLeft: sidebarOpen ? 280 : 0 }}  // secondary action
        transition={{ type: 'spring', stiffness: 300, damping: 30 }}
        // same spring settings so primary and secondary feel physically linked
      />
    </div>
  );
}
```

### When to Use / When to Avoid

**Use when:** Any modal, dialog, drawer, or overlay (backdrop dimming is mandatory for secondary action). Sidebars that affect layout. Notifications that update counters.

**Avoid when:** The secondary action is more complex to animate than the primary — at that point, simplify. Secondary actions must be simple and background-level.

---

## 9. Timing

### Core Concept

The number of frames an action takes determines its perceived weight, speed, and emotional quality. A slow action reads as heavy, deliberate, and significant. A fast action reads as light, sudden, or urgent. Timing is the single most important controllable variable in animation.

### UI/UX Translation

**Duration by element size and weight:**
The larger an element, the longer its animation should feel — because larger objects have more mass and take more time to move in the real world.

| Element | Duration | Rationale |
|---------|----------|-----------|
| Tap feedback (ripple, scale) | 100ms | Needs to be faster than human reaction (~150ms) — feels instant |
| Tooltip | 150ms | Small, lightweight, frequent |
| Hover state color change | 150–200ms | State change, not movement |
| Fade transition | 200ms | Medium — invisible UI layer swap |
| Page-level content fade | 200–250ms | Whole page feels heavier than component |
| Dropdown menu | 200ms | Moderate size, moderate mass |
| Modal / dialog | 300ms | Largest UI component class — feels weighty |
| Drawer / sidebar | 300ms | Slides full viewport height — heavy |
| Page transition (mobile) | 350–400ms | Native apps transition at ~350ms |
| Onboarding step | 400–500ms | Deliberate, significant navigation |

**Emotional pacing:**
- Fast (100–150ms): Snappy, energetic, immediate. Appropriate for feedback states (press, tap).
- Medium (200–300ms): Natural, responsive, comfortable. The majority of interactive UI.
- Slow (400–600ms): Deliberate, weighty, significant. Onboarding, page-level transitions, celebration states.
- Too slow (>600ms for most UI): Feels broken, stuck, or patronizing. Reserve for intentional "gravity" moments.

```css
/* Timing scale as design tokens */
:root {
  --duration-xs:  100ms;  /* tap feedback, ripple */
  --duration-sm:  150ms;  /* tooltip, badge, hover color */
  --duration-md:  200ms;  /* fade, dropdown, state change */
  --duration-lg:  300ms;  /* modal, drawer, panel */
  --duration-xl:  500ms;  /* page transition, onboarding */
}

/* Applied — correct timing per element type */
.tooltip       { transition: opacity var(--duration-sm) var(--ease-enter); }
.dropdown-menu { transition: opacity var(--duration-md) var(--ease-enter), transform var(--duration-md) var(--ease-enter); }
.modal         { transition: opacity var(--duration-lg) var(--ease-enter), transform var(--duration-lg) var(--ease-decelerate); }
```

### When to Use / When to Avoid

Timing applies to every animation. The rule: **when in doubt, go faster, not slower.** Users tolerate fast more than slow. A 200ms animation that you thought needed 300ms is still responsive; a 300ms animation that should be 200ms feels sluggish.

### prefers-reduced-motion

Reduce all durations to ≤100ms or use `0.01ms` to effectively disable:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## 10. Exaggeration

### Core Concept

Exaggeration amplifies the essence of an action to make it feel more real or expressive than literal representation would. A cartoon character doesn't open their eyes wide — they bug their eyes out. The exaggeration communicates "surprise" more effectively than a realistic wide-eyed expression.

### UI/UX Translation

In UI, exaggeration is the deliberate amplification of motion to create expressiveness, delight, or feedback clarity. It is the most brand-personality-sensitive principle — the appropriate level of exaggeration is entirely determined by the product's tone.

**The spring stiffness dial is the exaggeration control:**
- `stiffness: 400, damping: 30` → crisp, minimal overshoot (~2%) — professional, restrained
- `stiffness: 300, damping: 20` → moderate bounce (~5%) — modern, responsive
- `stiffness: 200, damping: 12` → bouncy, expressive (~15%) — consumer, playful
- `stiffness: 100, damping: 8`  → very bouncy, cartoon-like (~30%) — games, children's apps

**When exaggeration is appropriate:**
- **Satisfaction states:** Success animation on form submission (scale punch, confetti)
- **Error states:** Horizontal "shake" animation — the element moves rapidly left-right to signal rejection
- **Empty states:** A bouncing illustration element makes blank space feel inviting, not broken
- **Like/reaction buttons:** The heart/star "explodes" slightly on activation (scale(1.4) before settling to 1.0)
- **Gamification:** XP gains, achievement unlocks, level-up sequences

**When exaggeration is wrong:**
- Enterprise dashboards (financial data, medical records, admin tools)
- Checkout flows (users in a high-stakes purchase moment don't want bouncy confirmations)
- Error messages for critical failures (exaggerated animation on "your payment failed" is tone-deaf)
- Accessibility-critical contexts (exaggerated motion is a primary trigger for vestibular disorders)

```css
/* Error shake — exaggerated horizontal oscillation */
@keyframes shake {
  0%, 100% { transform: translateX(0); }
  10%       { transform: translateX(-8px); }
  30%       { transform: translateX(8px); }
  50%       { transform: translateX(-6px); }
  70%       { transform: translateX(6px); }
  90%       { transform: translateX(-3px); }
}
.field-error {
  animation: shake 500ms cubic-bezier(0.36, 0.07, 0.19, 0.97) both;
}
```

```javascript
// Framer Motion — exaggeration dial via spring stiffness
// Professional (minimal exaggeration)
const snappySpring = { type: 'spring', stiffness: 400, damping: 35 };

// Consumer (moderate exaggeration)
const bouncySpring = { type: 'spring', stiffness: 200, damping: 15 };

// Success state — scale punch (exaggerated squash and stretch)
<motion.div
  animate={showSuccess ? { scale: [1, 1.2, 0.95, 1.05, 1] } : {}}
  transition={{ duration: 0.5, ease: 'easeOut' }}
/>

// Like button — exaggerated activation
<motion.button
  whileTap={{ scale: 0.8 }}
  animate={isLiked ? { scale: [1, 1.4, 1] } : { scale: 1 }}
  transition={{ type: 'spring', stiffness: 300, damping: 10 }}
/>
```

### prefers-reduced-motion

Exaggeration is the most motion-intense principle after Squash and Stretch. Disable exaggerated animations entirely; replace with opacity-only feedback:

```css
@media (prefers-reduced-motion: reduce) {
  .field-error  { animation: none; border-color: var(--color-error); }
  .success-state { animation: none; }
}
```

---

## 11. Solid Drawing (Solid Design in UI)

### Core Concept

Solid Drawing means the animated character occupies three-dimensional space convincingly — weight, balance, anatomy, and perspective are consistent and believable. The character doesn't flatten, twist impossibly, or contradict its own geometry.

### UI/UX Translation

For UI, Solid Design means the **visual logic of the interface is internally consistent** — shadows, elevation, light sources, and depth relationships all follow the same implicit physical model.

**The three laws of Solid Design in UI:**

1. **Consistent elevation system:** Every element at elevation Z must appear visually above every element at elevation Z−1. Modal (z-50) must visually trump dropdown (z-30), which must trump card (z-10). If a dropdown visually appears beneath a modal but logically should override it — that's a Solid Design failure.

2. **Consistent light source:** All shadows on the page originate from the same implied light source (top-left or top-center). Mixing `box-shadow: 0 2px 4px` (light from top) with `box-shadow: 0 -2px 4px` (light from bottom) on different elements creates a physically incoherent scene. The eye registers this as "wrong" even if users can't articulate why.

3. **Z-depth matches visual priority:** Elements that are conceptually "above" others (focused, active, selected) should look physically above them. An active tab should visually read as being on top of the tab panel, not at the same level. Active nav items should appear elevated relative to inactive ones.

**Solid Design violations are why interfaces feel "cheap":**
- A card with `shadow-xl` floating over a modal backdrop → the card appears more elevated than the modal, breaking the z-system
- Inconsistent border-radius on the same conceptual component type (some cards at `rounded-lg`, others at `rounded-2xl`) → the components don't read as inhabiting the same design system
- Shadows pointing in different directions → the page has no physical coherence

```css
/* Solid Design — consistent z-elevation system */
:root {
  --shadow-card:    0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.04);
  --shadow-dropdown: 0 10px 20px rgba(0,0,0,0.10), 0 3px 6px rgba(0,0,0,0.06);
  --shadow-modal:   0 25px 50px rgba(0,0,0,0.20), 0 10px 20px rgba(0,0,0,0.10);

  /* All shadows: positive Y offset only — light always from top */
  /* Consistent ambient component + directional component pattern */
}

/* Z-index scale — elevation matches shadow scale */
.card       { box-shadow: var(--shadow-card);     z-index: 1; }
.dropdown   { box-shadow: var(--shadow-dropdown); z-index: 30; }
.modal      { box-shadow: var(--shadow-modal);    z-index: 50; }
.toast      { box-shadow: var(--shadow-dropdown); z-index: 60; } /* above modal */
```

### When to Use / When to Avoid

Solid Design is not a choice — it's a baseline requirement. Every UI must have a consistent elevation system and light source. The only question is how explicit to make it. Flat design (Material Design flat, iOS UIKit in "flat" mode) achieves Solid Design by removing shadows entirely — consistent zero elevation is still consistent.

---

## 12. Appeal

### Core Concept

Appeal is the quality that makes an audience want to watch something — the inherent interest, charm, or magnetism of a character or scene. It does not mean "cute" or "friendly." A villain can have appeal. A minimal abstract form can have appeal. Appeal means the design has a coherent, confident identity that draws attention and creates an emotional response.

### UI/UX Translation

**Appeal in UI is motion language matching brand personality.** An animation system that is internally consistent, appropriately expressive, and aligned with the product's identity has appeal. An animation system that is generic, borrowed, or inconsistent with the brand does not — even if each individual animation is technically correct.

**Brand personality → motion language mapping:**

| Brand Type | Timing | Easing | Spring | Scale |
|-----------|--------|--------|--------|-------|
| Corporate / Enterprise | Slow (300ms+), deliberate | ease-in-out, no spring | Minimal overshoot | No scale transforms |
| Professional SaaS | Medium (200ms), clean | ease-out / ease-in | Slight overshoot (damping 25+) | Subtle (0.97–1.03) |
| Consumer App | Responsive (150ms), lively | Spring-first | Moderate bounce (damping 18–22) | Expressive (0.95–1.08) |
| Social / Creator | Expressive (100–250ms), fun | Spring with bounce | High energy (damping 12–16) | Dramatic (0.85–1.2) |
| Luxury / Editorial | Very deliberate (400ms+), elegant | Custom slow ease | No spring (never bouncy) | None or opacity-only |
| Gaming / Gamified | Instant feedback + celebration | Mix (instant + spring) | Extreme bounce for rewards | Very dramatic |

**Delight moments have disproportionate impact on appeal:**
- **Empty states:** A bouncing illustration or subtle floating animation transforms "nothing here" from failure to invitation
- **Success confirmations:** A satisfying scale punch on form submission makes the user feel accomplished
- **Loading states:** A brand-aligned loading animation (not a generic spinner) reinforces identity during wait time
- **Onboarding transitions:** The care put into transition design signals the care put into the whole product

**Animation consistency is appeal.** All interactive elements should share the same spring configuration. All entrance transitions should use the same easing vocabulary. Users never consciously notice this consistency — but they feel its absence when it's missing.

```javascript
// Framer Motion — centralized motion config = animation appeal
// Define once, use everywhere
export const motionConfig = {
  // Brand: professional SaaS — restrained but alive
  spring: {
    interactive: { type: 'spring', stiffness: 320, damping: 28 },
    entrance:    { type: 'spring', stiffness: 260, damping: 24 },
    exit:        { duration: 0.15, ease: [0.55, 0.085, 0.68, 0.53] },
  },
  duration: {
    xs: 0.1,   // tap feedback
    sm: 0.15,  // tooltip
    md: 0.2,   // fade, dropdown
    lg: 0.3,   // modal, drawer
  },
};

// Empty state — delight moment that reinforces brand appeal
<motion.div
  animate={{ y: [0, -8, 0] }}
  transition={{
    duration: 2.5,
    ease: 'easeInOut',
    repeat: Infinity,
    repeatType: 'loop',
  }}
>
  <EmptyStateIllustration />
</motion.div>
```

```css
/* Luxury brand — appeal through restraint (no bounce, slow deliberate) */
.luxury-enter {
  animation: luxuryFadeIn 600ms cubic-bezier(0.16, 1, 0.3, 1) forwards;
}
@keyframes luxuryFadeIn {
  from { opacity: 0; transform: translateY(24px); }
  to   { opacity: 1; transform: translateY(0); }
}
/* Long duration + aggressive decelerate curve = weight + elegance */
```

### When to Use / When to Avoid

Appeal is not a specific technique — it's the coherence of all techniques together. It cannot be applied selectively. A product with high appeal has defined its motion language and applies it consistently. A product with low appeal has borrowed animations from different design systems, has no consistent spring configuration, and has motion that sometimes feels corporate, sometimes playful, with no logic.

### prefers-reduced-motion

Delight moments and appeal-driven animations are often the highest-motion elements. These should gracefully degrade — typically to opacity fades, or to static states:

```javascript
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

const emptyStateAnimation = prefersReducedMotion
  ? {}  // static — no floating animation
  : { animate: { y: [0, -8, 0] }, transition: { duration: 2.5, repeat: Infinity } };
```

---

## Motion Language System

A motion language system documents a product's animation personality as design tokens — the animation equivalent of a color palette or type scale. It ensures that all animations, regardless of who implements them, feel like they belong to the same product.

### Timing Scale

Define duration as named tokens, not raw milliseconds. These tokens are shared between design and engineering:

```css
:root {
  --motion-duration-xs:  100ms;   /* tap, ripple, instant feedback */
  --motion-duration-sm:  150ms;   /* tooltip, badge, hover color */
  --motion-duration-md:  200ms;   /* fade, dropdown, state change */
  --motion-duration-lg:  300ms;   /* modal, drawer, panel */
  --motion-duration-xl:  500ms;   /* page transition, onboarding */
}
```

```javascript
// As JavaScript tokens (for Framer Motion)
export const duration = {
  xs: 0.1,
  sm: 0.15,
  md: 0.2,
  lg: 0.3,
  xl: 0.5,
};
```

### Easing Vocabulary

Three easing contexts, each with one defined curve. Consistency means always using the correct curve for the correct context — never picking a different easing because it "looked good":

```css
:root {
  /* Enter: fast start, decelerates to a landing */
  --motion-ease-enter:       cubic-bezier(0.0, 0.0, 0.2, 1);

  /* Exit: slow start, accelerates away */
  --motion-ease-exit:        cubic-bezier(0.4, 0.0, 1, 1);

  /* Interaction: symmetrical ease for state changes */
  --motion-ease-interaction: cubic-bezier(0.4, 0.0, 0.2, 1);
}
```

### Spring Vocabulary

For Framer Motion projects, define spring presets as named constants:

```javascript
// motion-tokens.js
export const spring = {
  // Crisp — minimal overshoot. Use for professional SaaS.
  crisp: { type: 'spring', stiffness: 400, damping: 35 },

  // Standard — slight natural feel. Default for most UI.
  standard: { type: 'spring', stiffness: 300, damping: 26 },

  // Bouncy — noticeable overshoot. Consumer/social apps.
  bouncy: { type: 'spring', stiffness: 200, damping: 16 },

  // Snappy — very fast settle. Immediate feedback.
  snappy: { type: 'spring', stiffness: 500, damping: 40 },
};
```

### Documenting as Design Tokens (Tailwind)

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      transitionDuration: {
        'xs':  '100ms',
        'sm':  '150ms',
        // md already exists as 200ms in Tailwind
        'lg':  '300ms',
        'xl':  '500ms',
      },
      transitionTimingFunction: {
        'enter': 'cubic-bezier(0.0, 0.0, 0.2, 1)',
        'exit':  'cubic-bezier(0.4, 0.0, 1, 1)',
        'ui':    'cubic-bezier(0.4, 0.0, 0.2, 1)',
      },
    },
  },
};

// Usage in Tailwind classes:
// transition duration-lg ease-enter   (modal entering)
// transition duration-sm ease-exit    (tooltip exiting)
// transition duration-md ease-ui      (hover state change)
```

### The Motion Audit Checklist

Before delivering a UI with animations, verify:

- [ ] All enter animations use `ease-enter` (or spring with low damping)
- [ ] All exit animations use `ease-exit` (or a matching duration to enter)
- [ ] No animation uses `linear` unless it represents actual linear progress (progress bar)
- [ ] All interactive springs share the same stiffness/damping preset
- [ ] Modal duration ≥ 300ms; tooltip duration ≤ 150ms; tap feedback ≤ 100ms
- [ ] `prefers-reduced-motion` respected — all animations degrade gracefully
- [ ] Spring overshoot calibrated to brand personality (enterprise: near-zero; consumer: moderate)
- [ ] All shadows use the same Y-offset sign (consistent light source — Solid Design)
- [ ] Secondary actions (backdrop, content shift) are less prominent than the primary action (Staging)
- [ ] No animation exceeds 500ms for routine UI (reserve longer for onboarding/celebration)

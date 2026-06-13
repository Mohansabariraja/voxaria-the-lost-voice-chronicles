# Voxaria Accessibility Documentation

## Philosophy

Accessibility in Voxaria is not a feature layer added on top. It is a **design foundation**.

From the first line of code, Voxaria was built with the belief that every user deserves a full, immersive, and dignified experience — regardless of ability, motor control, visual acuity, or cognitive load. This is not just ethical design. It is core to Voxaria's rehabilitation mission.

> "A game that cannot be reached by the people it is built for has already failed."

---

## Voice Support

Voice interaction is a first-class feature in Voxaria.

### Implementation
- **Web Speech API** is integrated natively in the frontend
- Voice input is available on every quest screen and chat interface
- Voice commands are normalized before being passed to agents — supporting varied pace, volume, and speech patterns

### Features
| Feature | Detail |
|---------|--------|
| **Push-to-speak** | Simple button activates recording — no complex gestures required |
| **Continuous listening mode** | Optional always-on listening for users with motor limitations |
| **Visual feedback** | Animated waveform shows active recording state |
| **Tolerance for hesitation** | Extended silence timeout to support users rebuilding speech fluency |
| **Voice-first quest mode** | Entire quest can be navigated using only voice commands |

### Accessibility Agent Integration
The Accessibility Agent monitors voice interaction patterns. If a user repeatedly struggles with a voice prompt, the agent:
1. Automatically offers a text alternative
2. Notifies the Coach Agent to adjust encouragement tone
3. Logs the preference in Foundry IQ memory for future sessions

---

## Keyboard-Friendly Interaction

Every interactive element in Voxaria is fully keyboard-navigable.

### Standards
- All buttons, links, and form elements are reachable via `Tab` key
- Focus order follows logical reading order on every screen
- Custom keyboard shortcuts for core actions (start quest, replay prompt, submit answer)
- No focus traps — users can always exit any modal or overlay with `Escape`

### Implementation
```html
<!-- Example: Quest navigation button with ARIA -->
<button
  id="quest-start-btn"
  aria-label="Begin The Whispering Shore quest"
  aria-describedby="quest-difficulty-label"
  tabindex="0"
  class="quest-btn"
>
  Begin Quest
</button>
```

---

## Contrast and Readability

Voxaria's visual design exceeds WCAG 2.1 AA standards by default, with optional AAA mode.

### Contrast
| Mode | Contrast Ratio | Standard |
|------|---------------|----------|
| **Default (Dark Fantasy)** | 7.1:1 | WCAG AA |
| **High Contrast Mode** | 12.5:1+ | WCAG AAA |
| **Light Mode** | 6.8:1 | WCAG AA |

### Typography
- Default font: **Inter** — optimized for screen readability
- Minimum body text: **16px** (scales to 24px in large-text mode)
- Line height: **1.6** minimum across all text blocks
- Letter spacing adjusted for dyslexia-friendly reading on request

### User Controls
- Font size slider: Small → Medium → Large → Extra Large
- Background color selector: Dark fantasy / Neutral light / Pure white
- Text weight toggle: Normal / Bold
- All preferences stored in Foundry IQ memory for session continuity

---

## Simple Navigation

Cognitive load is minimized through intentional navigation design.

### Principles
- **One primary action per screen** — users are never overwhelmed with choices
- **Progress is always visible** — the XP bar and quest breadcrumb are persistent UI elements
- **No dead ends** — every screen has a clear path back or forward
- **Consistent layout** — navigation elements appear in the same position on every screen
- **Short interaction cycles** — quests are designed to complete in 5–10 minutes maximum

### Information Architecture
```
Home → Quest Selection → Quest Active → Result → Progress Dashboard
         ↑                                              ↓
         └──────────── (Continue / New Quest) ─────────┘
```

---

## Low-Cognitive-Load UX

Voxaria is designed to reduce cognitive strain — especially important for rehabilitation users.

### Strategies
| Strategy | Implementation |
|----------|---------------|
| **Progressive disclosure** | Show only what the user needs at each step — no information overload |
| **Chunked content** | Quest narratives broken into short, digestible paragraphs |
| **Predictable feedback** | Every user action produces immediate, clear feedback |
| **No time pressure** | Quests have no timers by default — users proceed at their own pace |
| **Error forgiveness** | Mistakes never end a session — the system always offers a path forward |
| **Reduced animation option** | Users can disable all motion with a single toggle (respects `prefers-reduced-motion`) |

---

## Inclusive Design Principles

Voxaria follows the seven principles of Universal Design:

| Principle | Application in Voxaria |
|-----------|----------------------|
| **Equitable Use** | Every quest accessible regardless of ability level |
| **Flexibility** | Voice, keyboard, touch, and click input all supported |
| **Simple and Intuitive** | Single-action screens, clear language, consistent layout |
| **Perceptible Information** | Visual, auditory, and haptic feedback for key events |
| **Tolerance for Error** | No permanent failure states — always a recovery path |
| **Low Physical Effort** | Keyboard-first, minimal clicks, voice available everywhere |
| **Size and Space** | Touch targets minimum 44x44px; large, clear interactive zones |

---

## Screen Reader Support

Voxaria is fully compatible with major screen readers (NVDA, JAWS, VoiceOver).

- **ARIA roles** applied to all custom components
- **Live regions** (`aria-live`) used for dynamic content updates (agent responses, XP changes)
- **Landmark regions** (`main`, `nav`, `aside`) correctly defined on every page
- **Image alt text** generated dynamically by the Accessibility Agent where needed
- **Skip-to-content link** available at the top of every page

---

## Accessibility Testing

| Test Type | Tool | Status |
|-----------|------|--------|
| Automated scan | axe-core | ✅ Integrated in CI |
| Keyboard navigation | Manual QA | ✅ All screens verified |
| Screen reader | NVDA + Chrome | ✅ Verified |
| Color contrast | Colour Contrast Analyser | ✅ AA / AAA pass |
| Reduced motion | CSS `prefers-reduced-motion` | ✅ Respected |
| Voice input | Web Speech API | ✅ All major browsers |

# Voxaria — Voice Physics Engine Documentation

## Overview

The Voice Physics Engine is Voxaria's core technical innovation: it transforms voice exercise parameters (breath amplitude, plosive spikes, pitch contour) into real-time Matter.js physics simulations. This makes the invisible mechanics of speech therapy **visible, tangible, and rewarding**.

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│               Web Audio API (browser)                    │
│   navigator.mediaDevices.getUserMedia({ audio: true })  │
│   AudioContext → AnalyserNode → getByteFrequencyData()  │
└──────────────────────────┬──────────────────────────────┘
                           │ amplitude[], pitchHz, rhythmBPM
┌──────────────────────────▼──────────────────────────────┐
│           VoxariaPhysicsEngine (frontend JS)             │
│   BreathPhysics | PlosivePhysics | PitchPhysics          │
│   FluidSim      | CombinedMode                          │
└──────────────────────────┬──────────────────────────────┘
                           │ Body.applyForce() / splines
┌──────────────────────────▼──────────────────────────────┐
│                   Matter.js 0.19                          │
│   Engine | Render | Runner | Bodies | Composite          │
│   Constraint | Events | Body | Vector                    │
└──────────────────────────┬──────────────────────────────┘
                           │ rendered to <canvas>
┌──────────────────────────▼──────────────────────────────┐
│           Physics Canvas Overlay (HTML5 Canvas)          │
│   160px height strip above chat input area               │
│   Transparent background over quest UI                   │
└─────────────────────────────────────────────────────────┘
```

## Physics Modes

### 🌬️ Breath Mode (`mode: "breath"`)

**Rehabilitation target**: Sustained phonation, breath support, vowel duration

**Technical implementation**:
- `AnalyserNode.getByteFrequencyData()` → average amplitude
- Threshold: `amplitude > 0.08` (adjustable via `physics_params.spawn_conditions`)
- Force applied: `Body.applyForce(ember, position, { x: amplitude * force_scale * 0.002, y: -amplitude * 0.0005 })`
- Objects: floating glider/ember, 3 floating platforms, goal zone
- Score: ember reaching goal zone = +5 points per crossing

**QuestAgent physics_params**:
```python
{
    "mode": "breath",
    "force_scale": 1.2,
    "target_duration_ms": 3000,
    "spawn_conditions": ["amplitude > 0.08"],
    "ui_label": "🌬️ Breath Physics Active",
    "instruction": "Speak steadily — your breath carries the ember"
}
```

---

### 💥 Plosive Mode (`mode: "plosive"`)

**Rehabilitation target**: Consonant articulation, plosive clarity (P/B/T/D/K/G)

**Technical implementation**:
- Plosive detected when `amplitude > impulse_threshold` (default 0.65)
- Also detects rapid amplitude *delta* (sudden spike vs. sustained sound)
- On detection: `Body.applyForce(projectile, position, { x: 0.08, y: -0.12 })`
- Objects: catapult base, projectile, silence-wall target
- Score: +10 per detected plosive above threshold

**QuestAgent physics_params**:
```python
{
    "mode": "plosive",
    "force_scale": 1.5,
    "impulse_threshold": 0.65,
    "spawn_conditions": ["amplitude_delta > 0.4"],
    "ui_label": "💥 Plosive Impulse Active"
}
```

---

### 🎢 Pitch Rollercoaster Mode (`mode: "pitch"`)

**Rehabilitation target**: Prosody, intonation variation, pitch range

**Technical implementation**:
- Dominant frequency estimated from FFT peak bin: `peakIdx / bufferLen → normalised 0..1`
- Pitch samples stored in rolling buffer (100 samples)
- Rolling ball's vertical position driven toward `targetY = (1 - pitch) * 130 + 10`
- Visual track: canvas-drawn cubic spline connecting pitch sample history
- Score: cumulative pitch range × track height achieved

**QuestAgent physics_params**:
```python
{
    "mode": "pitch",
    "force_scale": 1.0,
    "track_seed": 42,
    "sample_rate_ms": 80,
    "spawn_conditions": ["amplitude > 0.1"],
    "ui_label": "🎢 Pitch Rollercoaster Active"
}
```

---

### ✨ Fluid Sim Mode (`mode: "fluid"`)

**Rehabilitation target**: Breathing regulation, parasympathetic activation (calm-down)

**Technical implementation**:
- Breathing orb expands/contracts on 5-second inhale/exhale cycle
- 24 particles orbit the orb; their target radius tracks `breathPhase`
- Particle `r += (targetR - r) * 0.04` per frame (smooth lag)
- Not mic-driven by default (accessible without audio permission)
- Optional: mic amplitude overrides the cycle phase for biofeedback

---

### ⚡ Combined Mode (`mode: "combined"`)

**Rehabilitation target**: Full voice integration (Act III)

All three engines run simultaneously on a single canvas:
- Breath force applied to ember (left zone)
- Plosive impulse fires catapult (centre zone)
- Pitch rollercoaster runs (right zone)
- Score is the sum of all three engines

---

## Physics Parameters Schema

The `physics_params` object is emitted by `QuestAgent.get_opening()` and flows through the Orchestrator to the frontend's `/api/session/start` response:

```typescript
interface PhysicsParams {
  mode: "breath" | "plosive" | "pitch" | "fluid" | "combined";
  force_scale: number;           // multiplier for mic amplitude → force
  target_duration_ms?: number;   // breath sustain target
  impulse_threshold?: number;    // plosive detection threshold (0..1)
  track_seed?: number;           // deterministic seed for pitch track
  sample_rate_ms?: number;       // pitch sampling interval
  particle_count?: number;       // fluid sim particle count
  spawn_conditions: string[];    // human-readable trigger conditions
  ui_label: string;              // shown in physics overlay header
  instruction: string;           // shown to user below canvas
  description: string;           // internal documentation
}
```

## Lumira Mood ↔ Physics Integration

| Physics Event | Lumira Mood Delta |
|---|---|
| Quest started | +0 (baseline) |
| Message sent | +5 |
| Physics score > 50 | +8 |
| Mic amplitude > 0.3 | +5 |
| Challenge complete | +15 |
| Quest complete | +30 |

Lumira's visual state (wing span, flutter rate, glow color, particle trail) scales with the mood score (0–100). The Memory Agent persists mood across sessions.

## Fallback Mode

If `Matter.js` CDN fails to load, or if mic permission is denied, a canvas-only fallback activates:
- Pure canvas 2D rendering (no physics engine)
- Deterministic ember animation with simulated breath response
- Score continues to accumulate via text input responses
- All UI elements remain functional

This ensures zero-dependency accessibility — the app works without any external resources.

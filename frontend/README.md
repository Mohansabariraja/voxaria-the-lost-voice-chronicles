# Frontend — Voxaria

This directory contains the React / Next.js frontend application for Voxaria: The Lost Voice Chronicles.

## Tech Stack

- **Framework:** Next.js 14 (App Router)
- **Styling:** Tailwind CSS + custom design tokens
- **Animations:** Framer Motion
- **Voice Input:** Web Speech API
- **State Management:** Zustand
- **Data Fetching:** SWR

## Structure

```
frontend/
├── app/
│   ├── page.tsx              ← Home / Landing screen
│   ├── quests/
│   │   ├── page.tsx          ← Quest selection screen
│   │   └── [id]/page.tsx     ← Active quest screen
│   ├── progress/
│   │   └── page.tsx          ← Progress dashboard
│   └── layout.tsx            ← Root layout with accessibility context
├── components/
│   ├── QuestCard.tsx         ← Quest selection card
│   ├── AgentChat.tsx         ← Multi-agent chat interface
│   ├── VoiceInput.tsx        ← Voice input with waveform animation
│   ├── ProgressBar.tsx       ← XP and level progress bar
│   ├── MemoryPanel.tsx       ← Foundry IQ memory display
│   └── AccessibilityPanel.tsx ← Accessibility controls
├── hooks/
│   ├── useVoiceInput.ts      ← Web Speech API hook
│   ├── useMemory.ts          ← Foundry IQ context hook
│   └── useQuest.ts           ← Quest state management hook
├── styles/
│   └── globals.css           ← Global styles and CSS custom properties
└── public/
    └── assets/               ← Static images and icons
```

## Getting Started

```bash
npm install
npm run dev
# Runs on http://localhost:3000
```

## Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000/ws
```

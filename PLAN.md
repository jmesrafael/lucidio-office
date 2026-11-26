# Lucidio Office — Plan

A pixel-art isometric office where each character stands for one real system:
the bots, the ledger, the VPS, news, and backtests.
Target look: `assets/reference/office-target.png`.

## 1. Stack (lightweight, stunning)

| Layer | Choice | Why |
|---|---|---|
| Build | **Vite + TypeScript** | Instant dev server, tiny static build |
| Renderer | **PixiJS v8** (WebGL, falls back to Canvas) | Fast 2D sprites, about 200 KB gzipped, sharp pixel scaling |
| Effects | **pixi-filters** (glow, god-rays, bloom), used sparingly | Window light beams, lamp glow, monitor flicker |
| Art | **Pixel-art PNG layers + sprite sheets** (Aseprite or LibreSprite) | The art decides the look, not the engine |
| Data | Read-only JSON: Supabase view or a VPS `status.json` | No AI at runtime; the bubbles show real status |
| Hosting | Static site on Vercel (or served from the VPS) | No server code |
| **Total** | **1 page, about 300 KB of JS + art** | |

Rejected: Phaser (heavier, game features not needed), Three.js (3D is overkill),
React and the DOM (not good at pixel-perfect layering and lighting).

## 2. How to "look exactly like this"

The engine cannot create this art. So we build it in layers:

1. **Phase 1, plate mode (fast, exact look):** use the reference image as the background
   plate. On top of it, animate: speech bubbles, lamp glow pulse, monitor screen
   flicker, dust motes in the light beams, a blinking server LED, and a live whiteboard chart.
   The result looks identical to the image on day 1.
2. **Phase 2, cut-out:** split the plate into layers (floor and walls / furniture / people).
   Each person becomes their own sprite, so they can type, turn, and stand up.
3. **Phase 3, full sprites:** characters with walk cycles that move between desks
   (for example, a trader walks to the accountant when a trade closes).

Render rules: integer scaling only, `roundPixels`, nearest-neighbour filtering,
fixed 16:9 stage, letterboxed. A warm palette with a dark night-mode overlay.

## 3. Roster (from the first discussion)

| Zone | Characters |
|---|---|
| Trading floor | BB-CORE, T-CORE, I-CORE |
| Trainee desk | Paper bots (interns) |
| Research library | Backtester, Librarian (candles) |
| Back office | Accountant, Compliance |
| News desk | News analyst, Intel analyst |
| Server room | IT / sysadmin |
| Front desk | Investor relations |
| Corner office | Boss (owner) |
| **Total: 7 zones** | **13 characters** |

## 4. Data flow

```
bots / ledger / VPS  ->  office_status (read-only view or status.json, every 30-60 s)
                     ->  office page polls it  ->  bubble text + desk lamp + server LED
```

The page is display only: it has no trade buttons and no write access.

## 5. Folder layout

```
lucidio-office/
  assets/reference/      target image(s)
  assets/plate/          background plate + layers
  assets/sprites/        character sheets
  src/main.ts            Pixi app bootstrap
  src/scene/             office scene, zones, props
  src/actors/            character + bubble classes
  src/data/              status polling + mock data
  public/
```

## 6. Milestones

| # | Step | Output |
|---|---|---|
| M1 | Scaffold Vite + Pixi, load the plate, scale it pixel-perfect | Static office on screen |
| M2 | Bubbles + lamps + flicker + light beams, using mock data | A "living" office |
| M3 | Status feed (read-only) wired to real systems | Real bubbles |
| M4 | Cut-out layers + per-person sprites | Animated people |
| M5 | Deploy | URL |
| **Total** | **5 milestones** | |

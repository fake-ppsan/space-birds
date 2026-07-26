# 🐦 Space Birds

A physics-based destruction game inspired by Angry Birds, built from scratch in **Python** using **Pygame** and **Pymunk**.

---

## Features

- Physics-based destruction
- Three unique bird classes
- Breakable materials
- TNT with explosion physics
- Enemy variants
- Dynamic camera system
- Launch trajectory preview
- Bird trails
- Material-specific particle effects
- Sound effects
- Score system
- Eight playable levels

---

## Controls

| Key | Action |
|------|--------|
| Mouse | Aim & launch |
| R | Restart level |
| Esc | Exit Game |
| Esc(in game) | Pause the Game |
| Enter | Continue after winning |
| E | Special ability for birds |

---

## Built With

- Python
- Pygame
- Pymunk

---

## Screenshots

*(Add gameplay screenshots or GIFs here later.)*

---

## Current Version

**v2.0.0-alpha1 – UI Framework**

Started development of the V2.0.0 user interface system.

Changes:
- Added reusable Button class with:
  - Hover color interpolation
  - Hover scaling animation
  - Press animation
  - Callback support
- Added generic Menu base class.
- Implemented Main Menu.
- Implemented Pause Menu.
- Added menu state management.
- Replaced ESC quit with pause functionality.
- Added menu navigation architecture for future menus.
- Fixed asset loading issues by correcting path handling.
- Fixed restart/next-level menu reappearing by introducing a launch flag.

This commit lays the foundation for the complete UI overhaul planned for V2.0.0.

---

## Roadmap

### Version 1.x
- Bug fixes
- Gameplay balancing
- Performance improvements

### Version 2.0
- Space-themed gameplay
- Planet gravity mechanics
- Additional birds
- New enemies
- Level editor
- Campaign expansion

---

## Project Status

🟢 Active Development

Space Birds is an ongoing personal project and will continue to receive updates.

---

Made with ❤️ using Python.

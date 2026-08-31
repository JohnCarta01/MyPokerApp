# MyPokerStats Technical Status

This project is a Python and C++ poker-analysis application that parses hand-history files, stores structured game data, calculates player tendencies, and presents insights through a desktop-style NiceGUI interface.

---

## Current status

The project has moved from a single Streamlit prototype to a NiceGUI-based desktop app architecture.

- Main desktop entry point: [main.py](main.py)
- Page modules: [pages/home.py](pages/home.py), [pages/game.py](pages/game.py), [pages/oppo.py](pages/oppo.py), [pages/ai.py](pages/ai.py), [pages/train.py](pages/train.py)
- Native app launch is enabled with NiceGUI desktop mode.
- The app is organized by feature page instead of a single all-in-one screen.
- The AI Coach page runs the external Gemini-backed script asynchronously and displays loading/error states directly in the UI.

---

## Application structure

### Core folders

- [parser/](parser/) contains the hand-history parsing logic.
- [core/](core/) is reserved for the C++ stats and database engine work.
- [data/](data/) contains sample poker hand-history files.
- [database/](database/) is reserved for SQLite database files and related database logic.
- [reports/](reports/) is intended for generated reports or exported analysis output.
- [ai/](ai/) is the newer AI analysis layer for model-backed poker review and coaching.

### GUI layer

The desktop front end is now built with NiceGUI and split per feature area:

- Home dashboard
- My Game Analysis
- My Oppo Analysis
- AI Coach
- Training Ground

The UI is intentionally modular so each screen can evolve independently without requiring a single large app file.

---

# Database schema

## Tables

### Tournaments

- tournament_id (TEXT, PRIMARY KEY)
- buy_in (REAL)
- rake (REAL)
- size (INTEGER)
- my_finishing_place (INTEGER)

### Hands

- hand_id (TEXT, PRIMARY KEY)
- tournament_id (TEXT, FOREIGN KEY)
- ante (INTEGER)
- small_blind (INTEGER)
- big_blind (INTEGER)
- board (TEXT)
- total_pot (INTEGER)

### Player_hand_stats

- hand_id (TEXT, FOREIGN KEY)
- player_name (TEXT)
- chips_won (INTEGER) - can be positive or negative
- vpip (INTEGER/BOOLEAN) - 1 if voluntarily put chips in pre-flop, 0 if folded or checked
- pfr (INTEGER/BOOLEAN) - 1 if raised pre-flop, 0 otherwise
- saw_showdown (INTEGER/BOOLEAN) - 1 if player reached showdown stage

---

# Project overview

MyPokerStats is structured as a small hybrid project for poker hand-history analysis and performance coaching.

- The parser extracts metadata and basic tournament details from text hand histories.
- The database layer is intended to store tournament and player-level statistics.
- The C++ core remains a future home for more advanced stats computation.
- The app layer is now a NiceGUI native desktop interface for the end-user experience.

## Current working parser status

The Python parser currently supports:

- reading a hand-history text file,
- resolving a sample report file from the project root,
- extracting the tournament ID,
- extracting buy-in and rake values,
- extracting the date and time from the first line of the report.

The parsing layer is still being expanded to cover more complete hand-action extraction and deeper statistics.

## Current working AI status

The AI Coach flow is working in principle and can call the Gemini-backed analysis script.

- the request runs asynchronously so the UI remains responsive,
- the app shows a loading state,
- it surfaces configuration problems such as missing API keys directly in the interface,
- the result is displayed in the AI output panel once the call finishes.

---

# Roadmap

## Completed or in progress

- NiceGUI desktop app scaffold
- modular page-based navigation
- AI Coach loading/error UX
- native desktop launch configuration
- parser metadata extraction and file handling

## Next to be implemented

- full hand-history parsing beyond the first-line tournament metadata
- C++ stats engine for VPIP, PFR, aggression, ROI, and other player analytics
- richer analysis pages for self-analysis, opponent analysis, and AI coaching

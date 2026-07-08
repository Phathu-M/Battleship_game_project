# Battleship Networked Game

A two-player, network-based Battleship game built for the CSC1011H course project (University of Cape Town, 2023), developed in the role of a "development team" for a fictional client, Ten Eleven Games.

The system uses a client-server socket architecture: a Python game server manages game state (ship placement, moves, scoring), while clients connect over the network to play as one of two roles — **Captain** or **General**. The project evolved through several stages: a text-based client, low/high-fidelity GUI prototypes, and a final PyQt5-based graphical client.

## Features

- Two-player gameplay over TCP sockets, with a dedicated game server handling ship placement, move validation, and scoring
- Text-based client (proof of concept) for playing over the network from the terminal
- GUI client built with PyQt5, including:
  - Server connection panel
  - Interactive game board
  - Live scoreboard for both roles
  - Feedback/messages panel
  - "How to Play" help screen and "Play Again" flow
- Networking handled in a background `QThread` so the GUI stays responsive while waiting for server messages
- Individually implemented "Nerd Zone" enhancements by each team member (see final report for details)
- **Clickable game board** (added post-submission): the board is a 6x6 grid of buttons — clicking a cell fires a shot directly, replacing the original "type in a move + Play button" input from the version submitted for the final report

## Project Structure

```
Battleship_game_project/
├── README.md
├── src/
│   ├── GameIni.py                  # Game configuration (port, buffer size, board size)
│   ├── GameServer.py               # Base networking/logging functionality for the server
│   ├── BattleShipGameServer.py     # Full Battleship game server (ship placement, moves, scoring)
│   ├── GameClient.py               # Base networking/logging functionality for clients
│   ├── BattleShipTextClient.py     # Text-based client (Assignment 6)
│   ├── gcontrol.py                 # QThread wrapper handling the client's network receive loop
│   └── battleship_gui_client.py    # Current/final GUI client — clickable board, "Play Again" dialog
├── archive/
│   ├── game.py                  # Earlier GUI iteration
│   ├── game1.py                 # Earlier GUI iteration — reflects roughly what was submitted for the final report
│   └── gamegui.py               # Earlier GUI iteration
├── images/
│   ├── low_prototype.jpg       # Low-fidelity (paper) prototype sketch
│   └── highproto.png            # High-fidelity GUI prototype mockup
└── docs/
    ├── projectplan.pdf                    # Initial project/work plan
    ├── Battleship Project Report.pdf      # Final project report
    └── Questionnaire *.pdf                # User testing questionnaires and results
```

## Requirements

- Python 3
- [PyQt5](https://pypi.org/project/PyQt5/) — used by the GUI clients

Install dependencies:

```bash
pip install PyQt5
```

## Running the Game

1. **Start the server** (from within `src/`):
   ```bash
   cd src
   python3 -c "from BattleShipGameServer import BattleShipGameServer; s = BattleShipGameServer(); s.accept_clients()"
   ```
   The server listens on port `12345` and waits for two clients to connect.

2. **Start two clients** (also from within `src/`) — either the text-based client:
   ```bash
   python3 BattleShipTextClient.py
   ```
   or the GUI client:
   ```bash
   python3 battleship_gui_client.py
   ```
   When prompted, enter the server's hostname/IP to connect. One client is assigned the role of **Captain**, the other **General**.

3. Take turns firing shots at the opponent's board coordinates until one player wins (or the game ties).

## Development Process

This project was built incrementally across five milestones, each with its own project plan, deliverable, and deadline:

| Stage | Deliverable |
|---|---|
| 1 | Project plan & task breakdown |
| 2 | Text-based client (proof of concept) |
| 3 | Low/high-fidelity GUI prototype |
| 4 | Final system alpha (server connection, threaded play loop) |
| 5 | Final system beta + individual "Nerd Zone" enhancements |

Full details on planning, design decisions, messaging protocol, and user testing results are documented in [`docs/Battleship Project Report.pdf`](docs/Battleship%20Project%20Report.pdf).

## Notes

- `GameIni.py`, `GameServer.py`, `BattleShipGameServer.py`, and `GameClient.py` were provided as course starter/base code (server logic and networking primitives); the client implementations, GUI, and enhancements are original work for this project.
- `battleship_gui_client.py` is the current, most complete GUI client and the one to run. It was revised after the course ended to make the board fully clickable instead of requiring manual move entry, so it looks slightly different from the screenshots/description in the final report.
- `game.py`, `game1.py`, and `gamegui.py` are earlier iterations kept for history — `game1.py` reflects roughly what was submitted for the final report.
- This was originally a university coursework project completed before I maintained a GitHub history; it's uploaded here to preserve and showcase the work.
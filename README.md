# MACMask

## How It Works

MACMask is designed as a network identity automation tool — essentially a lightweight background service that monitors your connection, detects downtime, and cycles your MAC address to restore connectivity with minimal human intervention.

While early versions require manual triggering, the long-term goal is a fully automated workflow that keeps your connection active without repeated typing or clicks.

### v1 – Basic downtime handling

- Detects downtime or disconnection events.
- Monitors your current network connection using nmcli connection show.
- Temporarily randomizes the MAC address of the active interface.
- Attempts to reconnect.
- Human interaction required: manually hit “Connect Now” if prompted.

**Focus**: basic automation of MAC cycling, no reasoning or analysis.

### v2 – Downtime “reasoning”

- Adds heuristic reasoning about why a connection dropped (e.g., per-device network limit reached).
- Could optionally integrate with a lightweight LLM for smarter guesses.
- Limitation: offline devices can’t query external APIs, so reasoning may be limited.
- Still works with nmcli for connection detection and MAC randomization.

**Focus**: intelligent decision-making, moving closer to full automation.

### v3 – Automated UI interaction (experimental)

- Attempts to automate interaction with network prompts (e.g., “Connect Now”) using AutoHotkey scripts.

**Goal**: remove the need for manual clicks entirely.

- **! Challenges**:
    - Window layouts, OS versions, and UI variations make universal automation difficult.
    - May require environment-specific scripts or API hooks.

**Focus**: complete hands-off operation, experimental stage.

## Key Notes

1. MACMask is designed to be background-friendly, even if v1 starts manually.
2. Integrates with NetworkManager safely — it does not bypass system security.
3. Primary goal: repeatable, predictable MAC cycling with minimal human intervention, giving you a mostly automated “network watchdog” experience.
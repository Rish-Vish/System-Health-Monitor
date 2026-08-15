# System Health Monitor

A small Python CLI tool that watches your Mac's CPU, RAM, disk, and network in real time, logs everything to a CSV, and fires off native macOS notifications when things get hot.

Built as a weekend utility for myself, but useful for anyone who wants a lightweight, always-on view of their machine without opening Activity Monitor.

## What it does

- Reads live system metrics every 5 seconds
- Renders them in a clean terminal dashboard with ASCII progress bars
- Logs each snapshot to `health_log.csv` with a timestamp — so you can chart usage over time later
- Fires a native macOS notification when CPU > 85% or RAM > 80%

## What the dashboard looks like

```
╔══════════════════════════════════════════════════════╗
║           🖥️  SYSTEM HEALTH MONITOR                  ║
╠══════════════════════════════════════════════════════╣
║  🕐 Time        : 2025-11-14 09:32:17                ║
╠══════════════════════════════════════════════════════╣
║  💻 CPU         : [████████░░░░░░░░░░░░] 42%         ║
║  🧠 RAM         : [██████████░░░░░░░░░░] 51%         ║
║  💾 Disk        : [████████████░░░░░░░░] 63%         ║
╠══════════════════════════════════════════════════════╣
║  📤 Net Sent    : 218.4 MB                           ║
║  📥 Net Recv    : 1024.7 MB                          ║
╠══════════════════════════════════════════════════════╣
║  ✅ STATUS      : All systems normal                  ║
╚══════════════════════════════════════════════════════╝

  Logging to health_log.csv — refreshes every 5s
  Press Ctrl+C to stop.
```

## Tech

- **Python 3**
- **psutil** — reads OS-level metrics (CPU, RAM, disk, network)
- **csv / datetime / os** — logging + timestamping
- **osascript** — triggers native macOS notifications (macOS-only, unfortunately)

## Requirements

- macOS (Linux/Windows would need a different notification path)
- Python 3.8+
- `psutil`

## How to run

```bash
# 1. Clone
git clone https://github.com/Rish-Vish/System-Health-Monitor.git
cd System-Health-Monitor

# 2. Install the one dependency
pip3 install psutil

# 3. Run
python3 monitor.py
```

Ctrl+C to stop. Every reading is appended to `health_log.csv` in the same directory.

## Tunable thresholds

Edit the top of `monitor.py`:

```python
CPU_THRESHOLD = 85     # notify above this %
RAM_THRESHOLD = 80
CHECK_INTERVAL = 5     # seconds between readings
LOG_FILE = "health_log.csv"
```

## Contents

```
├── monitor.py         # Everything — metrics, logging, alerts, dashboard
├── README.md
└── .gitignore
```

## What I took away

- How to pull OS-level metrics in Python via `psutil` — you get a lot for very few lines of code.
- How macOS lets you trigger native notifications from a shell one-liner (`osascript`), which is a nice escape hatch when you don't want to build a full desktop app.
- That a good CLI dashboard is 20% metrics and 80% making the output pleasant to look at — the ASCII bars and status flags made the tool something I'd actually leave running.

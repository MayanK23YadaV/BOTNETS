# Botnet Simulation Framework

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Security: Localhost Only](https://img.shields.io/badge/Security-Localhost%20Only-green.svg)](https://github.com)

A safe, local-only, framework to study botnet Command & Control (C2), bot client behavior, and common persistence/stealth techniques. All operations run on `127.0.0.1` with controls and simulated behaviors.
## Features (Implemented)

- **Centralized C2 server (TCP, localhost only)** with bot registration, heartbeat handling, command dispatch, and basic statistics.
- **Bot client** that connects to the C2, registers, sends heartbeats, listens for commands, executes only safe demo commands, and returns responses.
- **Encryption utilities** using Fernet-based symmetric encryption and message hashing wrapped by a protocol layer.
- **Safety controller** with checks for time/resource limits and educational consent; virtual-environment and network isolation checks are logged and designed to pass for demos.
- **Modular demonstrations** of persistence and stealth techniques (simulation only, no system changes): Windows/Linux persistence, process masquerading, encrypted communication, traffic mimicking, DGAs, and anti-analysis examples.
- **Demo scripts** for a complete lifecycle, stealth analysis, and attack simulation (localhost-only, bandwidth/time limited, simulated DDoS).

## Requirements

- Python 3.8+
- OS: Windows, Linux, or macOS
- Localhost networking enabled

Python dependencies (from `requirements.txt`):

```text
cryptography>=41.0.0
psutil>=5.9.0
PyYAML>=6.0
requests>=2.31.0
colorama>=0.4.6
tabulate>=0.9.0
```

## Project Structure

```
botnet_education_demo/
├── main.py                 # Entry point and interactive menu
├── config.yaml             # Configuration and safety settings
├── utils.py                # Logging, encryption, config, safety, protocol
├── bot_client.py           # Educational bot client
├── c2_server/
│   └── c2_server.py        # Educational C2 server
├── bot_modules/
│   ├── execution.py        # Safe command execution handler
│   ├── persistence.py      # Simulated persistence techniques
│   └── stealth.py          # Stealth / evasion demonstrations
└── demos/
    ├── botnet_lifecycle.py # End-to-end lifecycle demo
    ├── stealth_techniques.py# Stealth techniques demo
    └── attack_simulation.py # Coordinated attack simulation (safe)
```

## Quick Start

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Optional checks
python main.py --system-check
python main.py --config-check

# Interactive menu
python main.py
```

Shortcut commands:

```bash
# Run demos directly
python main.py --demo lifecycle
python main.py --demo stealth
python main.py --demo attack

# Run individual components
python main.py --component c2
python main.py --component bot
```

## How The System Works

### Utilities (`utils.py`)

- `EducationalLogger`: Configures console and file logging with educational context.
- `EncryptionManager`: Fernet-based encryption/decryption, SHA-256 hashing.
- `ConfigurationManager`: Loads `config.yaml` (or defaults) and validates safety.
- `SafetyController`: Performs safety checks (virtual env, network isolation, time, resources). The demo defaults are safe for local use; some checks are designed to always pass for educational flow while still logging context.
- `MessageProtocol`: Creates/parses messages with optional encryption and hashing. Message types used: `register`, `heartbeat`, `command`, `response`, `update`.

### C2 Server (`c2_server/c2_server.py`)

Purpose: Accept localhost-only TCP connections from bots, register them, receive heartbeats, send commands, and track simple stats.

Key functions and how to use:

- `start_server()`
  - Starts the server on `127.0.0.1:<port>` from `config.yaml`.
  - Spawns threads for accepting connections, processing the command queue, and safety monitoring.
- `stop_server()`
  - Sends a `shutdown` command to connected bots and closes sockets.
- `send_command_to_bot(bot_id, command_type, parameters=None)`
  - Sends a single command (see command list in Execution Handler below) to a specific bot.
- `broadcast_command(command_type, parameters=None)`
  - Sends a command to all connected bots; returns number of bots targeted.
- `queue_command(target, command_type, parameters=None)`
  - Adds a command to the internal queue, where `target` is a `bot_id` or `'all'`.
- `get_server_status()`
  - Returns server runtime, counts, and per-bot timestamps/status.

Run it directly:

```bash
python main.py --component c2
# Type 'status', 'command', 'broadcast', 'stop' in the C2 prompt
```

### Bot Client (`bot_client.py`)

Purpose: Connect to the C2, register, send periodic heartbeats, receive commands, execute safe educational actions, and return responses.

Key functions and how to use:

- `start_bot()`
  - Performs safety checks, connects to `127.0.0.1:<port>`, registers, and starts threads for heartbeats, command listening, and safety monitoring.
- `stop_bot()`
  - Stops threads, closes the socket, and performs module cleanups.
- `get_bot_status()`
  - Returns current runtime, heartbeat time, and capabilities.
- `demonstrate_capabilities()`
  - Runs a local, safe showcase of persistence (simulated), stealth, and available commands.

Run it directly:

```bash
python main.py --component bot
# Or: python bot_client.py  (interactive mini-CLI)
```

### Command Execution (Safe) (`bot_modules/execution.py`)

The C2 issues commands that the bot executes safely. Implemented commands:

- `system_info`: Platform, CPU/memory/disk summary, Python/version info.
- `network_info`: Interfaces, connections count, IO counters (safe view).
- `process_list`: Top processes by CPU (limited list).
- `directory_list`: Lists safe paths only (`current`, `documents`, `temp`).
- `ping_test`: Pings `127.0.0.1` only.
- `demo_ddos`: Simulated localhost DDoS (time/bandwidth-limited, no flooding).
- `educational_message`: Displays predefined educational guidance.

Each command returns a structured JSON response with `success`, `message`, and `data`.

### Persistence (Simulated) (`bot_modules/persistence.py`)

Demonstrates, via logs only:

- Windows: Run keys, scheduled tasks, service installation (simulated).
- Linux: Cron, systemd, profile modification (simulated).
- Cross-platform: Fileless execution and obfuscation examples (simulated).

No actual system changes are performed.

### Stealth Techniques (Simulated) (`bot_modules/stealth.py`)

Demonstrates, via logs/prints:

- Process masquerading and basic injection methods (conceptual).
- Encrypted communication with Fernet demo.
- Traffic mimicking (headers, timing), domain fronting examples (conceptual).
- Domain Generation Algorithms (date/dictionary/math based).
- Anti-analysis ideas (VM/sandbox/debugger indicators) and environment profiling.

### Demos (`demos/`)

- `botnet_lifecycle.py`: Starts a C2 server, creates several bots, registers them, broadcasts safe commands, demonstrates persistence/stealth, and performs cleanup. Saves `educational_botnet_lifecycle_report.txt`.
- `stealth_techniques.py`: Walks through stealth techniques with defensive notes. Saves `educational_stealth_defense_guide.txt`.
- `attack_simulation.py`: Safe localhost-only scenarios including simulated DDoS, data collection, lateral movement reconnaissance, and multi-vector coordination. Saves `educational_attack_simulation_report.txt`.

## Configuration (`config.yaml`)

Key options (defaults applied if file is absent):

- `server.host`: Must remain `127.0.0.1`
- `server.port`: Default `8888`
- `safety.max_runtime_minutes`: Default `30`
- `safety.resource_limits`: CPU/memory/network educational limits
- `education.demonstration_mode`: Controls warnings and consent prompts

## Security & Safety

- Localhost-only networking; no external targets allowed by the bot.
- Safety checks for runtime and resources; emergency shutdown available.
- Educational-only simulations for persistence and stealth; no system changes.
- Logging to `educational_botnet.log` for analysis.

## License

MIT License. See `LICENSE` (if present) or include MIT terms alongside distribution.

## Legal/Ethical Use

For educational and authorized research/training only. Do not use on systems or networks without explicit permission.
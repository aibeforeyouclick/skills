---
name: env-preflight
description: Use before any long or heavy local run (rendering a video, ComfyUI generation, large installs) to check the machine is ready. Read-only - checks disk, Python venv and torch, node/npx, ffmpeg, GPU driver and NVENC, free ports, and returns green/yellow/red with one line per finding. Trigger on "check the environment", "preflight", "before we render", "why is this slow/failing".
---

# env-preflight: is this machine ready? (read only)

Installs nothing, updates no driver, changes no setting. Reports only.

## Checks (PowerShell; bash equivalents work the same way)
| Check | Command | Green | Yellow / red |
|---|---|---|---|
| Disk | `Get-PSDrive C` | over 20 GB free | yellow under 20, red under 5 |
| venv | `<venv>\Scripts\python.exe -c "import torch;print(torch.__version__, torch.cuda.is_available())"` | runs | red if the venv is missing |
| torch | same command | `True` | yellow if `False` / CPU only (runs, slowly) |
| node | `node -v; npx --version` | present | red if the project needs it |
| ffmpeg | `Get-Command ffmpeg,ffprobe` | present | yellow |
| GPU | `nvidia-smi --query-gpu=name,driver_version,memory.used,memory.total --format=csv` | found, VRAM free | yellow if VRAM use is high |
| NVENC | `ffmpeg -hide_banner -encoders`, then a 1-second test encode with `-c:v h264_nvenc` | works | yellow: "NVENC doesn't work, render on CPU" (a driver older than the ffmpeg build's NVENC API is a common cause) |
| Ports | `Get-NetTCPConnection -LocalPort 8188` (ComfyUI; adjust) | free | yellow if taken; say who holds it |
| Telemetry | `$env:DO_NOT_TRACK` and the tool's own opt-out variable | 1 | set it for the run |

List your venvs once in the skill or a project note (for example `<project>\.venv` CPU-only, `<comfyui>\venv` with CUDA), so the check knows where to look.

## Output
One line per check (✅ / ⚠️ / ❌ + the value) and a summary line: **green** (go) / **yellow** (go, with a stated limit) / **red** (don't start, and why). One red = red overall.

## Limits
Driver updates, installing torch or ffmpeg, or changing PATH are suggestions to the user, not actions. Never print secrets.

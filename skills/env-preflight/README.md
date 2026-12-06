# env-preflight

A read-only "is this machine ready?" check before a long local run: a video render, a ComfyUI batch, a big install. The agent checks disk, the Python venv and whether torch sees CUDA, node, ffmpeg, the GPU and whether NVENC actually encodes, and whether the port you need is free. You get one line per check and a single green / yellow / red.

It installs nothing and changes nothing. Fixes are suggestions for you.

## Why
Our renders failed or crawled for boring reasons: a venv with CPU-only torch, an NVENC encoder that ffmpeg lists but the driver can't run, a port held by yesterday's ComfyUI. Ten seconds of checks beat an hour-long render that falls back to CPU.

## Requirements
- Windows PowerShell (the commands translate directly to bash on Linux).
- Optional: NVIDIA driver with `nvidia-smi`, ffmpeg.

## Install
```bash
cp -r skills/env-preflight ~/.claude/skills/
```

## Example (illustrative, shaped like a real run)
> **You:** Preflight before we render.

```text
✅ Disk C: 212 GB free
✅ venv shorts\.venv: torch 2.5.1
⚠️ torch CUDA: False (CPU only, runs slowly)
✅ node v22.17.0, npx 10.9
✅ ffmpeg / ffprobe found
✅ GPU GeForce GTX 1080 Ti, 1.2 / 11 GB used
⚠️ NVENC: listed, test encode failed -> render on CPU
✅ Port 8188 free
YELLOW: go, but the render will use the CPU (torch CPU-only, NVENC unavailable)
```

## Picture
Text-only skill; the check list above is its output.

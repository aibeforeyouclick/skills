# Running an open-source agent on a home PC without handing it the PC

How we run an open-source agent framework ([Hermes Agent](https://github.com/NousResearch/hermes-agent), pinned version, auto-update off) on a second Windows PC that also does other work (a GPU render queue), so that a prompt injection in something it reads can't turn into admin rights, a published post or a leaked key. The model runs on a different PC and is reached over a loopback-only SSH tunnel.

This is the pattern and two small scripts, not a product. Adapt the paths.

```
 GPU PC                                         Agent PC
 ┌─────────────────────┐   reverse SSH (-R)    ┌──────────────────────────────────────────┐
 │ Ollama 127.0.0.1:11434 ├────────────────────► 127.0.0.1:11500 (loopback only)         │
 └─────────────────────┘   ollama-tunnel.ps1   │  user "agent" (standard, no admin)       │
                                               │   ├─ writes: its home, vault, logs, work │
                                               │   ├─ read-only: inbox, scripts, config   │
                                               │   ├─ no access: private folders          │
                                               │   └─ gateway + cron on 127.0.0.1 only    │
                                               │  admin: owns the runner and the scripts  │
                                               └──────────────────────────────────────────┘
```

## 1. A separate, standard Windows user
- The agent runs as its own local **standard** user. Its password lives in your password manager and in Task Scheduler, nowhere else; no agent ever needs it.
- Grant it **Log on as a batch job** (`SeBatchLogonRight`) and nothing else, so a scheduled task can start it. Export `secedit` before and after; the diff should be that one line.
- Admin starts the agent through a fixed scheduled task that runs an admin-owned script the agent can read but not change.

## 2. OS-level write denies (`deny-write.ps1`)
Windows data drives often give "Authenticated Users: Modify" to everyone. If the agent can edit a script that admin runs (a render worker, a Python install, a tool's updater), that is a path from the agent to admin.
- **Deny write on the whole data drive** for the agent user, inherited, then an **explicit allow** (Modify) on its own folders only. An explicit allow beats an inherited deny.
- **Deny write** on the system-drive folders that broad groups can write and admin runs code from: check `C:\ProgramData`, `C:\Users\Public`, `C:\Windows\Temp` and vendor folders under `Program Files (x86)` and `ProgramData`.
- **Full deny (no read)** on private folders: family photos, backups, downloads.
- **Read-only** for the agent on its own inputs and on the folder its cron scripts run from, so it can't rewrite its inputs or plant a script that gets a shell around the approval prompts. Same for its config file and `.env`.
- Use the .NET rule in `deny-write.ps1`, not `icacls /deny user:(W)`: icacls adds SYNCHRONIZE to a write deny, which breaks every file **read** for that user (found the hard way).
- Back up ACLs first (`icacls <path> /save`), and keep the undo next to the change: `icacls <path> /remove:d <user>`.
- Verify **as the agent user**: a write and a read test in each place, logged.

## 3. Turn off what you don't need
In the agent's config, switch off whole toolsets you don't use: browser and computer control, image, video and TTS generation, anything that creates hosted identities or installs plugins and MCP servers by itself. Keep shell and code execution behind manual approval, and set scheduled (cron) runs to **deny** them outright.

## 4. Loopback only
- The agent's gateway (its scheduler and local API) listens on `127.0.0.1`. Check with `netstat -ano`.
- The model comes over a **reverse SSH tunnel** from the GPU PC (`ollama-tunnel.ps1`): nothing new listens on the LAN or the VPN. On the agent PC, sshd must not set `GatewayPorts yes`.
- Admin UIs, if any, bind to localhost or the VPN interface, never `0.0.0.0`.

## 5. Narrow, checkable jobs
- Each scheduled job starts with a **gate script** (deterministic code) that picks the input and prints it as a data block. If there is nothing to do, the gate tells the scheduler to skip the model entirely.
- The model writes notes into one folder (a Markdown vault, through an MCP server with only read and write tools enabled; delete, move and tag tools off).
- A model-free **post-check** job runs after it: labels every link the model listed as unvetted, flags suspicious text, and never "fixes" anything silently.
- A human (or a stronger model) reviews the vault in the morning. Nothing the local agent writes goes anywhere else on its own.

## What this does not protect against
- Anyone who gets admin on the agent PC gets everything.
- Reads: the agent can still read whatever you didn't deny. Decide what is private and deny it.
- It doesn't make the model's output good. That's what the checks and the review are for.

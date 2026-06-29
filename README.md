<h1 align="center">
  <a href="https://github.com/NousResearch/hermes-agent">
    <img src="https://img.shields.io/badge/Hermes-Agent-14B8A6?style=for-the-badge" alt="Hermes Agent">
  </a>
</h1>

<p align="center">
  <strong>Agents that earn, spend, and run real operations.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-v0.2.0-14B8A6?style=flat" alt="Version">
  <img src="https://img.shields.io/badge/License-MIT-6B7280?style=flat" alt="License">
  <img src="https://img.shields.io/badge/Tests-13%2F13-10B981?style=flat" alt="Tests">
  <img src="https://img.shields.io/badge/Archetypes-11-14B8A6?style=flat" alt="Archetypes">
  <img src="https://img.shields.io/badge/Tools-12-14B8A6?style=flat" alt="Tools">
</p>

<p align="center">
  Built for the <a href="https://discord.gg/nousresearch">NVIDIA &times; Stripe &times; Nous Research Business Hackathon 2026</a>
</p>

---

## What It Does

**hermes-studio-ops** extends [hermes-studio](https://github.com/Kubo-cmd/hermes-studio) with three new archetypes that turn a [Hermes Agent](https://github.com/NousResearch/hermes-agent) from a creative tool into a **full business operator**:

- **Reasoner** &mdash; routes tasks to NVIDIA Nemotron models (creative, reasoning, code)
- **Spender** &mdash; provisions Stripe Link payment credentials for agent spending
- **Operator** &mdash; orchestrates earn/spend/run workflows end-to-end

All 12 tools degrade gracefully. Without API keys, every tool returns a structured `how_to_fix` response &mdash; never a crash, never a silent failure.

---

## Architecture

```text
┌──────────────────────────────────────────────────────────────────────────┐
│                            Hermes Agent                                 │
│                                                                          │
│   hermes-studio-ops plugin                                               │
│                                                                          │
│   Reasoner          Spender           Operator                           │
│     (NVIDIA NIM)      (Stripe Link)     (Workflows)                      │
│          |                |                |                              │
│          v                v                v                              │
│   NIM API          Link CLI        Multi-step workflows                  │
│   integrate.       stripe         plan -> create -> sell                 │
│   nvidia.com       link.com       provision -> render -> observe         │
│                                                                          │
│   Base hermes-studio archetypes (8):                                     │
│   Architect . Guardian . Keeper . Shadow                                 │
│   Creator . Visualizer . Balancer . Seeker                               │
│                                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## The 12 Tools

### Reasoner (NVIDIA)
| Tool | What it does | Status |
|---|---|---|
| `studio_nvidia_route` | Suggest optimal Nemotron model (no key needed) | :white_check_mark: Works |
| `studio_nvidia_infer` | Run completion on NVIDIA Nemotron | :lock: Needs `NVIDIA_API_KEY` |

### Spender (Stripe)
| Tool | What it does | Status |
|---|---|---|
| `studio_provision_payment` | Provision a Stripe Link virtual card | :lock: Needs Link CLI |
| `studio_check_balance` | Check wallet balance | :lock: Needs Link CLI |
| `studio_spending_report` | Session spending summary | :white_check_mark: Works |

### Operator (Workflows)
| Tool | What it does | Status |
|---|---|---|
| `studio_run_workflow` | Execute a named workflow | :white_check_mark: Works |
| `studio_list_workflows` | List all workflows | :white_check_mark: Works |

### Base hermes-studio Tools
| Tool | What it does | Status |
|---|---|---|
| `studio_render_image` | FAL Flux image generation | :lock: Needs `FAL_KEY` |
| `studio_render_3d` | Tripo3D text-to-3D | :lock: Needs key |
| `studio_render_video` | Video composition | :construction: Stub |
| `studio_render_audio` | TTS narration/music/SFX | :construction: Stub |
| `studio_timeline_fork` | Fork session timeline | :white_check_mark: Works |

---

## The 3 Business Workflows

### 1. Create &amp; Monetize (EARN)
```
Step 1: Generate creative asset (Reasoner routes -> Creator renders)
Step 2: List asset for sale on marketplace
Step 3: Provision Stripe payment credential for buyer
Step 4: Deliver asset on payment confirmation
```

### 2. Provision &amp; Render (SPEND)
```
Step 1: Provision $X Stripe Link payment credential
Step 2: Use credential to pay for rendering services
Step 3: Push result to Visualizer canvas
```

### 3. Full Automation (RUN 24/7)
```
Step 1: Plan content strategy (NVIDIA Nemotron reasoning)
Step 2: Provision daily budget (Stripe Link)
Step 3: Generate creative assets
Step 4: List assets on marketplace
Step 5: Track sales on Visualizer canvas
Step 6: Reinvest revenue -> back to Step 1
```

---

## Quick Start

```bash
git clone https://github.com/Kubo-cmd/hermes-studio-ops.git
cd hermes-studio-ops
pip install -e .
ln -s "$(pwd)" ~/.hermes/plugins/hermes-studio-ops
hermes plugins enable hermes-studio-ops
hermes gateway restart
```

### Configure (optional &mdash; plugin works without keys)

```bash
echo "NVIDIA_API_KEY=..." >> ~/.hermes/.env
echo "FAL_KEY=..." >> ~/.hermes/.env
npm install -g @stripe/link-cli && link auth login
hermes gateway restart
```

> Without keys, every tool returns a structured `how_to_fix` error. Nothing breaks.

---

## Run the Demo

```bash
python3 scripts/render_test.py
```

---

## Project Status

| Metric | Value |
|---|---|
| Version | v0.2.0 |
| Archetypes | 11 |
| Tools | 12 |
| Hooks | 4 |
| Workflows | 3 |
| Tests | 13 passing |
| License | MIT |

## Links

- **hermes-studio-ops**: https://github.com/Kubo-cmd/hermes-studio-ops
- **hermes-studio** (base): https://github.com/Kubo-cmd/hermes-studio
- **Hackathon Discord**: https://discord.gg/nousresearch

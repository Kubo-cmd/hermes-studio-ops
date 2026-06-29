# hermes-studio-ops

**Agents that earn, spend, and run real operations.**

Built for the [NVIDIA x Stripe x Nous Research Business Hackathon 2026](https://discord.gg/nousresearch).

hermes-studio-ops extends [hermes-studio](https://github.com/Kubo-cmd/hermes-studio) with three new archetypes that turn a creative agent into a full business operator.

---

## What's New vs hermes-studio

| Archetype | What it does | Needs |
|---|---|---|
| **Influencer** | Routes tasks to NVIDIA Nemotron models (creative, reasoning, code) | `NVIDIA_API_KEY` for inference |
| **Spender** | Provisions Stripe Link payment credentials for agent spending | `@stripe/link-cli` installed + auth |
| **Operator** | Orchestrates earn/spend/run workflows end-to-end | All above for real API calls |

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      Hermes Agent                                │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │              hermes-studio-ops plugin                     │    │
│  │                                                          │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐               │    │
│  │  │Influencer │  │ Spender  │  │ Operator │               │    │
│  │  │(NVIDIA)   │  │(Stripe)  │  │(Workflows│               │    │
│  │  └────┬─────┘  └────┬─────┘  └────┬─────┘               │    │
│  │       │              │              │                      │    │
│  │       ▼              ▼              ▼                      │    │
│  │  NIM API      Link CLI     Multi-step workflows            │    │
│  │  integrate.   stripe      plan → create → sell             │    │
│  │  nvidia.com   link.com     provision → render → observe    │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │  Legacy hermes-studio archetypes (8):                     │    │
│  │  Architect · Guardian · Keeper · Shadow                  │    │
│  │  Creator · Visualizer · Balancer · Seeker                │    │
│  └─────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
```

## The 12 Tools

| Archetype | Tool | Description | Status |
|---|---|---|---|
| Influencer | `studio_nvidia_route` | Get optimal NVIDIA model for a task | ✅ Works |
| Influencer | `studio_nvidia_infer` | Run completion on Nemotron | 🔑 Needs key |
| Spender | `studio_provision_payment` | Provision Stripe Link virtual card | 🔑 Needs CLI |
| Spender | `studio_check_balance` | Check wallet balance | 🔑 Needs CLI |
| Spender | `studio_spending_report` | Session spending summary | ✅ Works |
| Operator | `studio_run_workflow` | Execute named workflow | ✅ Works |
| Operator | `studio_list_workflows` | List all workflows | ✅ Works |
| Creator | `studio_render_image` | FAL Flux image generation | 🔑 Needs key |
| Creator | `studio_render_3d` | Tripo3D text-to-3D | 🔑 Needs key |
| Creator | `studio_render_video` | Video composition | 🚧 Stub |
| Creator | `studio_render_audio` | TTS narration/music/SFX | 🚧 Stub |
| Keeper | `studio_timeline_fork` | Fork session timeline | ✅ Works |

## The 3 Workflows

### 1. Create & Monetize (EARN)
```
Step 1: Generate creative asset (studio_render_image)
Step 2: List asset for sale on marketplace
Step 3: Provision Stripe payment credential for buyer
Step 4: Deliver asset on payment confirmation
```

### 2. Provision & Render (SPEND)
```
Step 1: Provision $X Stripe Link payment credential
Step 2: Use credential to pay for rendering services
Step 3: Push result to Visualizer canvas
```

### 3. Full Automation (RUN 24/7)
```
Step 1: Plan content strategy (NVIDIA Nemotron)
Step 2: Provision daily budget (Stripe Link)
Step 3: Generate creative assets
Step 4: List assets on marketplace
Step 5: Track sales on Visualizer canvas
Step 6: Reinvest revenue → back to Step 1
```

## Install

```bash
git clone https://github.com/Kubo-cmd/hermes-studio-ops.git
cd hermes-studio-ops
pip install -e .

# Link into Hermes plugins directory
ln -s "$(pwd)" ~/.hermes/plugins/hermes-studio-ops
hermes plugins enable hermes-studio-ops
hermes gateway restart
```

## Configure (optional — plugin works without keys)

```bash
# NVIDIA (for inference & routing)
echo "NVIDIA_API_KEY=..." >> ~/.hermes/.env

# FAL (for image generation)
echo "FAL_KEY=..." >> ~/.hermes/.env

# Stripe (for payments)
npm install -g @stripe/link-cli
link auth login

hermes gateway restart
```

**Without keys, every tool returns a structured `how_to_fix` error.** Nothing breaks.

## Status

| | |
|---|---|
| Version | v0.2.0 |
| Archetypes | 11 |
| Tools | 12 |
| Hooks | 4 |
| Workflows | 3 |
| License | MIT |

## Repo

- hermes-studio-ops: https://github.com/Kubo-cmd/hermes-studio-ops
- hermes-studio (base): https://github.com/Kubo-cmd/hermes-studio

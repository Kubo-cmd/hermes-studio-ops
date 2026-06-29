# hermes-studio-ops

**Agents that earn, spend, and run real operations.**

Built for the [NVIDIA x Stripe x Nous Research Business Hackathon](https://x.com/NousResearch/status/2045225469088326039).

hermes-studio-ops extends [hermes-studio](https://github.com/Kubo-cmd/hermes-studio) with three new archetypes that turn a creative agent into a full business operator — one that can plan, create, reason through NVIDIA Nemotron, pay via Stripe Link, and orchestrate end-to-end workflows.

---

## What's new vs hermes-studio

| Archetype | What it does | Integration |
|---|---|---|
| **Influencer** | Routes tasks through NVIDIA Nemotron models for accelerated reasoning | NVIDIA NIM API (`NVIDIA_API_KEY`) |
| **Spender** | Provisions one-time-use payment credentials from Stripe Link | `@stripe/link-cli` |
| **Operator** | Orchestrates multi-step earn/spend/run workflows | Calls all other archetypes |

## The 11 archetypes

| Archetype | Type | Hook/Tool |
|---|---|---|
| Architect | pre_llm_call hook | Plan extraction |
| Guardian | pre_llm_call + post_tool_call hooks | Secret redaction |
| Keeper | session lifecycle hooks | SQLite timeline |
| Shadow | post_tool_call hook | Subagent watchdog |
| Creator | Tools | Image, 3D, video, audio |
| Visualizer | FastAPI websocket | Canvas event stream |
| Balancer | Internal | Per-gateway formatting |
| Seeker | post_tool_call hook | Trajectory logging |
| **Influencer** | **Tools** | **NVIDIA Nemotron inference + routing** |
| **Spender** | **Tools** | **Stripe Link payments** |
| **Operator** | **Tools** | **End-to-end workflows** |

## Workflows

The Operator archetype ships three business workflows:

1. **create_and_monetize** — Generate a creative asset → list for sale → provision payment → deliver on confirmation
2. **provision_and_render** — Provision Stripe payment → use it to pay for rendering services → display result
3. **full_automation** — Full autonomous creative studio: plan (NVIDIA), provision (Stripe), create, list, observe, reinvest

## Install

```bash
git clone https://github.com/Kubo-cmd/hermes-studio-ops.git
cd hermes-studio-ops
pip install -e .

# Link into Hermes's plugin directory:
ln -s "$(pwd)" ~/.hermes/plugins/hermes-studio-ops

# Enable:
hermes plugins enable hermes-studio-ops

# Optional — add credentials for the backends you want:
echo "NVIDIA_API_KEY=..." >> ~/.hermes/.env     # NVIDIA NIM (Nemotron)
echo "FAL_KEY=..." >> ~/.hermes/.env             # FAL Flux (images)
echo "TRIPO3D_API_KEY=..." >> ~/.hermes/.env      # Tripo3D (3D models)
# Stripe Link CLI: npm install -g @stripe/link-cli && link auth login

hermes
```

**The plugin works without any keys.** Every backend degrades gracefully with structured `how_to_fix` errors.

## How it fits into the hackathon

> *"Builders making agents that can earn, spend, and run real operations at any scale."*

- **Earn**: Operator's `create_and_monetize` workflow generates and sells creative assets
- **Spend**: Spender provisions Stripe Link credentials for agent-initiated payments
- **Run**: Operator's `full_automation` workflow runs a 24/7 autonomous creative studio
- **Reason**: Influencer routes all thinking through NVIDIA Nemotron models
- **Observe**: Visualizer canvas shows live business metrics, not just creative output

## Status

v0.2 — hackathon submission build. 11 archetypes, 12 tools, 4 hooks. Tests for all new components.

## License

MIT.

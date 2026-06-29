"""hermes-studio-ops archetypes package.

11 archetypes — the original 8 from hermes-studio plus 3 new ones
for the NVIDIA x Stripe x Nous Research Business Hackathon:

    Architect  — pre_llm_call hook, plan extraction
    Guardian   — pre_llm_call + post_tool_call hooks, secret redaction
    Keeper     — session lifecycle + timeline storage
    Shadow     — post_tool_call hook, tool-call classification
    Creator    — tool handlers for multi-modal rendering
    Visualizer — canvas event stream + FastAPI websocket
    Balancer   — per-gateway output formatting
    Seeker     — optional trajectory logging for training data

    Influencer — NVIDIA Nemotron reasoning backend for creative tasks
    Spender    — Stripe Link payment provisioning for agent spend
    Operator   — orchestrates earn/spend/run workflows end-to-end
"""

from .architect import Architect
from .balancer import Balancer
from .creator import Creator
from .guardian import Guardian, redact
from .keeper import Keeper
from .seeker import Seeker
from .shadow import Shadow, ShadowReport
from .visualizer import CanvasEvent, Visualizer
from .influencer import Influencer
from .spender import Spender
from .operator import Operator

__all__ = [
    "Architect",
    "Balancer",
    "CanvasEvent",
    "Creator",
    "Guardian",
    "Guardian",
    "Keeper",
    "Seeker",
    "Shadow",
    "ShadowReport",
    "Visualizer",
    "Influencer",
    "Spender",
    "Operator",
    "redact",
]

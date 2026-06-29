"""Tool schemas — the JSON-schema definitions the LLM sees when deciding
which tool to call. Follows the Hermes plugin tool schema format
(OpenAI-compatible function calling).
"""

STUDIO_RENDER_IMAGE_SCHEMA = {
    "name": "studio_render_image",
    "description": (
        "Generate an image and display it on the Studio canvas. "
        "Use this whenever you want to produce a visual output the user "
        "should SEE rather than read about. Streams to the canvas websocket "
        "so the user sees it live."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "prompt": {
                "type": "string",
                "description": "Detailed image description.",
            },
            "aspect_ratio": {
                "type": "string",
                "enum": ["1:1", "16:9", "9:16", "4:3", "3:4"],
                "default": "1:1",
            },
            "style": {
                "type": "string",
                "description": "Optional style hint (e.g. 'cinematic', 'anime', 'technical diagram').",
            },
        },
        "required": ["prompt"],
    },
}

STUDIO_RENDER_3D_SCHEMA = {
    "name": "studio_render_3d",
    "description": (
        "Generate a 3D asset (GLB format) and display it on the Studio canvas "
        "in an interactive viewport. Use when the user wants a 3D object, "
        "scene, or character."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "prompt": {
                "type": "string",
                "description": "What to generate in 3D.",
            },
            "poly_budget": {
                "type": "string",
                "enum": ["low", "medium", "high"],
                "default": "medium",
                "description": "Polygon budget for the mesh.",
            },
        },
        "required": ["prompt"],
    },
}

STUDIO_RENDER_VIDEO_SCHEMA = {
    "name": "studio_render_video",
    "description": (
        "Compose a short video from a storyboard. Each shot is an image "
        "prompt + duration + optional voiceover line. Studio composites "
        "via ffmpeg and renders on the canvas."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "shots": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "image_prompt": {"type": "string"},
                        "duration_seconds": {"type": "number"},
                        "voiceover": {"type": "string"},
                    },
                    "required": ["image_prompt", "duration_seconds"],
                },
            },
            "music_prompt": {"type": "string"},
        },
        "required": ["shots"],
    },
}

STUDIO_RENDER_AUDIO_SCHEMA = {
    "name": "studio_render_audio",
    "description": "Generate audio (narration, music, or sfx) and show it on the canvas.",
    "parameters": {
        "type": "object",
        "properties": {
            "text": {"type": "string", "description": "Narration text (for TTS)."},
            "kind": {
                "type": "string",
                "enum": ["narration", "music", "sfx"],
                "default": "narration",
            },
            "voice": {"type": "string", "description": "Optional voice ID for narration."},
        },
        "required": ["kind"],
    },
}

STUDIO_TIMELINE_FORK_SCHEMA = {
    "name": "studio_timeline_fork",
    "description": (
        "Fork the current session from a past message. Creates a new "
        "branch in the Keeper's timeline, preserving the original."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "from_message_id": {"type": "string"},
            "label": {"type": "string", "description": "Optional name for the fork."},
        },
        "required": ["from_message_id"],
    },
}

# ── NVIDIA Influencer ──

STUDIO_NVIDIA_INFER_SCHEMA = {
    "name": "studio_nvidia_infer",
    "description": (
        "Run a completion through NVIDIA NIM (Nemotron models). "
        "Use when you want accelerated inference on creative or reasoning tasks. "
        "Requires NVIDIA_API_KEY."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "prompt": {"type": "string", "description": "The prompt to send to the model."},
            "model": {
                "type": "string",
                "description": "NVIDIA model ID (default: nvidia/llama-3.1-nemotron-70b-instruct).",
            },
            "max_tokens": {"type": "integer", "default": 2048},
            "temperature": {"type": "number", "default": 0.7},
        },
        "required": ["prompt"],
    },
}

STUDIO_NVIDIA_ROUTE_SCHEMA = {
    "name": "studio_nvidia_route",
    "description": (
        "Get routing advice for a task — which NVIDIA model and backend "
        "is optimal. No API key needed."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "task_description": {"type": "string", "description": "What you need to do."},
        },
        "required": ["task_description"],
    },
}

# ── Stripe Spender ──

STUDIO_PROVISION_PAYMENT_SCHEMA = {
    "name": "studio_provision_payment",
    "description": (
        "Provision a one-time-use payment credential from a Stripe Link wallet. "
        "The agent can use this to pay for services. Requires user approval in Link app."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "amount_usd": {"type": "number", "description": "Amount in USD (max 500)."},
            "description": {"type": "string", "description": "What this payment is for."},
            "merchant": {"type": "string", "description": "Merchant name or 'any'."},
        },
        "required": ["amount_usd"],
    },
}

STUDIO_CHECK_BALANCE_SCHEMA = {
    "name": "studio_check_balance",
    "description": "Check the Stripe Link wallet balance.",
    "parameters": {"type": "object", "properties": {}},
}

STUDIO_SPENDING_REPORT_SCHEMA = {
    "name": "studio_spending_report",
    "description": "Generate a spending summary for the current session.",
    "parameters": {"type": "object", "properties": {}},
}

# ── Operator ──

STUDIO_RUN_WORKFLOW_SCHEMA = {
    "name": "studio_run_workflow",
    "description": (
        "Run a named business workflow that spans planning, creation, "
        "payment, and observation. Available: create_and_monetize, "
        "provision_and_render, full_automation."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "workflow": {
                "type": "string",
                "enum": ["create_and_monetize", "provision_and_render", "full_automation"],
            },
            "params": {
                "type": "object",
                "description": "Workflow-specific parameters.",
            },
        },
        "required": ["workflow"],
    },
}

STUDIO_LIST_WORKFLOWS_SCHEMA = {
    "name": "studio_list_workflows",
    "description": "List all available business workflows and their requirements.",
    "parameters": {"type": "object", "properties": {}},
}

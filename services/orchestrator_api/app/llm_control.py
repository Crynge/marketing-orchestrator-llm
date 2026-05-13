from __future__ import annotations

import re

from .models import ChannelName, CommandIntent


CHANNEL_ALIASES = {
    "google": ChannelName.google,
    "meta": ChannelName.meta,
    "facebook": ChannelName.meta,
    "tiktok": ChannelName.tiktok,
    "snap": ChannelName.snap,
    "linkedin": ChannelName.linkedin,
    "amazon": ChannelName.amazon_dsp,
    "whatsapp": ChannelName.whatsapp,
    "email": ChannelName.email,
    "sms": ChannelName.sms,
    "cold-call": ChannelName.cold_call,
    "cold call": ChannelName.cold_call,
}


def parse_marketing_command(text: str) -> CommandIntent:
    raw = text.strip()
    lower = raw.lower()

    action = "review"
    if "pause" in lower:
        action = "pause"
    elif "increase" in lower or "boost" in lower:
        action = "increase"
    elif "decrease" in lower or "reduce" in lower:
        action = "decrease"
    elif "shift" in lower or "move" in lower:
        action = "reallocate"

    channel = None
    for alias, value in CHANNEL_ALIASES.items():
        if alias in lower:
            channel = value
            break

    pct_match = re.search(r"(\d+(?:\.\d+)?)\s*%", lower)
    hours_match = re.search(r"(\d+)\s*hours?", lower)

    return CommandIntent(
        action=action,
        channel=channel,
        delta_pct=float(pct_match.group(1)) if pct_match else None,
        duration_hours=int(hours_match.group(1)) if hours_match else None,
        rationale=raw,
        confidence=0.86 if channel else 0.62,
        raw=raw,
    )


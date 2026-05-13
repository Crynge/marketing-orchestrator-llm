from __future__ import annotations

from fastapi import FastAPI

from .data import dashboard_state
from .engine import reallocate_budget, simulate_counterfactual
from .llm_control import parse_marketing_command
from .models import FunnelBlueprint, FunnelNode, FunnelRule, ReallocationRequest, WhatIfRequest


app = FastAPI(
    title="Marketing Orchestrator LLM",
    version="1.0.0",
    description="Autonomous omnichannel budget orchestration, policy validation, and what-if simulation.",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/state")
def get_state():
    return dashboard_state()


@app.post("/api/reallocate")
def optimize_budget(request: ReallocationRequest):
    return reallocate_budget(request)


@app.post("/api/command")
def parse_command(payload: dict[str, str]):
    return parse_marketing_command(payload.get("text", ""))


@app.post("/api/what-if")
def what_if(request: WhatIfRequest):
    return simulate_counterfactual(request)


@app.get("/api/funnel")
def funnel() -> FunnelBlueprint:
    return FunnelBlueprint(
        id="flash-sale-funnel",
        name="Flash Sale Omnichannel Funnel",
        description="Email, WhatsApp, SMS, and cold-call escalation flow with logical guardrails.",
        nodes=[
            FunnelNode(
                id="email-seed",
                label="Email Drop",
                channel="email",
                step_type="send",
                config={"template": "hero-launch", "segment": "high-intent"},
            ),
            FunnelNode(
                id="wa-followup",
                label="WhatsApp Reminder",
                channel="whatsapp",
                step_type="message",
                config={"delay_minutes": 45, "template": "wa-flash-sale"},
            ),
            FunnelNode(
                id="sms-last-call",
                label="SMS Last Call",
                channel="sms",
                step_type="message",
                config={"delay_minutes": 180, "template": "last-call"},
            ),
            FunnelNode(
                id="cold-call-escalation",
                label="Outbound Call Escalation",
                channel="cold_call",
                step_type="call",
                config={"queue": "hot-leads", "script": "offer-window-closing"},
            ),
        ],
        rules=[
            FunnelRule(
                mode="all",
                conditions=[
                    {"field": "opened_email", "operator": "eq", "value": True},
                    {"field": "clicked_offer", "operator": "eq", "value": False},
                ],
            ),
            FunnelRule(
                mode="any",
                conditions=[
                    {"field": "country", "operator": "in", "value": ["AE", "SG", "UK"]},
                    {"field": "deal_size", "operator": "gte", "value": 5000},
                ],
            ),
        ],
    )


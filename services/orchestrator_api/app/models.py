from __future__ import annotations

from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class ChannelName(str, Enum):
    google = "google"
    meta = "meta"
    tiktok = "tiktok"
    snap = "snap"
    linkedin = "linkedin"
    amazon_dsp = "amazon_dsp"
    whatsapp = "whatsapp"
    email = "email"
    sms = "sms"
    cold_call = "cold_call"


class ChannelKPI(BaseModel):
    channel: ChannelName
    budget: float
    spend_today: float
    forecast_revenue: float
    roas: float
    cpa: float
    ctr: float
    cpm: float
    frequency: float
    saturation_score: float = Field(ge=0.0, le=1.0)
    demand_temperature: float = Field(ge=0.0, le=1.0)
    reliability_score: float = Field(ge=0.0, le=1.0)


class BudgetMove(BaseModel):
    channel: ChannelName
    delta: float
    rationale: str
    confidence: float = Field(ge=0.0, le=1.0)


class AgentProposal(BaseModel):
    agent: str
    channel: ChannelName
    target_delta: float
    reasoning: str
    confidence: float = Field(ge=0.0, le=1.0)
    urgency: str


class PolicyDecision(BaseModel):
    approved: bool
    reasons: List[str]
    warnings: List[str] = Field(default_factory=list)


class CommandIntent(BaseModel):
    action: str
    channel: Optional[ChannelName] = None
    delta_pct: Optional[float] = None
    duration_hours: Optional[int] = None
    rationale: Optional[str] = None
    confidence: float = Field(ge=0.0, le=1.0)
    raw: str


class ReallocationRequest(BaseModel):
    total_budget: float
    channels: List[ChannelKPI]
    objective: str = "maximize_incremental_revenue"
    cadence_minutes: int = 15


class ReallocationResult(BaseModel):
    objective: str
    total_budget: float
    expected_incremental_revenue: float
    expected_roas: float
    moves: List[BudgetMove]
    proposals: List[AgentProposal]
    policy: PolicyDecision
    replay_token: str


class WhatIfRequest(BaseModel):
    base_channels: List[ChannelKPI]
    source_channel: ChannelName
    target_channel: ChannelName
    transfer_budget: float = Field(gt=0)


class WhatIfResult(BaseModel):
    transfer_budget: float
    source_channel: ChannelName
    target_channel: ChannelName
    baseline_revenue: float
    simulated_revenue: float
    revenue_delta: float
    summary: str


class FunnelNode(BaseModel):
    id: str
    label: str
    channel: str
    step_type: str
    config: Dict[str, Any]


class FunnelRule(BaseModel):
    mode: str
    conditions: List[Dict[str, Any]]


class FunnelBlueprint(BaseModel):
    id: str
    name: str
    description: str
    nodes: List[FunnelNode]
    rules: List[FunnelRule]


class DashboardState(BaseModel):
    generated_at: str
    total_budget: float
    efficiency_score: float
    incremental_roi: float
    channels: List[ChannelKPI]
    alerts: List[str]
    top_actions: List[str]


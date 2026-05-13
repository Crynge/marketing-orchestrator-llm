from services.orchestrator_api.app.data import demo_channels
from services.orchestrator_api.app.engine import reallocate_budget, simulate_counterfactual
from services.orchestrator_api.app.llm_control import parse_marketing_command
from services.orchestrator_api.app.models import ReallocationRequest, WhatIfRequest


def test_reallocation_returns_policy_and_moves():
    channels = demo_channels()
    request = ReallocationRequest(
        total_budget=sum(channel.budget for channel in channels),
        channels=channels,
    )
    result = reallocate_budget(request)

    assert result.total_budget == request.total_budget
    assert len(result.proposals) == len(channels)
    assert result.expected_incremental_revenue > 0


def test_counterfactual_generates_delta():
    channels = demo_channels()
    result = simulate_counterfactual(
        WhatIfRequest(
            base_channels=channels,
            source_channel=channels[1].channel,
            target_channel=channels[2].channel,
            transfer_budget=10000,
        )
    )
    assert result.simulated_revenue != result.baseline_revenue


def test_parse_marketing_command_extracts_channel_and_percentage():
    intent = parse_marketing_command(
        "increase Snap budget by 15% for the next 4 hours because we have a flash sale"
    )
    assert intent.action == "increase"
    assert intent.channel.value == "snap"
    assert intent.delta_pct == 15.0
    assert intent.duration_hours == 4

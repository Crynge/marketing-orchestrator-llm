from __future__ import annotations

from datetime import datetime, timezone
from math import exp

from pulp import LpMaximize, LpProblem, LpStatus, LpVariable, lpSum, value

from .models import (
    AgentProposal,
    BudgetMove,
    ChannelKPI,
    ReallocationRequest,
    ReallocationResult,
    WhatIfRequest,
    WhatIfResult,
)
from .policy import evaluate_policy


class ChannelAgent:
    def __init__(self, channel: ChannelKPI):
        self.channel = channel

    def propose(self) -> AgentProposal:
        score = (
            (self.channel.roas * 0.45)
            + (self.channel.demand_temperature * 2.5)
            + (self.channel.reliability_score * 1.5)
            - (self.channel.saturation_score * 2.2)
            - max(self.channel.frequency - 3.5, 0) * 0.35
        )
        delta = round((score - 1.8) * 2200, 2)
        urgency = "high" if abs(delta) > 5000 else "medium" if abs(delta) > 2000 else "low"
        direction = "up" if delta >= 0 else "down"
        return AgentProposal(
            agent=f"{self.channel.channel.value}-agent",
            channel=self.channel.channel,
            target_delta=delta,
            reasoning=(
                f"{self.channel.channel.value} requests budget {direction} because "
                f"ROAS={self.channel.roas:.2f}, saturation={self.channel.saturation_score:.2f}, "
                f"demand={self.channel.demand_temperature:.2f}."
            ),
            confidence=round(min(max(0.55 + self.channel.reliability_score * 0.35, 0.0), 0.98), 2),
            urgency=urgency,
        )


def _hourly_return_curve(channel: ChannelKPI, budget: float) -> float:
    efficiency = channel.roas * channel.reliability_score * (1.2 - channel.saturation_score)
    damping = 1 - exp(-budget / max(channel.budget, 1))
    return max(efficiency * damping * budget, 0)


def reallocate_budget(request: ReallocationRequest) -> ReallocationResult:
    proposals = [ChannelAgent(channel).propose() for channel in request.channels]
    problem = LpProblem("marketing_budget_orchestrator", LpMaximize)
    variables = {
        channel.channel.value: LpVariable(
            f"budget_{channel.channel.value}",
            lowBound=max(channel.budget * 0.6, 0),
            upBound=channel.budget * 1.35,
        )
        for channel in request.channels
    }

    objective_terms = []
    for channel in request.channels:
        variable = variables[channel.channel.value]
        marginal_value = channel.roas * channel.reliability_score * (
            1.35 - channel.saturation_score
        )
        objective_terms.append(marginal_value * variable)

    problem += lpSum(objective_terms)
    problem += lpSum(variables.values()) == request.total_budget

    status = problem.solve()
    if LpStatus[status] != "Optimal":
        raise RuntimeError("Budget reallocator did not reach an optimal solution.")

    moves = []
    current = {channel.channel.value: channel.budget for channel in request.channels}
    expected_incremental_revenue = 0.0
    for channel in request.channels:
        optimized_budget = value(variables[channel.channel.value])
        delta = round(optimized_budget - channel.budget, 2)
        expected_incremental_revenue += _hourly_return_curve(channel, optimized_budget)
        if abs(delta) >= 250:
            move_reason = "Raised to chase higher hourly marginal ROI." if delta > 0 else "Reduced to protect blended efficiency."
            moves.append(
                BudgetMove(
                    channel=channel.channel,
                    delta=delta,
                    rationale=move_reason,
                    confidence=0.88,
                )
            )

    policy = evaluate_policy(request.total_budget, current, moves)
    replay_token = datetime.now(timezone.utc).strftime("replay-%Y%m%d%H%M%S")

    return ReallocationResult(
        objective=request.objective,
        total_budget=request.total_budget,
        expected_incremental_revenue=round(expected_incremental_revenue, 2),
        expected_roas=round(expected_incremental_revenue / request.total_budget, 2),
        moves=moves,
        proposals=proposals,
        policy=policy,
        replay_token=replay_token,
    )


def simulate_counterfactual(request: WhatIfRequest) -> WhatIfResult:
    baseline_revenue = sum(channel.forecast_revenue for channel in request.base_channels)
    source = next(channel for channel in request.base_channels if channel.channel == request.source_channel)
    target = next(channel for channel in request.base_channels if channel.channel == request.target_channel)

    source_penalty = request.transfer_budget * max(source.saturation_score, 0.25) * 0.18
    target_gain = request.transfer_budget * max(target.roas, 1.0) * (1.12 - target.saturation_score)
    simulated_revenue = baseline_revenue - source_penalty + target_gain
    delta = simulated_revenue - baseline_revenue

    return WhatIfResult(
        transfer_budget=request.transfer_budget,
        source_channel=request.source_channel,
        target_channel=request.target_channel,
        baseline_revenue=round(baseline_revenue, 2),
        simulated_revenue=round(simulated_revenue, 2),
        revenue_delta=round(delta, 2),
        summary=(
            f"Moving ${request.transfer_budget:,.0f} from {request.source_channel.value} to "
            f"{request.target_channel.value} yields an estimated revenue delta of ${delta:,.0f}."
        ),
    )


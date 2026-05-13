from __future__ import annotations

from .models import BudgetMove, PolicyDecision


CHANNEL_SHARE_LIMIT = 0.40
MAX_NEGATIVE_MOVE = -0.35


def evaluate_policy(total_budget: float, current_allocations: dict[str, float], moves: list[BudgetMove]) -> PolicyDecision:
    projected = current_allocations.copy()
    reasons: list[str] = []
    warnings: list[str] = []

    for move in moves:
        channel = move.channel.value
        projected[channel] = projected.get(channel, 0.0) + move.delta
        if projected[channel] < 0:
            reasons.append(f"{channel} would be pushed below zero budget.")
        if current_allocations.get(channel, 0.0) > 0:
            pct_change = move.delta / current_allocations[channel]
            if pct_change < MAX_NEGATIVE_MOVE:
                warnings.append(f"{channel} is being reduced by more than 35% in one cycle.")

    for channel, budget in projected.items():
        if total_budget <= 0:
            reasons.append("Total budget must stay positive.")
            break
        if budget / total_budget > CHANNEL_SHARE_LIMIT:
            reasons.append(f"{channel} would exceed the 40% total-budget cap.")

    return PolicyDecision(approved=len(reasons) == 0, reasons=reasons, warnings=warnings)


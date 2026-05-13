package marketing.orchestrator

default allow = false

max_channel_share = 0.40

allow {
  input.total_budget > 0
  every channel in input.channels {
    channel.projected_share <= max_channel_share
  }
}

deny_reason contains reason if {
  some i
  channel := input.channels[i]
  channel.projected_share > max_channel_share
  reason := sprintf("%s exceeds 40%% channel share cap", [channel.name])
}

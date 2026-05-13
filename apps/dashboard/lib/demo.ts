export const dashboardState = {
  generatedAt: "2026-05-14T13:20:00Z",
  totalBudget: 201000,
  efficiencyScore: 3.42,
  incrementalRoi: 2.95,
  alerts: [
    "Meta frequency is above the flash-sale guardrail for warm audiences.",
    "TikTok and WhatsApp are yielding the best hourly marginal lift overseas.",
    "LinkedIn enterprise audiences should stay active only for account-list windows."
  ],
  topActions: [
    "Reallocate 8.4K from Meta and LinkedIn into TikTok, WhatsApp, and email.",
    "Queue an SMS last-call follow-up for non-clickers 180 minutes after email drop.",
    "Hold Google Search floors so branded CPA does not spike after 18:00."
  ],
  channels: [
    { name: "Google", budget: 38000, roas: 3.33, cpa: 42, saturation: 0.69, action: "+3.2K" },
    { name: "Meta", budget: 44000, roas: 2.68, cpa: 51, saturation: 0.82, action: "-5.6K" },
    { name: "TikTok", budget: 28000, roas: 3.32, cpa: 39, saturation: 0.54, action: "+4.8K" },
    { name: "Snap", budget: 15000, roas: 2.43, cpa: 58, saturation: 0.38, action: "+1.3K" },
    { name: "LinkedIn", budget: 17000, roas: 1.89, cpa: 77, saturation: 0.48, action: "-2.8K" },
    { name: "Amazon DSP", budget: 26000, roas: 2.66, cpa: 48, saturation: 0.60, action: "+0.9K" },
    { name: "WhatsApp", budget: 7000, roas: 4.04, cpa: 18, saturation: 0.29, action: "+2.2K" },
    { name: "Email", budget: 9000, roas: 4.16, cpa: 14, saturation: 0.22, action: "+1.7K" }
  ],
  command: {
    prompt: "increase Snap budget by 15% for the next 4 hours because we have a flash sale",
    parsed: {
      action: "increase",
      channel: "snap",
      deltaPct: 15,
      durationHours: 4,
      confidence: 0.86
    }
  },
  funnel: [
    "Email drop → WhatsApp reminder after 45 min",
    "If clicked_offer = false and country ∈ {AE, SG, UK} → SMS last-call",
    "If deal_size ≥ 5000 and no purchase → cold-call escalation queue"
  ]
};

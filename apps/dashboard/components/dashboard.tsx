import { dashboardState } from "../lib/demo";

const currency = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 0
});

export function Dashboard() {
  return (
    <div className="page-shell">
      <section className="hero">
        <div className="hero-card">
          <div className="eyebrow">Autonomous omnichannel command center</div>
          <h1 className="hero-title">Marketing Orchestrator LLM</h1>
          <p className="hero-copy">
            A hyper-technical agentic control plane for omnichannel marketing. It
            watches Google, Meta, TikTok, Snap, LinkedIn, Amazon DSP, WhatsApp,
            email, SMS, and cold-call operations, then reallocates budget every
            15 minutes to maximize incremental revenue without breaking policy,
            audience fatigue caps, or operator trust.
          </p>

          <div className="hero-actions">
            <div className="action-pill">
              <strong>Live budget</strong>
              <span>{currency.format(dashboardState.totalBudget)}</span>
            </div>
            <div className="action-pill">
              <strong>Incremental ROI</strong>
              <span>{dashboardState.incrementalRoi}x blended lift</span>
            </div>
            <div className="action-pill">
              <strong>Decision cadence</strong>
              <span>Every 15 minutes with replay logging</span>
            </div>
          </div>
        </div>

        <div className="hero-side hero-card">
          <div className="score-ring">
            <div style={{ position: "relative" }}>
              <div className="ring" />
              <div className="ring-value">{dashboardState.efficiencyScore}</div>
            </div>
            <div>
              <h3 className="section-title" style={{ marginBottom: 8 }}>Budget efficiency score</h3>
              <p className="section-copy" style={{ marginBottom: 0 }}>
                Consolidates marginal ROAS, data reliability, channel saturation,
                and approval friction into one operator-grade metric for the CMO
                and CEO.
              </p>
            </div>
          </div>

          <div className="alert-list">
            {dashboardState.alerts.map((alert) => (
              <div className="alert-item" key={alert}>{alert}</div>
            ))}
          </div>
        </div>
      </section>

      <section className="grid metrics-grid">
        <div className="metric-card">
          <div className="metric-label">Agent proposals</div>
          <div className="metric-value">10</div>
          <div className="metric-foot">One per active channel surface</div>
        </div>
        <div className="metric-card">
          <div className="metric-label">Policy rail</div>
          <div className="metric-value">40%</div>
          <div className="metric-foot">Max total budget share per channel</div>
        </div>
        <div className="metric-card">
          <div className="metric-label">Replay depth</div>
          <div className="metric-value">7d</div>
          <div className="metric-foot">Counterfactual ledger for every move</div>
        </div>
        <div className="metric-card">
          <div className="metric-label">Overseas scale</div>
          <div className="metric-value">3</div>
          <div className="metric-foot">Priority markets inside active logic set</div>
        </div>
      </section>

      <section className="grid section-grid">
        <div className="table-card">
          <h2 className="section-title">Real-time channel board</h2>
          <p className="section-copy">
            Per-channel agent proposals resolved through a multi-objective optimizer
            before budget moves are committed.
          </p>
          <table>
            <thead>
              <tr>
                <th>Channel</th>
                <th>Budget</th>
                <th>ROAS</th>
                <th>CPA</th>
                <th>Saturation</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {dashboardState.channels.map((channel) => {
                const positive = channel.action.startsWith("+");
                return (
                  <tr key={channel.name}>
                    <td>{channel.name}</td>
                    <td>{currency.format(channel.budget)}</td>
                    <td>{channel.roas.toFixed(2)}x</td>
                    <td>{currency.format(channel.cpa)}</td>
                    <td>{Math.round(channel.saturation * 100)}%</td>
                    <td>
                      <span className={`chip ${positive ? "chip-up" : "chip-down"}`}>
                        {channel.action}
                      </span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        <div className="command-card">
          <h2 className="section-title">Natural-language control</h2>
          <p className="section-copy">
            Marketers can issue operational requests in plain English and route them
            through intent parsing plus Rego policy validation before execution.
          </p>
          <div className="command-box">
            <code>{dashboardState.command.prompt}</code>
          </div>
          <div className="footer-note">
            Parsed as: action={dashboardState.command.parsed.action}, channel=
            {dashboardState.command.parsed.channel}, delta=
            {dashboardState.command.parsed.deltaPct}% for{" "}
            {dashboardState.command.parsed.durationHours} hours, confidence=
            {dashboardState.command.parsed.confidence}
          </div>
        </div>
      </section>

      <section className="grid section-grid">
        <div className="panel">
          <h2 className="section-title">Top execution moves</h2>
          <p className="section-copy">
            Generated by the coordinator agent after reconciling channel conflicts,
            enforcing spend-share caps, and preserving downstream conversion pressure.
          </p>
          <div className="action-list">
            {dashboardState.topActions.map((item) => (
              <div className="action-item" key={item}>{item}</div>
            ))}
          </div>
        </div>

        <div className="panel">
          <h2 className="section-title">Funnel logic blueprint</h2>
          <p className="section-copy">
            HTML/email funnel creation and operator logic stored as reusable nodes.
          </p>
          <div className="action-list">
            {dashboardState.funnel.map((item) => (
              <div className="action-item" key={item}>{item}</div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}

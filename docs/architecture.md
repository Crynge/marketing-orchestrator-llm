# Architecture

## Verified runtime surfaces

### Python orchestration core

- FastAPI control plane
- agent proposal generation
- optimization with PuLP
- natural-language command parsing
- counterfactual budget transfer simulation

### Next.js operator cockpit

- premium dashboard UI
- command-surface visualization
- real-time style channel board
- funnel-logic overview

## Polyglot integration pack

The repo also ships reference adapters in:

- Go for Kafka/event ingestion
- Rust for Meta CAPI batching
- Java for Flink stream-join jobs
- C# for Microsoft Ads / Azure Function ingestion
- SQL for BigQuery and PostgreSQL analytics
- Rego for budget policy-as-code
- Bash for deploy automation
- n8n JSON for workflow orchestration

These adapters are included as serious implementation starting points, while the Python + Next.js surfaces are the ones verified in this environment.

CREATE MATERIALIZED VIEW IF NOT EXISTS channel_kpi_hourly AS
SELECT
  channel,
  date_trunc('hour', occurred_at) AS bucket_hour,
  SUM(spend) AS spend,
  SUM(revenue) AS revenue,
  ROUND(SUM(revenue) / NULLIF(SUM(spend), 0), 2) AS roas,
  ROUND(SUM(spend) / NULLIF(SUM(conversions), 0), 2) AS cpa
FROM event_facts
GROUP BY 1, 2;

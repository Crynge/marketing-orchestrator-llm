WITH ordered_paths AS (
  SELECT
    user_id,
    ARRAY_AGG(channel ORDER BY event_timestamp) AS touches,
    MAX(conversion_value) AS conversion_value
  FROM `marketing.events`
  GROUP BY user_id
),
channel_pairs AS (
  SELECT
    user_id,
    conversion_value,
    touch AS channel
  FROM ordered_paths, UNNEST(touches) AS touch
)
SELECT
  channel,
  SUM(conversion_value) / COUNT(*) AS naive_shapley_proxy
FROM channel_pairs
GROUP BY channel
ORDER BY naive_shapley_proxy DESC;

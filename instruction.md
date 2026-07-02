There is an Apache-style access log at `/app/access.log`. Analyze the traffic and produce a JSON report at `/app/report.json` containing exactly these fields:

- `total_requests` — the total number of log entries.
- `unique_ips` — the count of distinct client IP addresses.
- `top_path` — the single most requested URL path.

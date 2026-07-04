Parse the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

Success criteria:

1. Create `/app/report.json` as a valid JSON object.
2. Include `total_requests` with the total number of non-empty log entries, and `unique_ips` with the number of distinct client IP addresses.
3. Include `path_counts` as an object mapping each requested path to its request count.
4. Include `top_path` as the requested path with the highest count.

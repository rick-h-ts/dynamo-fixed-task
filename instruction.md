There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON
summary report to `/app/report.json`.

The report must be a JSON object with exactly these keys:

1. `total_requests` (integer) — the total number of log lines (requests) in
   `/app/access.log`.
2. `unique_ips` (integer) — the number of distinct client IP addresses (the first
   field of each log line).
3. `top_path` (string) — the request path (e.g. `/index.html`) that appears most
   often across all requests, taken from the request line
   (`"METHOD /path HTTP/1.1"`).

Example shape (values are illustrative, not the answer):

```json
{"total_requests": 42, "unique_ips": 7, "top_path": "/home"}
```

The task is complete when `/app/report.json` exists and contains a JSON object with
all three keys set to values computed from `/app/access.log`.

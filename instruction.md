# Task

An Apache-style access log is available at `/app/access.log`.

Your task is to analyze the log and generate a JSON report at:

`/app/report.json`

The report must contain the following fields:

* `total_requests` — Total number of log entries.
* `unique_ips` — Number of unique client IP addresses.
* `top_path` — The most frequently requested request path.

## Success Criteria

1. Read and process all entries in `/app/access.log`.
2. Generate a valid JSON file named `/app/report.json`.
3. Include exactly the following keys:

   * `total_requests`
   * `unique_ips`
   * `top_path`
4. Ensure the computed values accurately reflect the contents of the input log.

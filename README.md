# Linux Log Analysis Lab

![Python](https://img.shields.io/badge/Python-3.10%2B-1e5b9a?logo=python&logoColor=white) ![Focus](https://img.shields.io/badge/Focus-Blue%20Team-173b63) ![Status](https://img.shields.io/badge/Status-Learning%20lab-446b8a)

A small, dependency-free Python lab for extracting SSH authentication outcomes from Linux `auth.log` / `secure` files. It is designed for defensive learning and uses only local input.

## Objectives

- Recognize successful and failed SSH authentication messages.
- Summarize outcomes by source IP without changing the source log.
- Practice reproducible analysis against sanitized sample data.

## Requirements

- Python 3.10 or newer
- Linux/macOS/Windows; no third-party Python packages
- A copy of an authorized Linux authentication log for analysis

## Install and run

```bash
git clone https://github.com/CavidOsmanov/linux-log-analysis-lab.git
cd linux-log-analysis-lab
python3 src/analyze_auth_log.py data/sample_auth.log
```

Analyze a local log by supplying its path. On Ubuntu, authentication logs are commonly at `/var/log/auth.log`; access may require `sudo`. Copy logs to a working directory first and protect sensitive data. The script only reads its input.

## Implementation

`src/analyze_auth_log.py` recognizes `Failed password` and `Accepted` SSH messages and prints totals and per-source counts. Unrecognized lines are ignored. The included fixture is sanitized synthetic data; documentation IP ranges do not identify real hosts.

```text
Authentication events: 4
Failed SSH logins: 3
Successful SSH logins: 1
Failed attempts by source:
  192.0.2.10: 2
  198.51.100.23: 1
```

The output above is an illustrative run on the bundled fixture, not a finding about a real system.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Screenshots

No screenshots are included yet. Add screenshots from your own run under `docs/screenshots/`, after removing usernames, hostnames, public IPs, and other sensitive data.

## Results and findings

The bundled synthetic fixture contains three failed and one accepted SSH login. These counts demonstrate parser behavior only. When analyzing your own authorized logs, record the log source, time range, parsing limitations, and validated observations here; do not treat a failed login alone as proof of compromise.

## Lessons learned

- Authentication logs provide useful context but are only one evidence source.
- Log formats and timestamps can vary; validate parser assumptions before reporting.
- Preserve original evidence and avoid exposing sensitive log data.

## License

MIT. See [LICENSE](LICENSE).

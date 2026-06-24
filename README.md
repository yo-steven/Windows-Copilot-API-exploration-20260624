# Windows-Copilot-API-exploration-20260624

This repo is a learning experiment by Steven Li based on [sums001/Windows-Copilot-API](https://github.com/sums001/Windows-Copilot-API).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- `server/config.py` – added docstring that explains both env vars and the fact that `RATE_LIMIT_RPM=0` disables limiting.
- `server/api.py` – added a `logger.warning` call every time a request is rate-limited. The error response body now includes `limit` and `burst` fields so clients can inspect the limit they hit.
- `tests/test_rate_limit.py` – new file with one test that patches `_rate_limiter.try_acquire`, sends a request, and asserts the `429` response contains the expected error type, code, message, and the extra fields.

Total changed: 3 files, about +50 lines.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/sums001/Windows-Copilot-API).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.



## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: sums001/Windows-Copilot-API
Upstream commit at fork time: 692949171417d3da008d0c5a9f10fdf905ee9975

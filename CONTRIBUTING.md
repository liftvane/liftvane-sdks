# Contributing

Thanks for your interest. The SDKs are in early development, so please open an issue before a large change.

## How changes are made
- Tests come first: a pull request shows its tests failing before the change that makes them pass.
- Every SDK must pass the shared vectors in `spec/` once they land.
- No personal data in logs, and no secrets in code.
- Code outside `woocommerce/` is MIT. Don't copy GPL code into it; CI checks this.

## Running the tests
- TypeScript: `pnpm install && pnpm test`
- PHP: `cd php && composer install && composer test`
- Python: `cd python && uv run pytest`

By contributing, you agree your contribution is licensed under the licence of the folder it goes into.

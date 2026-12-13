# Liftvane SDKs — working rules for Claude

Public repository. Same rules as the main repository's CLAUDE.md, plus:
- Write tests first; push them red on a draft pull request before any implementation.
- Every change goes through a pull request that Muhammad approves. At most two pull requests wait for review at once.
- Code outside `woocommerce/` is MIT; GPL code lives only in `woocommerce/`. `tools/checks/license_check.py` enforces this.
- Every SDK passes the shared vectors in `spec/`.
- No personal data in logs, no secrets in code, no production keys.
- This repository is public: wording focuses on "smart" and "privacy". Don't describe who the product is for beyond that.

## Commands
- `pnpm install && pnpm test` · `cd php && composer install && composer test` · `cd python && uv run pytest`
- `uv run pytest` (repository checks) · `python3 tools/checks/license_check.py`

# Liftvane SDKs

Smart, privacy-first A/B testing for the browser, the edge and the server.

| Folder | What it is | Licence |
| --- | --- | --- |
| `core/` | Bucketing, config parser, privacy profiles and the operations engine (TypeScript) | MIT |
| `snippet/` | Browser snippet and web worker | MIT |
| `js/` | `@liftvane/js`, React and Next.js | MIT |
| `edge/` | `@liftvane/edge` and its platform adapters | MIT |
| `node/`, `php/`, `python/` | Server SDKs with the same interface | MIT |
| `woocommerce/` | WordPress plugin | GPL-2.0-or-later |
| `spec/` | Shared test vectors and the conformance runner | MIT |

Every SDK assigns the same visitor to the same variant, checked against the shared vectors in `spec/`.

The SDKs are in early development; the first releases are planned for 2027.

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

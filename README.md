<div align="center">

# SaqrSec

**Autonomous penetration testing that keeps its receipts.**

Self-hosted multi-agent offensive security. A planner explores, workers run real tools,
and every finding stays bound to the assets and HTTP traffic that prove it.

[![License: AGPL-3.0](https://img.shields.io/badge/license-AGPL--3.0-blue.svg)](LICENSE)

[Quick start](#quick-start) · [Install guide](saqr-INSTALL.md) · [How it works](#how-it-works) · [Security](saqr-SECURITY.md) · [Credits & license](#credits--license)

</div>

---

> **About this fork**
>
> SaqrSec is a rebranded fork of **[ARTEX](https://github.com/BaaRai/ARTEX)** by BaaRai and
> its contributors (itself a community continuation of Autumn-27/ARTEX). All credit for the
> original design and implementation belongs to the upstream authors.
>
> Changes in this fork so far: project name (ARTEX → SaqrSec), file renaming with a `saqr-`
> prefix (see [SAQRSEC-RENAMES.md](SAQRSEC-RENAMES.md)), and identifier updates to match.
> No functional changes are intended. SaqrSec is distributed under the same
> **GNU Affero General Public License v3.0** as upstream; see [LICENSE](LICENSE) and
> [NOTICE.md](NOTICE.md).

SaqrSec is a self-hosted, LLM-driven penetration testing platform. It is not a chat wrapper
around a scanner: a planner splits a goal into intents, workers execute them with real tools,
and the results are written back into **two linked graphs** — one for what you know about the
target, one for how the test is progressing. Every finding can carry the captured request and
response that justify it, and every autonomous action passes through scope rules, approval
gates and budgets.

- **It explores, it doesn't chat.** Goal decomposition, intent dispatch, worker execution and
  write-back form a closed loop that keeps advancing until the goal is proven.
- **Two graphs, one audit trail.** The shared asset graph says *what exists*; the per-task
  exploration graph says *what was tried, what it produced, and why*. Anchors link the two.
- **Findings with evidence.** A recording MITM proxy and a browser extension capture real
  traffic; findings, evidence quotes and retests are tied to the exact request/response.
- **Autonomy with brakes.** Human-in-the-loop approvals, argv-prefix rules, scope/deny gates,
  token and turn budgets, a target noise governor, and prompt-injection framing on tool output.
- **Self-hosted and model-agnostic.** One Go binary with the Next.js UI embedded, PostgreSQL,
  your own Anthropic/OpenAI-compatible endpoint, or a local Ollama.

---

## Quick start

> First time installing? [saqr-INSTALL.md](saqr-INSTALL.md) has the full Docker setup, the
> first login with the setup token, and fixes for common installation errors.
> Note the renamed files in this fork: `saqr-docker-compose.yml` and `saqr.env.example`.

```bash
git clone https://github.com/<your-username>/saqrsec.git
cd saqrsec
cp saqr.env.example .env        # set POSTGRES_PASSWORD, SAQRSEC_RUNNER_TOKEN (and optionally an LLM key)
docker compose -f saqr-docker-compose.yml build saqrsec saqrsec-runner
docker compose -f saqr-docker-compose.yml --profile build-only build saqrsec-worker saqrsec-egress-proxy
docker compose -f saqr-docker-compose.yml up -d   # starts PostgreSQL, the panel and the runner
```

The `saqrsec-worker` and `saqrsec-egress-proxy` images are build-only services: the runner
instantiates them per task from the Docker socket, so build them before the first task or it
will fail with `No such image`.

Open **http://localhost:8787**. On the first visit `/setup` asks for the one-time setup token
printed at startup:

```bash
docker compose -f saqr-docker-compose.yml logs saqrsec | grep "Setup token"
```

## How it works

1. **Planner** — decomposes your goal into intents and keeps the exploration graph current.
2. **Workers** — execute intents with real offensive-security tools in isolated containers.
3. **Graphs** — results are written into the asset graph and the exploration graph, linked by
   anchors, so every claim traces back to evidence.
4. **Findings** — reported issues carry the captured HTTP request/response that prove them and
   can be retested.
5. **Guardrails** — scope rules, deny gates, human approval for sensitive actions, and token /
   turn budgets bound the autonomy.

## Configuration

Copy `saqr.env.example` to `.env` and set at minimum:

- `POSTGRES_PASSWORD` — database password
- `SAQRSEC_RUNNER_TOKEN` — shared token between panel and runner
- An LLM provider key/endpoint (Anthropic, OpenAI-compatible, or local Ollama), configured in
  **System → LLM** after first login

See [saqr-INSTALL.md](saqr-INSTALL.md) for all options.

## Authorized use only

SaqrSec is an offensive-security tool. Use it **only** on systems you own or have explicit
written authorization to test, within the agreed scope. Unauthorized testing may be illegal.
You are responsible for how you use it.

## Roadmap for this fork

- [ ] Arabic UI and documentation
- [ ] Ready-made lab targets for safe local practice
- [ ] Arabic report templates

## Credits & license

- Original project: **[ARTEX](https://github.com/BaaRai/ARTEX)** by BaaRai and contributors,
  a community continuation of Autumn-27/ARTEX.
- This fork (SaqrSec) keeps the upstream copyright notices and is licensed under the
  **GNU Affero General Public License v3.0** — see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).
- If you run a modified version as a network service, AGPL-3.0 requires offering its source
  to its users.

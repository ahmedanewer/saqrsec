# SAQRSEC MCP Stdio Server (`saqrsec-mcp-server`)

`cmd/saqrsec-mcp-server` exposes a running SAQRSEC instance over the Model Context Protocol (MCP) JSON-RPC 2.0 stdio transport so external MCP clients and IDEs can inspect tasks, coverage, findings, egress posture, and reports, or start tasks and finding retests via SAQRSEC's authenticated HTTP API.

## Build

```bash
go build -trimpath -o saqrsec-mcp-server ./cmd/saqrsec-mcp-server
```

## Configuration

| Environment variable | Required | Description |
| --- | --- | --- |
| `SAQRSEC_URL` | Yes | Base `http://` or `https://` URL of the SAQRSEC server (for example `http://127.0.0.1:8787`). Credentials embedded in the URL are rejected. |
| `SAQRSEC_TOKEN` | Recommended | Operator Bearer JWT sent in `Authorization: Bearer <token>`. Never logged or echoed in errors. |

## Security Boundaries

- **No approval bypass**: target-gate and command-intercept approvals remain human-only in the SAQRSEC Web UI and are intentionally not exposed as MCP tools.
- **No redirect following**: HTTP redirects are refused so Bearer tokens cannot leak to another origin.
- **Strict ID validation**: `task_id` and `finding_id` must be positive integers before constructing API paths.
- **Bounded payloads**: JSON-RPC input lines are capped at 1 MiB and HTTP responses at 512 KiB.

## Available Tools

- Read-only: `saqrsec_health`, `saqrsec_list_tasks`, `saqrsec_get_task`, `saqrsec_list_findings`, `saqrsec_get_task_coverage`, `saqrsec_get_task_frontier`, `saqrsec_get_task_egress`, `saqrsec_get_task_report`
- Operator actions: `saqrsec_create_task`, `saqrsec_start_finding_retest`

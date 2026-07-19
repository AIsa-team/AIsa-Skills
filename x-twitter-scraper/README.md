# Xquik X/Twitter Skill

Use [Xquik](https://xquik.com) from AIsa agents or other compatible harnesses
for structured X/Twitter data, REST API integrations, remote MCP, exports,
monitoring, webhooks, and approved publishing.

Xquik is an independent third-party service. Not affiliated with X Corp. "Twitter" and "X" are trademarks of X Corp.

## Compatibility

Works with agentskills.io-compatible harnesses that support Markdown skills and
outbound HTTPS. Requires `XQUIK_API_KEY`.

## Features

- Search tweets and look up users, timelines, replies, quotes, and engagement.
- Export followers, following, replies, likes, lists, communities, and Spaces.
- Connect agents through the remote MCP endpoint at `https://xquik.com/mcp`.
- Monitor accounts and deliver signed webhook events.
- Run confirmation-gated publishing and account actions.

## Setup

```bash
export XQUIK_API_KEY="xq_YOUR_KEY"
```

Get a key at [dashboard.xquik.com](https://dashboard.xquik.com). Send it in the
`x-api-key` header for REST requests. Consult current documentation before using
an unfamiliar endpoint or quoting limits.

## Sources

- [Xquik documentation](https://docs.xquik.com)
- [REST API overview](https://docs.xquik.com/api-reference/overview)
- [OpenAPI specification](https://xquik.com/openapi.json)
- [MCP setup](https://docs.xquik.com/mcp/overview)
- [Source repository](https://github.com/Xquik-dev/x-twitter-scraper)

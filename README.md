# Hello MCP Server

A minimal [FastMCP](https://gofastmcp.com) server with a `hello` tool,
ready to deploy to [Prefect Horizon](https://horizon.prefect.io).

## Tools

| Tool    | Description               | Args           |
|---------|---------------------------|----------------|
| `hello` | Greets someone by name    | `name: str`    |

---

## 🚀 Deploy to Prefect Horizon

### One-time setup

1. Push this repo to GitHub (public or private).
2. Go to [horizon.prefect.io](https://horizon.prefect.io) and sign in.
3. Click **New Server → Connect GitHub repo**.
4. Select this repo. Horizon will auto-detect `server.py:mcp`.
5. Click **Deploy** — your production URL is live in ~60 seconds.

### Ongoing deploys

Every push to `main` triggers an automatic redeploy.  
Pull requests get isolated **preview deployments** at their own URL.

```bash
git add .
git commit -m "feat: update hello tool"
git push origin main   # → Horizon auto-deploys
```

### Verify with Horizon Inspector

After deploying, use Horizon's built-in **Inspector** to call the `hello`
tool and confirm it returns the expected greeting.

---

## 💻 Local Development

### Prerequisites

```bash
pip install fastmcp
```

### Run locally (Streamable HTTP)

```bash
python server.py
# Server running at http://localhost:8000/mcp
```

### Inspect locally

```bash
fastmcp inspect server.py:mcp
```

### Test with FastMCP client

```python
from fastmcp import Client

async with Client("http://localhost:8000/mcp") as c:
    result = await c.call_tool("hello", {"name": "Raj"})
    print(result)  # Hello, Raj! Welcome to FastMCP 🚀
```

---

## Connect to Claude / Cursor / VS Code

Once deployed to Horizon, paste your Horizon URL into any MCP client:

- **Claude for Work**: Settings → Connectors → Add custom connector → paste URL
- **Cursor**: `.cursor/mcp.json` → add `{ "url": "<your-horizon-url>" }`
- **VS Code**: `settings.json` → MCP servers block → paste URL

Horizon handles the OAuth 2.1 handshake automatically.

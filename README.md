### TL;DR
- Give Claude Code a read-only MCP tool that counts low-stock items in a synthetic inventory.
- Let the caller choose a non-negative stock threshold.
- Return only aggregates, not inventory records.
- Verify tool discovery and invocation over stdio before connecting the editor.

## Connect a local inventory tool

If a coding agent is reviewing a stock report, it may only need the number of entries at or below a threshold. This server returns counts for a fixed synthetic inventory. It accepts no file paths, makes no requests, and does not write data.

Create a Python 3.12 virtual environment, install `requirements.txt`, and run `smoke.py` with that interpreter. For Claude Code, copy the supplied `mcp.example.json` to `.mcp.json` in this project, replacing both paths with absolute paths to the environment's Python executable and `server.py`. Review the resulting configuration before approving it. See [Claude Code's local MCP setup](https://code.claude.com/docs/en/mcp#option-3-add-a-local-stdio-server). Ask Claude Code to call `count_low_stock` with a threshold of 2. The local protocol test does not validate the Claude Code interface.

## Keep website verification outside the tool

If a separate browser workflow encounters a CAPTCHA, stop and hand off to the operator. CapSolver can be evaluated separately for authorized QA on sites you own or administer. This server does not use it.

## FAQ

### Q: Does the tool accept arbitrary files?

No. Stock values are built into the example.

### Q: Do I need a secret to run the server?

No. The server communicates over local stdio.

### Q: Is the threshold inclusive?

Yes. A stock count equal to the threshold is counted.

### Q: What happens with a negative threshold?

The SDK rejects it against the tool schema.

### Q: Does it update inventory?

No. It only returns counts.

### Q: Is the inventory real?

No. All numbers are synthetic.

# Crochet & Knitting Studio MCP

A local, draft-only FastMCP server for **@CrochetKnitStudio, Karachi**.

## What it does

- Looks up common crochet and knitting stitches.
- Estimates yarn usage and skeins.
- Produces item-price estimates in Pakistani rupees (PKR).
- Calculates gauge from a swatch and suggests a direction for adjustment.

## Safety boundary

This server is deliberately offline. It cannot send messages or emails, contact customers, take payments, create invoices, delete data, or perform Git actions. Price results are drafts for the studio to review before sharing.

## Run locally

Create a virtual environment, install the project with its development tools, then run:

```bash
crochet-knit-studio-mcp
```

Run the tests with:

```bash
pytest
```

Yarn estimates are planning figures. Check the pattern, yarn label, and a finished swatch before buying yarn.

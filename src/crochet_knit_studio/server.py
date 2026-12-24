"""FastMCP entry point for Crochet & Knitting Studio."""

from fastmcp import FastMCP

from crochet_knit_studio.models import (
    GaugeCalculatorInput,
    PriceCalculatorInput,
    StitchLookupInput,
    YarnCalculatorInput,
)
from crochet_knit_studio.tools.gauge_calculator import gauge_calculator as calculate_gauge
from crochet_knit_studio.tools.price_calculator import price_calculator as calculate_price
from crochet_knit_studio.tools.stitch_lookup import stitch_lookup as lookup_stitch
from crochet_knit_studio.tools.yarn_calculator import yarn_calculator as calculate_yarn

mcp = FastMCP(
    "Crochet & Knitting Studio",
    instructions=(
        "Local draft-only assistant for CrochetKnitStudio, Karachi. "
        "It cannot contact customers, send messages, take payments, create invoices, or delete data."
    ),
)


@mcp.tool()
def stitch_lookup(input: StitchLookupInput) -> dict[str, object]:
    """Look up a common crochet or knitting stitch in the local catalogue."""
    return lookup_stitch(input)


@mcp.tool()
def yarn_calculator(input: YarnCalculatorInput) -> dict[str, object]:
    """Estimate yarn metres and skeins from dimensions, gauge, yarn weight, and buffer."""
    return calculate_yarn(input)


@mcp.tool()
def price_calculator(input: PriceCalculatorInput) -> dict[str, object]:
    """Create a PKR-only draft price estimate. It never charges or contacts anyone."""
    return calculate_price(input)


@mcp.tool()
def gauge_calculator(input: GaugeCalculatorInput) -> dict[str, object]:
    """Calculate a swatch gauge per 10 cm and compare it to an optional target."""
    return calculate_gauge(input)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()

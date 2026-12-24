"""Transparent, deterministic calculations for planning estimates."""

from decimal import Decimal, ROUND_HALF_UP

from crochet_knit_studio.models import YarnWeight

# Conservative planning factors. They estimate metres consumed per 1,000 stitches
# and make the estimate reproducible; a finished swatch should always override them.
METERS_PER_1000_STITCHES: dict[YarnWeight, float] = {
    YarnWeight.LACE: 42,
    YarnWeight.FINGERING: 55,
    YarnWeight.SPORT: 65,
    YarnWeight.DK: 78,
    YarnWeight.WORSTED: 95,
    YarnWeight.ARAN: 110,
    YarnWeight.BULKY: 135,
    YarnWeight.SUPER_BULKY: 165,
}


def round_pkr(value: float) -> int:
    return int(Decimal(str(value)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def calculate_yarn_meters(
    width_cm: float,
    height_cm: float,
    stitches_per_10cm: float,
    rows_per_10cm: float,
    yarn_weight: YarnWeight,
    waste_percent: float,
) -> tuple[float, float]:
    """Return estimated stitch count and metres, including the requested buffer."""
    estimated_stitches = (
        width_cm * height_cm * (stitches_per_10cm / 10) * (rows_per_10cm / 10)
    )
    base_meters = estimated_stitches / 1000 * METERS_PER_1000_STITCHES[yarn_weight]
    return estimated_stitches, base_meters * (1 + waste_percent / 100)

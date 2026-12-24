from crochet_knit_studio.models import GaugeCalculatorInput
from crochet_knit_studio.tools.gauge_calculator import gauge_calculator


def test_calculates_gauge_and_direction() -> None:
    result = gauge_calculator(GaugeCalculatorInput(
        swatch_stitches=22, swatch_rows=30, measured_width_cm=10,
        measured_height_cm=10, target_stitches_per_10cm=20, target_rows_per_10cm=28,
    ))
    assert result["actual_gauge"]["stitches_per_10cm"] == 22
    assert "larger hook or needle" in result["guidance"][0]

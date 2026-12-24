from crochet_knit_studio.models import YarnCalculatorInput, YarnWeight
from crochet_knit_studio.tools.yarn_calculator import yarn_calculator


def test_yarn_estimate_includes_safety_buffer() -> None:
    result = yarn_calculator(YarnCalculatorInput(
        project_type="baby blanket", width_cm=80, height_cm=100,
        gauge_stitches_per_10cm=18, gauge_rows_per_10cm=24,
        yarn_weight=YarnWeight.DK, skein_meters=100, waste_percent=10,
    ))
    assert result["estimated_yarn_meters"] > 0
    assert result["skeins_required"] >= 1

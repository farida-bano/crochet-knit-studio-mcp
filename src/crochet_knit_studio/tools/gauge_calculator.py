from crochet_knit_studio.models import GaugeCalculatorInput
from crochet_knit_studio.safety import draft_response


def _adjustment(actual: float, target: float, dimension: str) -> str:
    if abs(actual - target) < 0.05:
        return f"{dimension.capitalize()} gauge matches the target."
    if actual > target:
        return f"Your {dimension} gauge is tighter than target; try a larger hook or needle."
    return f"Your {dimension} gauge is looser than target; try a smaller hook or needle."


def gauge_calculator(input: GaugeCalculatorInput) -> dict[str, object]:
    stitches_per_10cm = input.swatch_stitches / input.measured_width_cm * 10
    rows_per_10cm = input.swatch_rows / input.measured_height_cm * 10
    result: dict[str, object] = {
        "actual_gauge": {
            "stitches_per_10cm": round(stitches_per_10cm, 2),
            "rows_per_10cm": round(rows_per_10cm, 2),
        }
    }
    if input.target_stitches_per_10cm is not None and input.target_rows_per_10cm is not None:
        result["target_gauge"] = {
            "stitches_per_10cm": input.target_stitches_per_10cm,
            "rows_per_10cm": input.target_rows_per_10cm,
        }
        result["guidance"] = [
            _adjustment(stitches_per_10cm, input.target_stitches_per_10cm, "stitch"),
            _adjustment(rows_per_10cm, input.target_rows_per_10cm, "row"),
        ]
    else:
        result["guidance"] = ["Save this gauge and compare it with your pattern's stated gauge."]
    return draft_response(**result)

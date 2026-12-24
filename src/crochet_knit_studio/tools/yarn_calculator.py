import math

from crochet_knit_studio.models import YarnCalculatorInput
from crochet_knit_studio.safety import draft_response
from crochet_knit_studio.services.calculations import calculate_yarn_meters


def yarn_calculator(input: YarnCalculatorInput) -> dict[str, object]:
    stitches, meters = calculate_yarn_meters(
        input.width_cm, input.height_cm, input.gauge_stitches_per_10cm,
        input.gauge_rows_per_10cm, input.yarn_weight, input.waste_percent,
    )
    skeins = math.ceil(meters / input.skein_meters)
    return draft_response(
        project_type=input.project_type,
        estimated_stitches=round(stitches),
        estimated_yarn_meters=round(meters, 1),
        skein_meters=input.skein_meters,
        skeins_required=skeins,
        waste_percent=input.waste_percent,
        assumptions=[
            "Estimate is based on the supplied finished dimensions and gauge.",
            "A yarn-weight planning factor was used; confirm against your pattern and swatch before buying yarn.",
        ],
    )

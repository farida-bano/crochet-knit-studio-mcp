from crochet_knit_studio.models import MaterialCost, PriceCalculatorInput
from crochet_knit_studio.tools.price_calculator import price_calculator


def test_price_is_a_pkr_draft_quote() -> None:
    result = price_calculator(PriceCalculatorInput(
        item_description="Crochet tote bag",
        materials=[MaterialCost(name="cotton yarn", quantity=3, unit_price_pkr=450)],
        labour_hours=4, hourly_rate_pkr=300, packaging_pkr=100,
        overhead_percent=10, profit_percent=25,
    ))
    assert result["currency"] == "PKR"
    assert result["quote_status"].startswith("draft")
    assert result["breakdown"]["recommended_price_pkr"] == 3644

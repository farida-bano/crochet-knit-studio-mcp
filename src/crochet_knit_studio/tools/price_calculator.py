from crochet_knit_studio.models import PriceCalculatorInput
from crochet_knit_studio.safety import draft_response
from crochet_knit_studio.services.calculations import round_pkr


def price_calculator(input: PriceCalculatorInput) -> dict[str, object]:
    materials = sum(item.quantity * item.unit_price_pkr for item in input.materials)
    labour = input.labour_hours * input.hourly_rate_pkr
    direct_cost = materials + labour + input.packaging_pkr + input.delivery_pkr
    overhead = direct_cost * input.overhead_percent / 100
    profit = (direct_cost + overhead) * input.profit_percent / 100
    quoted_price = direct_cost + overhead + profit
    return draft_response(
        item_description=input.item_description,
        currency="PKR",
        quote_status="draft — not an invoice and not a payment request",
        breakdown={
            "materials_pkr": round_pkr(materials),
            "labour_pkr": round_pkr(labour),
            "packaging_pkr": round_pkr(input.packaging_pkr),
            "delivery_pkr": round_pkr(input.delivery_pkr),
            "overhead_pkr": round_pkr(overhead),
            "profit_pkr": round_pkr(profit),
            "recommended_price_pkr": round_pkr(quoted_price),
        },
    )

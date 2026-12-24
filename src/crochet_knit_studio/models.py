"""Validated tool inputs used by the local MCP server."""

from enum import Enum
from pydantic import BaseModel, Field, model_validator


class Craft(str, Enum):
    CROCHET = "crochet"
    KNITTING = "knitting"


class YarnWeight(str, Enum):
    LACE = "lace"
    FINGERING = "fingering"
    SPORT = "sport"
    DK = "dk"
    WORSTED = "worsted"
    ARAN = "aran"
    BULKY = "bulky"
    SUPER_BULKY = "super_bulky"


class StitchLookupInput(BaseModel):
    craft: Craft
    query: str = Field(min_length=2, max_length=80, description="Stitch name or abbreviation.")
    terminology: str = Field(default="auto", pattern="^(auto|US|UK)$")


class YarnCalculatorInput(BaseModel):
    project_type: str = Field(min_length=2, max_length=80)
    width_cm: float = Field(gt=0, le=1000)
    height_cm: float = Field(gt=0, le=1000)
    gauge_stitches_per_10cm: float = Field(gt=0, le=100)
    gauge_rows_per_10cm: float = Field(gt=0, le=100)
    yarn_weight: YarnWeight
    skein_meters: float = Field(gt=0, le=10000)
    waste_percent: float = Field(default=10, ge=0, le=50)


class MaterialCost(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    quantity: float = Field(gt=0, le=10000)
    unit_price_pkr: float = Field(ge=0, le=10_000_000)


class PriceCalculatorInput(BaseModel):
    item_description: str = Field(min_length=2, max_length=160)
    materials: list[MaterialCost] = Field(default_factory=list, max_length=40)
    labour_hours: float = Field(default=0, ge=0, le=1000)
    hourly_rate_pkr: float = Field(default=0, ge=0, le=1_000_000)
    packaging_pkr: float = Field(default=0, ge=0, le=1_000_000)
    delivery_pkr: float = Field(default=0, ge=0, le=1_000_000)
    overhead_percent: float = Field(default=0, ge=0, le=100)
    profit_percent: float = Field(default=0, ge=0, le=300)


class GaugeCalculatorInput(BaseModel):
    swatch_stitches: int = Field(gt=0, le=10000)
    swatch_rows: int = Field(gt=0, le=10000)
    measured_width_cm: float = Field(gt=0, le=500)
    measured_height_cm: float = Field(gt=0, le=500)
    target_stitches_per_10cm: float | None = Field(default=None, gt=0, le=100)
    target_rows_per_10cm: float | None = Field(default=None, gt=0, le=100)

    @model_validator(mode="after")
    def target_is_complete(self) -> "GaugeCalculatorInput":
        if (self.target_stitches_per_10cm is None) != (self.target_rows_per_10cm is None):
            raise ValueError("Provide both target stitch and row gauge, or neither.")
        return self

from crochet_knit_studio.models import Craft, StitchLookupInput
from crochet_knit_studio.tools.stitch_lookup import stitch_lookup


def test_finds_crochet_abbreviation() -> None:
    result = stitch_lookup(StitchLookupInput(craft=Craft.CROCHET, query="sc"))
    assert result["found"] is True
    assert result["matches"][0]["name"] == "single crochet"
    assert result["draft_only"] is True


def test_unknown_stitch_is_recoverable() -> None:
    result = stitch_lookup(StitchLookupInput(craft=Craft.KNITTING, query="brioche"))
    assert result["found"] is False

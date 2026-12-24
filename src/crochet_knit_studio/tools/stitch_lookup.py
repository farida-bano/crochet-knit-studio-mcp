from crochet_knit_studio.models import StitchLookupInput
from crochet_knit_studio.safety import draft_response
from crochet_knit_studio.services.stitch_catalog import find_stitches


def stitch_lookup(input: StitchLookupInput) -> dict[str, object]:
    matches = find_stitches(input.craft.value, input.query)
    if not matches:
        return draft_response(
            found=False,
            message="No exact stitch match in the local catalogue. Try a full name or common abbreviation.",
            matches=[],
        )
    return draft_response(found=True, terminology=input.terminology, matches=matches)

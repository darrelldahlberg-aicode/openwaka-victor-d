"""Internal draft function for a verified workspace handler. No webhook or gateway."""
from paired import paired


def draft(actor, team, owner, workspace, text, batch):
    if not owner or not workspace or (actor,team) != (owner,workspace):
        raise PermissionError("owner only")
    if text not in ("sam review", "victor review"):
        raise ValueError("unsupported task")
    result = paired(batch)
    n = result["total"]
    if text == "sam review":
        message = f"Sam | {n} photos. SAM 2 shortlisted {result['sam2']}. BiRefNet shortlisted {result['birefnet']}. Both shortlisted {result['both']}."
    else:
        repairs = len(result["repair"])
        message = f"Victor | Inspect {n-repairs} at full resolution. Repair {repairs}. Nothing published."
    return {"draft":message,"publish":False}

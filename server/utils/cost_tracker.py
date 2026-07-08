"""Best-effort MuAPI video-generation cost estimate for a single pipeline run.

IMPORTANT — these are ESTIMATES, not MuAPI-verified prices. This codebase has
no pricing data anywhere (no cost tracking, no rate table, nothing in the
README), and MuAPI's own pricing page/API was unreachable when this was
written. The only real, sourced number available was a sibling AiGeekHub
app's (Open-AI-UGC) published rate for the BASE Seedance 2 tier:
1000 credits / $5.00 = $0.005/credit, at 50 credits/second = $0.25/second.

This app calls Seedance 2 **VIP** (a higher tier, not confirmed to be priced
the same as base) and Kling v2.1 Master as a fallback (no published rate
found at all). Both are approximated at that same $0.25/sec here as the
closest available anchor — not because either is known to actually cost
that. Image generation and LLM/agent calls (screenwriter, storyboard
artist, character extractor) are not priced at all: no source could be
found for them, so they're simply not counted, and the total below
therefore under-counts real MuAPI spend for a run.

If you have real MuAPI pricing, replace the constants below and consider
adding image/LLM pricing too.
"""

SEEDANCE_2_USD_PER_SECOND = 0.25
KLING_MASTER_USD_PER_SECOND = 0.25  # unverified — see module docstring


class CostTracker:
    def __init__(self):
        self.total_usd = 0.0

    def record_video(self, model: str, duration_seconds: int, sandbox: bool = False) -> None:
        if sandbox:
            return  # placeholder video from the no-API-key fallback — nothing was billed
        rate = SEEDANCE_2_USD_PER_SECOND if "seedance" in model.lower() else KLING_MASTER_USD_PER_SECOND
        self.total_usd += duration_seconds * rate

    def summary(self) -> dict:
        return {
            "cost_usd": round(self.total_usd, 4),
            "note": (
                "Approximate video-generation cost only (Seedance 2 VIP / Kling "
                "Master at ~$0.25/sec, extrapolated from a sibling app's published "
                "rate for a different pricing tier — not MuAPI-verified for this "
                "app's exact models). Image generation and LLM/agent calls are not "
                "priced at all, so this under-counts total MuAPI spend for a run."
            ),
        }

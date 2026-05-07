"""Model construction helpers for COBRApy-based metabolic models."""

from __future__ import annotations

import cobra


def create_empty_model(model_id: str = "cg_ppp_flux_model") -> cobra.Model:
    """Create an empty COBRApy model ready for reaction and metabolite curation."""
    return cobra.Model(model_id)


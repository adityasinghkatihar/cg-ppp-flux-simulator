"""Flux analysis utilities for Candida glabrata metabolic models."""

from __future__ import annotations


def summarize_solution(solution) -> dict[str, float | str]:
    """Return a small summary from a COBRApy optimization solution."""
    return {
        "status": solution.status,
        "objective_value": float(solution.objective_value),
    }


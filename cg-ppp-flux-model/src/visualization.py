"""Visualization helpers for flux analysis outputs."""

from __future__ import annotations

import matplotlib.pyplot as plt
import networkx as nx


def draw_network(graph: nx.Graph) -> None:
    """Draw a small metabolic network graph with deterministic layout."""
    positions = nx.spring_layout(graph, seed=42)
    nx.draw_networkx(graph, positions, with_labels=True)
    plt.tight_layout()


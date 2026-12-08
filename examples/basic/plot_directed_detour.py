"""
Compare one-way detours
=======================

A message starts at A and travels in the direction of each arrow. When D
closes, can a new connection between C and E get the message to E? Predict
the result for each direction before reading the labels under the drawings.

Each panel keeps the same positions. Its caption lists the destinations
returned by :func:`networkx.descendants`, which excludes the starting point.
This five-place example adapts Aaron Breitbarth's
`Knot Laboratory <https://breitbarth.github.io/breitbarth/lab/knot.html>`_.
The example code was developed with artificial intelligence assistance.
"""

import matplotlib.pyplot as plt
import networkx as nx

network = nx.DiGraph([("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")])
closed = network.copy()
closed.remove_node("D")

toward_e = closed.copy()
toward_e.add_edge("C", "E")
away_from_e = closed.copy()
away_from_e.add_edge("E", "C")

positions = {"A": (0, 0), "B": (1, 0.7), "C": (1, -0.7), "D": (2, 0), "E": (3, 0)}
cases = [
    ("All places open", network),
    ("D closes", closed),
    ("Detour from C to E", toward_e),
    ("Detour from E to C", away_from_e),
]

fig, axes = plt.subplots(2, 2, figsize=(9, 6), layout="constrained")
for ax, (label, graph) in zip(axes.flat, cases):
    destinations = sorted(nx.descendants(graph, "A"))
    colors = ["#97cfbc" if node == "A" or node in destinations else "#e6e7e7" for node in graph]
    nx.draw_networkx(
        graph,
        pos=positions,
        ax=ax,
        node_color=colors,
        edgecolors="#20313a",
        node_size=650,
        arrowsize=20,
    )
    ax.set_xlim(-0.5, 3.5)
    ax.set_ylim(-1.2, 1.2)
    ax.set_title(label)
    ax.text(0.5, 0.02, "A can reach: " + ", ".join(destinations), ha="center", transform=ax.transAxes)
    ax.set_axis_off()

plt.show()

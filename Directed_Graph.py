# Directed Graph using Udupi Tourist Places

import networkx as nx
import matplotlib.pyplot as plt

# CREATE DIRECTED GRAPH

DG = nx.DiGraph()

# Tourist Places as Nodes
places = [
    "Udupi",
    "Malpe",
    "Manipal",
    "Kaup",
    "KodiBeach",
    "Maravanthe",
    "KrishnaTemple",
    "StMarysIsland"
]

DG.add_nodes_from(places)

# Directed Edges with Distance (km)
edges = [
    ("Udupi", "Malpe", 6),
    ("Malpe", "StMarysIsland", 7),
    ("Udupi", "Manipal", 5),
    ("Manipal", "Kaup", 12),
    ("Kaup", "Udupi", 14),
    ("Manipal", "KodiBeach", 20),
    ("KodiBeach", "Maravanthe", 18),
    ("KrishnaTemple", "Udupi", 2),
    ("Udupi", "KrishnaTemple", 2),
    ("Malpe", "KodiBeach", 15)
]

DG.add_weighted_edges_from(edges)

# VISUALIZE DIRECTED GRAPH

plt.figure(figsize=(10, 7))

# Use shell_layout for better visual clarity
pos = nx.shell_layout(DG)

nx.draw(
    DG,
    pos,
    with_labels=True,
    node_color="lightgreen",
    node_size=2500,
    font_size=10,
    arrows=True,
    arrowstyle='->',
    arrowsize=20
)

edge_labels = nx.get_edge_attributes(DG, 'weight')

nx.draw_networkx_edge_labels(
    DG,
    pos,
    edge_labels=edge_labels
)

plt.title("Directed Graph of Udupi Tourist Places")
plt.axis('off') # Remove axes for cleaner visualization
plt.show()

# GRAPH COLORING
# Adjacent nodes should not have same color

print("\n----- Graph Coloring -----")

# Convert directed graph to undirected for coloring
UG = DG.to_undirected()

coloring = nx.coloring.greedy_color(
    UG,
    strategy="largest_first"
)

# Display colors
for node, color in coloring.items():
    print(f"{node} --> Color {color}")

# Color mapping
color_map = {
    0: "red",
    1: "blue",
2: "green",
    3: "yellow",
    4: "orange"
}

node_colors = [color_map[coloring[node]] for node in DG.nodes()]

# VISUALIZE COLORED GRAPH

plt.figure(figsize=(10, 7))

nx.draw(
    DG,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=2500,
    font_size=10,
    arrows=True,
    arrowstyle='->',
    arrowsize=20
)

nx.draw_networkx_edge_labels(
    DG,
    pos,
    edge_labels=edge_labels
)

plt.title("Proper Coloring of Directed Graph")
plt.axis('off') # Remove axes for cleaner visualization
plt.show()


# MINIMUM SPANNING TREE
# For directed graph:
# Convert to undirected graph first


print("\n----- Minimum Spanning Tree -----")

mst = nx.minimum_spanning_tree(UG)

for u, v, data in mst.edges(data=True):
    print(f"{u} -- {v} : {data['weight']} km")

# VISUALIZE MST

plt.figure(figsize=(10, 7))

# Use shell_layout for better visual clarity
mst_pos = nx.shell_layout(mst)

nx.draw(
    mst,
    mst_pos,
    with_labels=True,
    node_color="orange",
    node_size=2500,
    font_size=10
)

mst_edge_labels = nx.get_edge_attributes(mst, 'weight')

nx.draw_networkx_edge_labels(
    mst,
    mst_pos,
    edge_labels=mst_edge_labels
)

plt.title("Minimum Spanning Tree")
plt.axis('off') # Remove axes for cleaner visualization
plt.show()

# CHECK IF GRAPH HAS CYCLE

print("\n----- Cycle Detection -----")

if nx.is_directed_acyclic_graph(DG):
    print("Graph does NOT contain a cycle")
else:
    print("Graph contains cycle(s)")

# LIST ALL SIMPLE CYCLE

print("\n----- All Simple Cycles -----")

cycles = list(nx.simple_cycles(DG))

if len(cycles) == 0:
    print("No simple cycles found")
else:
    for i, cycle in enumerate(cycles, start=1):
        print(f"Cycle {i}: {cycle}")
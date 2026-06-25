
import networkx as nx
import matplotlib.pyplot as plt


UG = nx.Graph()

# Tourist places as nodes
places = [
    "Udupi",
    "Malpe",
    "Kaup",
    "Manipal",
    "StMarysIsland",
    "KrishnaTemple",
    "Maravanthe",
    "KodiBeach"
]

UG.add_nodes_from(places)

# ROUTES WITH DISTANCE (KM)


edges = [
    ("Udupi", "Malpe", 6),
    ("Udupi", "Manipal", 5),
    ("Udupi", "KrishnaTemple", 2),
    ("Malpe", "StMarysIsland", 7),
    ("Malpe", "KodiBeach", 15),
    ("Kaup", "Manipal", 12),
    ("Kaup", "Udupi", 14),
    ("Maravanthe", "KodiBeach", 18),
    ("Manipal", "KodiBeach", 20),
    ("KrishnaTemple", "Malpe", 8)
]

UG.add_weighted_edges_from(edges)

# VISUALIZE UNDIRECTED GRAPH

plt.figure(figsize=(10, 7))

pos = nx.spring_layout(UG, seed=42)

nx.draw(
    UG,
    pos,
    with_labels=True,
    node_color="lightblue",
    node_size=2500,
    font_size=10,
    font_weight="bold"
)

edge_labels = nx.get_edge_attributes(UG, 'weight')

nx.draw_networkx_edge_labels(
    UG,
    pos,
    edge_labels=edge_labels
)

plt.title("Undirected Graph of Udupi Tourist Places")

plt.show()

# EULERIAN PATH / CIRCUIT

print("\n----- Eulerian Path / Circuit -----")

if nx.is_eulerian(UG):

    print("Graph HAS an Eulerian Circuit")

    circuit = list(nx.eulerian_circuit(UG))

    print("\nEulerian Circuit:")

    for edge in circuit:
        print(edge)

elif nx.has_eulerian_path(UG):

    print("Graph HAS an Eulerian Path")

    path = list(nx.eulerian_path(UG))

    print("\nEulerian Path:")

    for edge in path:
        print(edge)

else:
    print("Graph has NO Eulerian Path or Circuit")

# CONNECTED COMPONENTS

print("\n----- Connected Components -----")

components = list(nx.connected_components(UG))

print("Number of Connected Components:", len(components))

for i, comp in enumerate(components, start=1):
    print(f"Component {i}: {comp}")

# CUT VERTICES (ARTICULATION POINTS)

print("\n----- Cut Vertices -----")

cut_vertices = list(nx.articulation_points(UG))

print("Cut Vertices:", cut_vertices)

# CUT EDGES (BRIDGES)

print("\n----- Cut Edges -----")

cut_edges = list(nx.bridges(UG))

print("Cut Edges:", cut_edges)


# SHORTEST PATH FROM UDUPI TO ALL PLACES

print("\n----- Shortest Paths from Udupi to All Places -----")

source = "Udupi"

# Get shortest paths
all_paths = nx.single_source_dijkstra_path(
    UG,
    source=source,
    weight='weight'
)

# Get shortest distances
all_distances = nx.single_source_dijkstra_path_length(
    UG,
    source=source,
    weight='weight'
)

# Display all shortest paths
for destination in all_paths:

    print(f"\nShortest Path from {source} to {destination}:")

    print(" -> ".join(all_paths[destination]))

    print("Total Distance:", all_distances[destination], "km")

# PLANAR OR NONPLANAR

print("\n----- Planarity Check -----")

is_planar, _ = nx.check_planarity(UG)

if is_planar:
    print("Graph is PLANAR")
else:
    print("Graph is NON-PLANAR")

# GRAPH COLORING

print("\n----- Proper Graph Coloring -----")

# Greedy Coloring Algorithm
coloring = nx.coloring.greedy_color(
    UG,
    strategy="largest_first"
)

# Display colors
for node, color in coloring.items():
    print(f"{node} --> Color {color}")

# VISUALIZE GRAPH COLORING

color_map = {
    0: "red",
    1: "green",
    2: "blue",
    3: "yellow",
    4: "orange",
    5: "pink"
}

node_colors = [color_map[coloring[node]] for node in UG.nodes()]

plt.figure(figsize=(10, 7))

pos = nx.spring_layout(UG, seed=42)

nx.draw(
    UG,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=2500,
    font_size=10,
    font_weight="bold"
)

edge_labels = nx.get_edge_attributes(UG, 'weight')

nx.draw_networkx_edge_labels(
    UG,
    pos,
    edge_labels=edge_labels
)

plt.title("Proper Graph Coloring of Udupi Tourist Places")

plt.show()

# MINIMUM SPANNING TREE

print("\n----- Minimum Spanning Tree -----")

mst = nx.minimum_spanning_tree(UG)

print("Edges in MST:")

for u, v, data in mst.edges(data=True):
    print(f"{u} -- {v} : {data['weight']} km")


# VISUALIZE MINIMUM SPANNING TREE

plt.figure(figsize=(10, 7))

pos = nx.spring_layout(mst, seed=20)

nx.draw(
    mst,
    pos,
    with_labels=True,
    node_color="orange",
    node_size=2500,
    font_size=10,
    font_weight="bold"
)

edge_labels = nx.get_edge_attributes(mst, 'weight')

nx.draw_networkx_edge_labels(
    mst,
    pos,
    edge_labels=edge_labels
)

plt.title("Minimum Spanning Tree - Udupi Tourist Graph")

plt.show()
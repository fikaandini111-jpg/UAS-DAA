from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

NODES_FILE = DATA_DIR / "disaster_routing_nodes_L5_5000.csv"
EDGES_FILE = DATA_DIR / "disaster_routing_edges_L5_50000.csv"
ITEMS_FILE = DATA_DIR / "disaster_allocation_items_S5_2000.csv"

SOURCE_NODE = 0
# Tujuan default: node_id terbesar. Ganti sesuai posko tujuan yang ditentukan.
TARGET_NODE = 4999
TRUCK_CAPACITY = 5000
UNDIRECTED_GRAPH = True
BACKTRACKING_TIME_LIMIT = 10.0

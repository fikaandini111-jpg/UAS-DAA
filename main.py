from config import (
    NODES_FILE, EDGES_FILE, ITEMS_FILE, SOURCE_NODE, TARGET_NODE,
    TRUCK_CAPACITY, UNDIRECTED_GRAPH, BACKTRACKING_TIME_LIMIT
)
from data_loader import load_nodes, load_edges, load_items
from routing_dijkstra import dijkstra
from routing_dnc import divide_and_conquer_route
from knapsack_dp import dynamic_programming
from knapsack_backtracking import backtracking
from benchmark import measure, print_metric

def show_route(name, result):
    cost, path = result[:2]
    print(f"\n{name}")
    print("Cost minimum :", cost)
    print("Jumlah node  :", len(path))
    if path:
        print("Rute         :", " -> ".join(map(str, path[:25])),
              "..." if len(path) > 25 else "")
    else:
        print("Tujuan tidak terjangkau.")


def show_load(name, result):
    value, chosen = result[:2]
    total_weight = sum(x["weight_kg"] for x in chosen)
    print(f"\n{name}")
    print("Total urgency :", value)
    print("Total berat   :", total_weight, "kg")
    print("Jumlah barang :", len(chosen))
    print("ID barang     :", [x["item_id"] for x in chosen[:40]],
          "..." if len(chosen) > 40 else "")


def main():
    print("=== MEMBACA DATASET ===")
    nodes, node_rows = load_nodes(NODES_FILE)
    edges, edge_rows = load_edges(EDGES_FILE, UNDIRECTED_GRAPH)
    items = load_items(ITEMS_FILE)
    target = TARGET_NODE if TARGET_NODE is not None else max(nodes)

    print(f"Simpul: {len(nodes):,} | Baris edges: {len(edge_rows):,} "
          f"| Barang: {len(items):,}")
    print(f"Rute: {SOURCE_NODE} -> {target} | Kapasitas truk: {TRUCK_CAPACITY} kg")

    print("\n=== TUGAS 1: RUTE ===")
    result, metric = measure(dijkstra, nodes, edges, SOURCE_NODE, target)
    show_route("Greedy – Dijkstra", result)
    print_metric("Dijkstra", metric)

    result_dnc, metric_dnc = measure(
        divide_and_conquer_route, nodes, edges, SOURCE_NODE, target
    )
    show_route("Divide and Conquer", result_dnc)
    print("Jumlah wilayah:", result_dnc[2])
    print_metric("Divide and Conquer", metric_dnc)
    if result[0] != result_dnc[0]:
        print("PERINGATAN: cost Dijkstra dan D&C berbeda; periksa graf/data.")

    print("\n=== TUGAS 2: MUATAN ===")
    result_dp, metric_dp = measure(dynamic_programming, items, TRUCK_CAPACITY)
    show_load("Dynamic Programming (kendala berat)", result_dp)
    print_metric("Dynamic Programming", metric_dp)

    result_bt, metric_bt = measure(
        backtracking, items, TRUCK_CAPACITY, BACKTRACKING_TIME_LIMIT, True
    )
    show_load("Backtracking (mandatory/forbidden aktif)", result_bt)
    print_metric("Backtracking", metric_bt)
    print("Kedalaman indeks:", result_bt[2]["depth"])
    print("Timeout:", result_bt[2]["timed_out"])
    print("\nCatatan: DP hanya mengoptimalkan batas berat. Backtracking menerapkan aturan pasangan.")

if __name__ == "__main__":
    main()


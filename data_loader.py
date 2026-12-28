import csv
from pathlib import Path


def read_csv(path):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File CSV tidak ditemukan: {path}")
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError(f"CSV tidak memiliki header: {path}")
        return list(reader), set(reader.fieldnames)


def as_int(value, column):
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"Kolom {column} harus angka, nilai ditemukan: {value!r}")
    if not number.is_integer():
        raise ValueError(f"Kolom {column} harus bilangan bulat: {value!r}")
    return int(number)


def load_nodes(path):
    rows, columns = read_csv(path)
    if "node_id" not in columns:
        raise ValueError("Kolom node_id tidak ditemukan pada CSV simpul.")
    nodes = {as_int(row["node_id"], "node_id") for row in rows}
    return nodes, rows


def load_edges(path, undirected=True):
    rows, columns = read_csv(path)
    required = {"u", "v", "cost"}
    if not required.issubset(columns):
        raise ValueError(f"Kolom jalur wajib: {sorted(required)}")
    edges = []
    for row in rows:
        u, v = as_int(row["u"], "u"), as_int(row["v"], "v")
        cost = float(row["cost"])
        if cost < 0:
            raise ValueError("Nilai cost negatif tidak didukung Dijkstra.")
        edges.append((u, v, cost))
        if undirected:
            edges.append((v, u, cost))
    return edges, rows


def load_items(path):
    rows, columns = read_csv(path)
    required = {"item_id", "weight_kg", "urgency_value"}
    if not required.issubset(columns):
        raise ValueError(f"Kolom barang wajib: {sorted(required)}")
    items = []
    for row in rows:
        items.append({
            "item_id": as_int(row["item_id"], "item_id"),
            "category": row.get("category", ""),
            "weight_kg": as_int(row["weight_kg"], "weight_kg"),
            "urgency_value": as_int(row["urgency_value"], "urgency_value"),
            "service_time_min": as_int(row.get("service_time_min", 0) or 0, "service_time_min"),
            # Pada dataset ini angka 0 berarti tidak ada pasangan.
            "mandatory_partner_id": as_int(row.get("mandatory_partner_id", 0) or 0, "mandatory_partner_id"),
            "forbidden_partner_id": as_int(row.get("forbidden_partner_id", 0) or 0, "forbidden_partner_id"),
        })
    return items

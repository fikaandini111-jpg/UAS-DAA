import sys
import time

def backtracking(items, capacity, time_limit=None, use_constraints=True):
    order = sorted(items, key=lambda x: x["urgency_value"] / max(x["weight_kg"], 1e-9), reverse=True)
    n = len(order)
    sys.setrecursionlimit(max(sys.getrecursionlimit(), n + 1000))
    by_id = {it["item_id"]: it for it in items}

    # Barang -> daftar barang yang tidak boleh bersamanya (dua arah)
    conflicts = {key: set() for key in by_id}
    if use_constraints:
        for it in items:
            ban = it["forbidden_partner_id"]
            if ban in by_id:
                conflicts[it["item_id"]].add(ban)
                conflicts[ban].add(it["item_id"])

    status = {}  # item_id -> True (diambil) / False (dilewati)
    chosen = []
    best = {"value": 0, "items": []}
    info = {"depth": 0, "timed_out": False}
    start = time.perf_counter()

    def group_of(it):
        # Barang + semua pasangan wajibnya yang belum diambil; None jika tidak bisa
        group, keys, key = [], set(), it["item_id"]
        while key not in keys and status.get(key) is not True:
            if key not in by_id or status.get(key) is False:
                return None
            keys.add(key)
            group.append(by_id[key])
            key = by_id[key]["mandatory_partner_id"] if use_constraints else 0
            if not key:
                break
        for k in keys:
            if any(c in keys or status.get(c) for c in conflicts[k]):
                return None
        return group

    def bound(i, weight, value):
        room = capacity - weight
        for k in range(i, n):
            it = order[k]
            if it["item_id"] in status:
                continue
            if it["weight_kg"] <= room:
                room -= it["weight_kg"]
                value += it["urgency_value"]
            else:
                return value + it["urgency_value"] * room / it["weight_kg"]
        return value

    def search(i, weight, value):
        if time_limit and time.perf_counter() - start > time_limit:
            info["timed_out"] = True
            return
        while i < n and order[i]["item_id"] in status:
            i += 1
        info["depth"] = max(info["depth"], i)
        if value > best["value"]:
            best["value"], best["items"] = value, chosen[:]
        if i == n or bound(i, weight, value) <= best["value"]:
            return

        it = order[i]
        group = group_of(it)
        if group:
            w = sum(x["weight_kg"] for x in group)
            if weight + w <= capacity:
                for x in group:
                    status[x["item_id"]] = True
                chosen.extend(group)
                search(i + 1, weight + w, value + sum(x["urgency_value"] for x in group))
                del chosen[-len(group):]
                for x in group:
                    del status[x["item_id"]]

        if not info["timed_out"]:
            status[it["item_id"]] = False
            search(i + 1, weight, value)
            del status[it["item_id"]]

    search(0, 0, 0)
    return best["value"], best["items"], info
from array import array


def dynamic_programming(items, capacity):
    """
    0/1 Knapsack untuk batas berat saja.
    Kolom mandatory/forbidden sengaja tidak diterapkan di DP, sesuai instruksi
    dokumen yang meminta DP fokus pada kapasitas berat terlebih dahulu.
    """
    if capacity < 0:
        raise ValueError("Kapasitas tidak boleh negatif.")
    n = len(items)
    dp = array("q", [0]) * (capacity + 1)
    # Satu byte per (barang, kapasitas) untuk merekonstruksi pilihan.
    decisions = [bytearray(capacity + 1) for _ in range(n)]

    for i, item in enumerate(items):
        weight = item["weight_kg"]
        value = item["urgency_value"]
        if weight == 0:
            if value > 0:
                for w in range(capacity + 1):
                    dp[w] += value
                    decisions[i][w] = 1
        elif weight <= capacity:
            for w in range(capacity, weight - 1, -1):
                candidate = dp[w - weight] + value
                if candidate > dp[w]:
                    dp[w] = candidate
                    decisions[i][w] = 1

    chosen = []
    remaining = capacity
    for i in range(n - 1, -1, -1):
        if decisions[i][remaining]:
            chosen.append(items[i])
            remaining -= items[i]["weight_kg"]
    chosen.reverse()
    return dp[capacity], chosen

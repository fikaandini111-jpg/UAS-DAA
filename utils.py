def normalize_int(value, field_name):
    """Konversi nilai CSV menjadi integer dengan pesan kesalahan yang jelas."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"Kolom {field_name!r} harus berisi angka, ditemukan: {value!r}")
    if not number.is_integer():
        raise ValueError(
            f"Kolom {field_name!r} harus bilangan bulat untuk algoritma ini: {value!r}"
        )
    return int(number)


def reconstruct_path(parent, source, target):
    """Menyusun jalur dari dictionary parent; mengembalikan [] jika tidak terjangkau."""
    if target == source:
        return [source]
    if target not in parent:
        return []
    path = []
    current = target
    seen = set()
    while current != source:
        if current in seen or current not in parent:
            return []
        seen.add(current)
        path.append(current)
        current = parent[current]
    path.append(source)
    path.reverse()
    return path

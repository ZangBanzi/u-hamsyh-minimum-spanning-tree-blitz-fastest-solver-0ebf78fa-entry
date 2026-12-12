import os


def solve(data):
    # Read the header first: trivial cases skip parsing the whole graph.
    head, _, _ = data.partition(b"\n")
    parts = head.split()
    if len(parts) < 2:
        return ""
    n, m = int(parts[0]), int(parts[1])
    if n == 1:
        return "0\n"
    if m < n - 1:
        return "-1\n"
    a = list(map(int, data.split()))
    # (weight, u, v) tuples built by zip in C; sorting them orders by weight.
    edges = list(zip(a[4::3], a[2::3], a[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find with path halving, inlined: a function call per edge is the
        # main cost once parsing and sorting are done in C.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue  # same component (loops land here too)
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return str(total) + "\n"
    return "-1\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        return
    cases = [x for x in names if x.endswith(".in")]
    if not cases:
        return
    os.makedirs(out_dir, exist_ok=True)
    for name in cases:
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write(solve(data))


if __name__ == "__main__":
    main()

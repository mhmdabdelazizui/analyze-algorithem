def allocate(total_mbps, users):
    items = [(name, w, v, v / w) for name, w, v in users]
    items.sort(key=lambda x: x[3], reverse=True)

    left = total_mbps
    total_value = 0.0
    rows = []
    for name, w, v, ratio in items:
        take = min(w, left)          
        gain = take * ratio
        rows.append((name, w, v, ratio, take, gain))
        total_value += gain
        left -= take
        if left == 0:
          
            idx = items.index((name, w, v, ratio))
            for n2, w2, v2, r2 in items[idx + 1:]:
                rows.append((n2, w2, v2, r2, 0, 0.0))
            break
    return rows, total_value


def print_table(rows, total_value, total_mbps):
    print(f"\nTotal line speed: {total_mbps} Mbps\n")
    header = f"{'User':<12}{'Asked':>7}{'Value':>8}{'Value/Mbps':>12}{'Given':>8}{'Gain':>9}"
    print(header)
    print("-" * len(header))
    for name, w, v, ratio, take, gain in rows:
        print(f"{name:<12}{w:>7}{v:>8}{ratio:>12.2f}{take:>8}{gain:>9.2f}")
    used = sum(r[4] for r in rows)
    print("-" * len(header))
    print(f"Used: {used} / {total_mbps} Mbps   |   Total value: {total_value:.2f}\n")


def read_users():
    users = []
    n = int(input("Number of users: "))
    for i in range(1, n + 1):
        name = input(f"User {i} name: ")
        w = float(input("  Requested Mbps: "))
        v = float(input("  Priority value: "))
        users.append((name, w, v))
    return users


if __name__ == "__main__":
    print("1) Lecture example (10 units: A 6/66, B 5/50, C 5/45 -> expect 106)")
    print("2) Enter my own data")
    choice = input("Choose: ").strip()

    if choice == "2":
        total = float(input("Total line speed (Mbps): "))
        data = read_users()
    else:
        total = 10
        data = [("A", 6, 66), ("B", 5, 50), ("C", 5, 45)]

    rows, total_value = allocate(total, data)
    print_table(rows, total_value, total)
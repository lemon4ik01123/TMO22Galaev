import sys


def loc_aps(k1, m, k2, p2, n2):
    if n2 > m:
        return -1, -1

    landing2 = (p2 - 1) * m + n2 - 1
    min_per_landing = (k2 - 1) // (landing2 + 1) + 1
    if landing2 == 0:
        max_per_landing = max(min_per_landing, k1)
    else:
        max_per_landing = (k2 - 1) // landing2

    if min_per_landing > max_per_landing:
        return -1, -1

    landing1 = (k1 - 1) // min_per_landing
    p1 = landing1 // m + 1
    n1 = landing1 % m + 1

    per_landing = min_per_landing
    while per_landing <= max_per_landing:
        landing1 = (k1 - 1) // per_landing
        if landing1 // m + 1 != p1:
            p1 = 0
        if landing1 % m + 1 != n1:
            n1 = 0
        if landing1 == 0 or (p1 == 0 and n1 == 0):
            break

        per_landing = (k1 - 1) // landing1 + 1

    return p1, n1


if __name__ == "__main__":
    k1, m, k2, p2, n2 = map(int, sys.stdin.buffer.read().split())
    print(*loc_aps(k1, m, k2, p2, n2))

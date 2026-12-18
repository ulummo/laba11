import time


def binary_search(lst, target):
    lo, hi = 0, len(lst) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if lst[mid] == target:
            return mid
        elif lst[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def binary_search_rec(lst, target, lo=0, hi=None):
    if hi is None:
        hi = len(lst) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if lst[mid] == target:
        return mid
    elif lst[mid] < target:
        return binary_search_rec(lst, target, mid + 1, hi)
    else:
        return binary_search_rec(lst, target, lo, mid - 1)


def linear_contains(lst, target):
    for x in lst:
        if x == target:
            return True
    return False


if __name__ == "__main__":
    lst = list(range(1_000_000))
    target = 999_999

    assert binary_search(lst, target) == target
    assert binary_search(lst, -5) == -1
    assert binary_search_rec(lst, target) == target
    assert binary_search_rec(lst, -5) == -1
    assert linear_contains(lst, target) is True
    assert linear_contains(lst, -5) is False

    t0 = time.perf_counter()
    binary_search(lst, target)
    t1 = time.perf_counter()
    print(f"binary_search (итеративный): {(t1 - t0) * 1e6:.2f} мкс")

    t0 = time.perf_counter()
    binary_search_rec(lst, target)
    t1 = time.perf_counter()
    print(f"binary_search (рекурсивный): {(t1 - t0) * 1e6:.2f} мкс")

    t0 = time.perf_counter()
    linear_contains(lst, target)
    t1 = time.perf_counter()
    print(f"linear_contains (аналог in): {(t1 - t0) * 1e6:.2f} мкс")

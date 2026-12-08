import random
import time
import sys

sys.setrecursionlimit(10000)


def partition(a, lo, hi, ascending):
    """Пивот = останній елемент. Усе, що має стояти ліворуч від пивота,
    обмінюється з першим «великим» елементом. Наприкінці пивот ставимо на місце i."""
    pivot = a[hi]
    i = lo
    for j in range(lo, hi):
        before = a[j] < pivot if ascending else a[j] > pivot
        if before:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi] = a[hi], a[i]
    return i


def _quick_sort(a, lo, hi, ascending):
    if lo >= hi:
        return
    p = partition(a, lo, hi, ascending)
    _quick_sort(a, lo, p - 1, ascending)
    _quick_sort(a, p + 1, hi, ascending)


def quick_sort(arr, ascending=True):
    """Сортує масив дробових чисел. ascending=True: за зростанням, False: за спаданням."""
    a = arr[:]                      # копія, щоб не змінювати вихідний масив
    _quick_sort(a, 0, len(a) - 1, ascending)
    return a


def is_sorted(arr, ascending=True):
    """TRUE, якщо масив впорядкований у заданому напрямку."""
    for i in range(len(arr) - 1):
        if ascending and arr[i] > arr[i + 1]:
            return False
        if not ascending and arr[i] < arr[i + 1]:
            return False
    return True


# --- для порівняння: проста сортировка (замініть на свої алгоритми з практичної №3) ---
def bubble_sort(arr, ascending=True):
    a = arr[:]
    n = len(a)
    for i in range(n):
        for j in range(n - i - 1):
            if (a[j] > a[j + 1]) == ascending:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def measure(func, arr, ascending):
    start = time.perf_counter()
    result = func(arr, ascending)
    return time.perf_counter() - start, result


if __name__ == "__main__":
    # перевірка на прикладі з завдання
    print(quick_sort([3, 7, 0, 1, 4, 2], True))    # [0, 1, 2, 3, 4, 7]
    print(quick_sort([3, 7, 0, 1, 4, 2], False))   # [7, 4, 3, 2, 1, 0]

    for n in (1_000, 10_000, 100_000):
        data = [random.uniform(-1000, 1000) for _ in range(n)]
        for asc in (True, False):
            t_q, res = measure(quick_sort, data, asc)
            line = f"n={n:>7} asc={asc!s:5} QuickSort: {t_q:.4f} c, sorted={is_sorted(res, asc)}"
            if n <= 10_000:             # O(n^2) на 100 000 буде дуже довго
                t_b, _ = measure(bubble_sort, data, asc)
                line += f" | Bubble: {t_b:.4f} c"
            print(line)
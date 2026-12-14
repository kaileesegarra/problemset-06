import random, time
import tabulate
from statistics import median


def ssort(L):
    for i in range(len(L)):
        m = L.index(min(L[i:]))
        L[i], L[m] = L[m], L[i]
    return L


def qsort(a, pivot_fn):
    # Use a stack instead of recursion to avoid hitting Python's recursion
    # limit when the first pivot is used on an already sorted list.
    result = []
    stack = [(False, a)]
    while stack:
        emit, part = stack.pop()
        if emit or len(part) <= 1:
            result.extend(part)
            continue
        pivot = pivot_fn(part)
        less = [x for x in part if x < pivot]
        equal = [x for x in part if x == pivot]
        greater = [x for x in part if x > pivot]
        # Push in reverse order so smaller elements are processed first.
        stack.append((False, greater))
        stack.append((True, equal))
        stack.append((False, less))
    return result


def time_search(sort_fn, mylist):
    """Return the sorting time in milliseconds."""
    start = time.perf_counter()
    sort_fn(mylist)
    return (time.perf_counter() - start) * 1000


def compare_sort(sizes=[50, 100, 150, 200, 300, 400, 500, 750, 1000, 1500],
                 shuffled=True, trials=5):
    """Return median times for fixed pivot, random pivot, selection, and sorted."""
    qsort_fixed_pivot = lambda a: qsort(a, lambda a: a[0])
    qsort_random_pivot = lambda a: qsort(a, random.choice)
    tim_sort = sorted
    methods = [qsort_fixed_pivot, qsort_random_pivot, ssort, tim_sort]
    result = []
    for size in sizes:
        times = [[] for _ in methods]
        for _ in range(trials):
            mylist = list(range(size))
            if shuffled:
                random.shuffle(mylist)
            for i, method in enumerate(methods):
                # Each algorithm receives the same input, and selection sort
                # cannot mutate another algorithm's input.
                times[i].append(time_search(method, mylist.copy()))
        result.append([size] + [median(t) for t in times])
    return result


def print_results(results):
    print(tabulate.tabulate(results,
                            headers=['n', 'qsort-fixed-pivot', 'qsort-random-pivot',
                                     'selection-sort', 'sorted'],
                            floatfmt='.4f', tablefmt='github'))


def test_print():
    print('Random permutations (ms)')
    print_results(compare_sort(shuffled=True))
    print('\nAlready sorted permutations (ms)')
    print_results(compare_sort(shuffled=False))


if __name__ == '__main__':
    random.seed(6610)
    test_print()

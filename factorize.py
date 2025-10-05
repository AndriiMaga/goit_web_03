from multiprocessing import Pool, cpu_count
import time


def divisor(n: int) -> list[int]:
    res = []
    for i in range(1, n+1):
        if n % i == 0:
            res.append(i)
    return res

def factorize(*numbers):
    return tuple(divisor(n) for n in numbers)


def parallel_factorize(*numbers):
    with Pool(cpu_count()) as p:
        lists = p.map(divisor, numbers)
        return tuple(lists)


a, b, c, d = factorize(128, 255, 99999, 10651060)

assert a == [1, 2, 4, 8, 16, 32, 64, 128]
assert b == [1, 3, 5, 15, 17, 51, 85, 255]
assert c == [1, 3, 9, 41, 123, 271, 369, 813, 2439, 11111, 33333, 99999]
assert d == [1, 2, 4, 5, 7, 10, 14, 20, 28, 35, 70, 140, 76079, 152158, 304316, 380395, 532553, 760790, 1065106, 1521580, 2130212, 2662765, 5325530, 10651060]

if __name__ == '__main__':
    start_1 = time.perf_counter()
    a, b, c, d = factorize(128, 255, 99999, 10651060)
    end_1 = time.perf_counter()
    result_1 = (end_1 - start_1)

    start_2 = time.perf_counter()
    a1, b1, c1, d1 = parallel_factorize(128, 255, 99999, 10651060)
    end_2 = time.perf_counter()
    result_2 = (end_2 - start_2)

    assert (a1, b1, c1, d1) == (a, b, c, d)
    print(f"sync: {result_1:.6f}s, parallel: {result_2:.6f}s")
    print(f"cpus: {cpu_count()}, speedup: {result_1 / result_2:.2f}x")


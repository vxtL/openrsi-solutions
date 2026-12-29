import check
from multiprocessing import Pool

def run(i):
    p = 500000000
    rng = (check.G, 570000000, 640000000, 675000000, 693000000, 704000000, 712000000, 719000000, 725000000, 731000000, 739000000, 749000000, 763000000, 790000000, check.S)
    check.check(p, (rng[i], rng[i + 1]))
if __name__ == '__main__':
    check.check(505000000)
    with Pool(4) as pool:
        pool.map(run, range(14))

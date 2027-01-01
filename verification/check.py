from fractions import Fraction as F
from itertools import product
from math import comb


def probability(z, hot):
    ans = F(1)
    for i, bit in enumerate(z):
        p = F(1,2) if i//2 == hot else F(1,4)
        ans *= p if bit else 1-p
    return ans


def main():
    for hot in [0, 1]:
        total = F(0)
        for k in range(5):
            shell = [z for z in product((0,1), repeat=4) if sum(z)==k]
            slots = min(len(shell), comb(4,k-1) if k else 0)
            for likelihood in sorted({probability(z,0)+probability(z,1) for z in shell}, reverse=True):
                group = [z for z in shell if probability(z,0)+probability(z,1)==likelihood]
                take = min(slots,len(group))
                total += F(take,len(group))*sum(probability(z,hot) for z in group)
                slots -= take
            assert slots == 0
        assert total == F(31,64)
    print("Both hot locations give 31/64")


if __name__ == "__main__":
    main()

import sys

def maximize_it(lists, M):

    mods = {0}
    for lst in lists:

        sqmods = [ (x * x) % M for x in lst ]

        new_mods = set()
        for prev in mods:
            for s in sqmods:
                new_mods.add((prev + s) % M)
        mods = new_mods
    return max(mods)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    K = int(next(it))
    M = int(next(it))
    lists = []
    for _ in range(K):
        Ni = int(next(it))
        lst = []
        for _ in range(Ni):
            lst.append(int(next(it)))
        lists.append(lst)
    print(maximize_it(lists, M))

if __name__ == "__main__":
    main()

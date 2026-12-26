"""Smith invariants on the first segment in LINEAR.md.

No numerical input other than the ranges at the bottom.
"""
from witt_indices import invariants


def prediction(p,d,s):
    assert 3 <= p and 3 <= s
    answer = [0,0]
    prev = 0
    for t in range(1, min(s-2,p*d+1)+1):
        r = (t+d-1)//d
        cost = sum(j*((t+1-j)//d) for j in range(2,t+2))
        cost -= max(0,2*(r-1)-(p-1))
        answer.append(cost-prev)
        prev = cost
    return tuple(answer)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    n = 0
    for p in (3,5,7,11):
        for d in range(1,5):
            for s in range(3,min(p*d+5,22)+1):
                predicted = prediction(p,d,s)
                got = invariants(p,d,s)
                assert got[:len(predicted)] == predicted,(p,d,s,got,predicted)
                n += 1
    print(n, "odd prime unramified cases passed")
    print("p=3 d=2 length 10",invariants(3,2,10))
    print("p=5 d=2 length 14",invariants(5,2,14))

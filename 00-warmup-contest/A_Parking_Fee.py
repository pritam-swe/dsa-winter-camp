# ================================
# Author: Pritam
# ================================

from math import ceil
import sys
input = sys.stdin.readline
INT_MAX = float('inf')
INT_MIN = float('-inf')
MOD = 10**9 + 7
# ---------- Helpers ----------
def ceil_floor(a, b):    ##relation b/w floor division and ceil division
    return (a+b-1)//b
def inp():
    return int(input())
def inlt():
    return list(map(int, input().split()))
def ins():
    return input().strip()
def inmap():
    return map(int, input().split())
def print_fast(*args):
    sys.stdout.write(" ".join(map(str, args)) + '\n')
# ---------- Solve Function ----------




def main():
    h1, m1 = inmap()
    h2, m2 = inmap()
    time = ((h2*60)+m2)-((h1*60)+m1)-120
    extra = max(0, time)
    fee = min(100, ((extra+59)//60)*20)
    print(fee)


# ---------- Main ----------
if __name__ == "__main__":
    t = 1
    # t = inp()
    for _ in range(t):
        main() 
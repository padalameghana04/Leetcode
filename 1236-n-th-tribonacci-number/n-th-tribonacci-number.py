class Solution:
    def tribonacci(self, n: int) -> int:
        a = 0
        b = 1
        c = 1
        while(n!=0):
            d = a+b+c
            a = b
            b = c
            c = d
            n-=1
        return a 
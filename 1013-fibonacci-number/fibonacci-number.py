class Solution:
    def fib(self, n: int) -> int:
        a = 0
        b = 1
        while(n!=0):
            c = a+b
            a = b
            b = c
            n-=1
        return a
        
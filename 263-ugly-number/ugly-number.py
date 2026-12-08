class Solution:
    def isUgly(self, n: int) -> bool:
        if n==0:
            return n!=0
        if n==1:
            return n==1
        factors=[2,3,5]
        for i in range(3):
            while(n%factors[i]==0):
                n/=factors[i]
        return n==1
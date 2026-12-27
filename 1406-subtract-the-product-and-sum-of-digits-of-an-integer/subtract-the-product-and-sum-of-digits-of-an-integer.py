class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        temp=n
        summ=0
        prodd=1
        while temp>0:
            r=temp%10
            temp//=10
            summ=summ+r
            prodd=prodd*r
        return prodd-summ
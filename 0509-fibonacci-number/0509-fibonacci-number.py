class Solution:
    def fib(self, n: int) -> int:
        memo ={}
        def f(num):
            if num < 2:
                return num
            if num in memo:
                return memo[num]
            res = f(num-1) +f(num-2)
            memo[num] = res
            return res
        return f(n)
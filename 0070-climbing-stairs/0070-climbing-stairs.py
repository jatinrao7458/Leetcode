class Solution:
    def climbStairs(self, n: int) -> int:
        store = {}
        def solve(step):
            if step ==1:
                return 1
            if step == 2:
                return 2
            if step in store:
                return store[step]
            store[step]= solve(step-1)+solve(step-2)
            return store[step]
        return solve(n)
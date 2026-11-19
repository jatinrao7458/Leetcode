class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        m = len(accounts)
        n = len(accounts[0])
        count = 0 
        for i in range (m):
            total = 0 
            for j in range (n):
                total +=accounts[i][j]
                count = max(count,total)
        return count
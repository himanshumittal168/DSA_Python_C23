def fib(n):
    print("Cal fib of ",n)
    if n==0 or n==1:
        return n
    ra1 = fib(n-1)
    ra2 = fib(n-2)
    ma = ra1+ra2
    return ma

def fib_memo(n,arr):
    if n==0 or n==1:
        return n
    if arr[n]!=-1:
        return arr[n]
    print("Cal fib of ",n)
    ra1 = fib_memo(n-1,arr)
    ra2 = fib_memo(n-2,arr)
    ma = ra1+ra2
    arr[n]=ma
    return ma

ans = [-1]*10
fib_ans_memo = fib_memo(9,ans)
# fib_ans_rec = fib(9)
# print(fib_ans_rec)
print(fib_ans_memo)



class Solution:
    # Memorization
    def fib_tab(self,n):
        dp = [0]*(n+1)

        dp[0]=0
        if n>=1:
            dp[1]=1
        for i in range(2,n+1):
            dp[i]=dp[i-1]+dp[i-2]
        return dp[n]
    def fib_memo(self,n,arr):
        if n==0 or n==1:
            return n
        if arr[n]!=-1:
            return arr[n]
        ra1 = self.fib_memo(n-1,arr)
        ra2 = self.fib_memo(n-2,arr)
        ma = ra1+ra2
        arr[n]=ma
        return ma
    def fib(self, n: int) -> int:
        # arr = [-1]*(n+1)
        # return self.fib_memo(n,arr)
        return self.fib_tab(n)


class Solution:
    def cm_memo(self,n,arr):
        if n==0 or n==1:
            return 1
        if arr[n]!=-1:
            return arr[n]
        ra1 = self.cm_memo(n-1,arr)
        ra2 = self.cm_memo(n-2,arr)
        ma = ra1+ra2
        arr[n]=ma
        return ma
    def cm_tab(self,n):
        dp = [-1]*(n+1)
        dp[0]=1
        if n>=1:
            dp[1]=1
        for i in range(2,n+1):
            dp[i]=dp[i-1]+dp[i-2]
        return dp[n]
    def climbStairs_rec(self, n: int) -> int:
        if n==0 or n==1:
            return 1
        ra1 = self.climbStairs_rec(n-1)
        ra2 = self.climbStairs_rec(n-2)
        ma = ra1+ra2
        return ma
    def climbStairs(self, n: int) -> int:
        # ans = [-1]*(n+1)
        # return self.cm_memo(n,ans)
        return self.cm_tab(n)
    
class Solution:

    def up_tab(self,m,n):
        dp = [[0]*n for _ in range(m)]

        # for j in range(n):
        #     dp[m-1][j]=1
        # for i in range(m):
        #     dp[i][n-1]=1
        

        for i in range(m-2,-1,-1):
            for j in range(n-1,-1,-1):

                if i==m-1 and j==n-2:
                    dp[i][j]=1
                
                else:
                    ra1 = dp[i+1][j] if i+1<m else 0
                    ra2 = dp[i][j+1] if j+1<n else 0
                    dp[i][j]=ra1+ra2

        return dp[0][0]
    def up_memo(self,sr,sc,dr,dc,arr):
        if sr>dr or sc>dc:
            return 0
        if sr==dr and sc==dc:
            return 1
        if arr[sr][sc]!=-1:
            return arr[sr][sc]
        ra1 = self.up_memo(sr+1,sc,dr,dc,arr)
        ra2 = self.up_memo(sr,sc+1,dr,dc,arr)
        ma = ra1+ra2
        arr[sr][sc]=ma
        return ma
    def up_rec(self,sr,sc,dr,dc):
        if sr>dr or sc>dc:
            return 0
        if sr==dr and sc==dc:
            return 1
        ra1 = self.up_rec(sr+1,sc,dr,dc)
        ra2 = self.up_rec(sr,sc+1,dr,dc)
        ma = ra1+ra2
        return ma
    def uniquePaths(self, m: int, n: int) -> int:
        # return self.up_rec(0,0,m-1,n-1)
        # arr = [[-1]*n for _ in range(m)]
        # return self.up_memo(0,0,m-1,n-1,arr)
        return self.up_tab(m,n)

class Solution:
    def mps_memo(self,sr,sc,dr,dc,grid,dp):
        if sr>dr or sc>dc:
            return float('inf')
        if sr==dr and sc==dc:
            return grid[sr][sc]
        if dp[sr][sc]!=-1:
            return dp[sr][sc]
        ra1 = self.mps_memo(sr+1,sc,dr,dc,grid,dp)
        ra2 = self.mps_memo(sr,sc+1,dr,dc,grid,dp)
        ma = min(ra1,ra2)+grid[sr][sc]
        dp[sr][sc]=ma
        return ma
    def mps_tab(self,m,n,arr):
        dp = [[0]*n for _ in range(m)]
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):

                if i==m-1 and j==n-1:
                    dp[i][j]=arr[i][j]
                
                else:
                    ra1 = dp[i+1][j] if i+1<m else float('inf')
                    ra2 = dp[i][j+1] if j+1<n else float('inf')
                    dp[i][j]=min(ra1,ra2)+arr[i][j]

        return dp[0][0]
    def mps_rec(self,sr,sc,dr,dc,grid):
        if sr>dr or sc>dc:
            return float('inf')
        if sr==dr and sc==dc:
            return grid[sr][sc]
        ra1 = self.mps_rec(sr+1,sc,dr,dc,grid)
        ra2 = self.mps_rec(sr,sc+1,dr,dc,grid)
        ma = min(ra1,ra2)+grid[sr][sc]
        return ma
    def minPathSum(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        dp = [[-1]*m for _ in range(n)]
        # return self.mps_memo(0,0,n-1,m-1,grid,dp)
        return self.mps_tab(n,m,grid)
        
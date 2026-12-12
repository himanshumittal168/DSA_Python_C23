import heapq
class Solution:
    
    def find(self,x):
        if self.par[x]==x:
            return x
        current_par = self.par[x]
        recans = self.find(current_par)
        self.par[x]=recans
        return recans
        
        
    def union(self,parx,pary):
        
        
        
        rankx = self.rank[parx]
        ranky = self.rank[pary]
        
        if rankx == ranky:
            self.par[parx]=pary
            self.rank[pary]+=1
        elif rankx>ranky:
            self.par[pary]=parx
        else:
            self.par[parx]=pary
        
            
        
        
        
        
    def primMST(self, adj: list[list[list[int]]]) -> int:
        # code here
        V  = len(adj)
        self.rank = [1]*V
        self.par = [i for i in range(V)]


        pq = []
        
        for u in range(V):
            for v,w in adj[u]:
                heapq.heappush(pq,(w,u,v))
                
        
        
        totalCost = 0
        
        while pq:
            w,u,v = heapq.heappop(pq)
            
            parx = self.find(u)
            pary = self.find(v)
            
            if parx == pary:
                continue
            self.union(parx,pary)
            totalCost+=w
        return totalCost
            


# Leetcode 1168



import heapq
class Solution:
    def find(self,x):
        if self.par[x]==x:
            return x
        curr_par = self.par[x]
        recans = self.find(curr_par)
        self.par[x]=recans
        return recans

    def union(self,x,y):
        rankx = self.rank[x]
        ranky = self.rank[y]

        if rankx == ranky:
            self.par[x]=y
            self.rank[y]+=1
        elif rankx>ranky:
            self.par[y]=x
        else:
            self.par[x]=y
    def minCostToSupplyWater(self, n: int, wells: list[int], pipes: list[list[int]]) -> int:
        wellNode = n+1
        pq=[]
        self.rank=[1]*(n+1)
        self.par = [i for i in range(n+1)] 
        for pipe in pipes:
            u = pipe[0]
            v = pipe[1]
            cost = pipe[2]
            heapq.heappush(pq,(cost,u,v))

        for i in range(n):
            heapq.heappush(pq,(wells[i],0,i+1))

        totalCost = 0
        while pq:

            cost,u,v = heapq.heappop(pq)

            parU = self.find(u)
            parV = self.find(v)

            if parU == parV:
                continue
            totalCost+=cost
            self.union(parU,parV)
        
        return totalCost


        

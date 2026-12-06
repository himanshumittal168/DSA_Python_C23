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
            
            
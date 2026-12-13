class Solution:
    class Edge:
        def __init__(self,v,w):
            self.v = v
            self.w = w
    def dijiaktra(self, edges: list[list[int]], V: int, k: int):
        graph = [[] for _ in range(V)]
        for e in edges:
            u = e[0]
            v = e[1]
            w = e[2]


            graph[u].append(self.Edge(v,w))
            # graph[v].append(self.edge(u,w))

        dist = [float('inf')]*(V)
        pq = []
        dist[k]=0
        heapq.heappush(pq,(0,k))

        while pq:
            cost,node = heapq.heappop(pq)

            if dist[node]<cost:
                continue
            
            for edge in graph[node]:
                nbrVtx = edge.v
                travelCost = edge.w
                totalCost = travelCost+cost

                if dist[node]+travelCost<dist[nbrVtx]:
                    dist[nbrVtx] = dist[node]+travelCost
                    heapq.heappush(pq,(totalCost,nbrVtx))
        
        return dist

    def networkDelayTime(self, edges: list[list[int]], V: int, k: int) -> int:
        dist = self.dijiaktra(edges,V+1,k)

        ans = 0
        for i in range (1,V+1):
            if dist[i]==float('inf'):
                return -1
            ans = max(ans,dist[i])
        return ans



class Solution:
    def dijkstra(self, adj: list[list[list[int]]], src: int) -> list[int]:
        # code here
        V = len(adj)
        dist = [float('inf')]*V
        dist[src]=0
        pq = []
        heapq.heappush(pq,(0,src))
        # (Cost,SRC)
        
        while pq:
            cost,src = heapq.heappop(pq)
            
            if dist[src]<cost:
                continue
            
            for edge in adj[src]:
                
                nbrVtx = edge[0]
                travelCost = edge[1]
                newCost = cost+travelCost
                
                if newCost<dist[nbrVtx]:
                    dist[nbrVtx]=newCost
                    heapq.heappush(pq,(newCost,nbrVtx))
                    
        return dist
                
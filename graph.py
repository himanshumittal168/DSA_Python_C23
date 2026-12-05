from collections import deque
class Solution:
    def topoSort(self, V: int, edges: list[list[int]]) -> list[int]:
        # Code here
        graph = [[] for _ in range(V)]
        
        indegree = [0]*V
        
        for u,v in edges:
            graph[u].append(v)
            indegree[v]+=1
            
        q = deque()
        
        # Add all Element having Indegree = 0
        
        for i in range(V):
            if indegree[i]==0:
                q.append(i)
                
        ans = []
        while q:
            node = q.popleft()
            ans.append(node)
            
            for nbr in graph[node]:
                indegree[nbr]-=1
                if indegree[nbr]==0:
                    q.append(nbr)
        return ans
        

class Solution:
    def canFinish(self, noc: int, pre: list[list[int]]) -> bool:

        graph = [[] for i in range(noc)]
        indegree= [0]*noc
        topologicalOrder = []
        q = deque()

        # u-->v
        for e in pre:
            u = e[0]
            v = e[1]

            graph[u].append(v)
            indegree[v]+=1

        for i in range(noc):
            if indegree[i]==0:
                q.append(i)

        while q:
            fnt = q.popleft()
            topologicalOrder.append(fnt)

            for nbr in graph[fnt]:
                indegree[nbr]-=1
                if indegree[nbr]==0:
                    q.append(nbr)

        
        if len(topologicalOrder)== noc:
            return True
        return False




class Solution:
    def findOrder(self, noc: int, pre: list[list[int]]) -> list[int]:
        graph = [[] for i in range(noc)]
        indegree= [0]*noc
        topologicalOrder = []
        q = deque()

        # u-->v
        for e in pre:
            v = e[0]
            u = e[1]

            graph[u].append(v)
            indegree[v]+=1

        for i in range(noc):
            if indegree[i]==0:
                q.append(i)

        while q:
            fnt = q.popleft()
            topologicalOrder.append(fnt)

            for nbr in graph[fnt]:
                indegree[nbr]-=1
                if indegree[nbr]==0:
                    q.append(nbr)

        if len(topologicalOrder)!=noc:
            return []
        # topologicalOrder.reverse()
        return topologicalOrder



class Solution:
    def findOrder(self, words: list[str]) -> str:
        # code here
        
        graph = [[] for i in range(26)]
        indegree = [0]*26
        isPresent = [False]*26
        q  = deque()
        ans = []
        
        
        for word in words:
            for ch in word:
                isPresent[ord(ch)-ord('a')]=True
                
                
        
        for i in range(len(words)-1):
            s1 = words[i]
            s2 = words[i+1]
            if len(s1)>len(s2) and s1.startswith(s2):
                return ""
            lmin = min(len(s1),len(s2))
            
            for j in range(lmin):
                if s1[j]==s2[j]:
                    continue
                
                u = ord(s1[j])-ord('a')
                v = ord(s2[j])-ord('a')
                
                graph[u].append(v)
                indegree[v]+=1
                break
            
        
        for i in range(26):
            if indegree[i]==0 and isPresent[i]==True:
                q.append(i)
            
        count = 0
        while q:
            fnt = q.popleft()
            count+=1
            ans.append(chr(fnt+ord('a')))
            
            for nbr in graph[fnt]:
                indegree[nbr]-=1
                if indegree[nbr]==0:
                    q.append(nbr)
                    
            
        total = sum(isPresent)
        
        if count!=total:
            return ""
        return "".join(ans)
            
        
        
        
        


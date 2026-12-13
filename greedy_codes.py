# Jump Game 2
class Solution:
    def jump(self, nums: list[int]) -> int:

        curr_reach = 0
        max_reach = 0
        no_of_jumps = 0

        for i in range(len(nums)-1):
            max_reach = max(max_reach,nums[i]+i)

            if curr_reach == i:
                no_of_jumps+=1
                curr_reach = max_reach
        return no_of_jumps

# Jump Game1
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        tarIdx = len(nums)-1
        max_reach = 0

        for i in range(len(nums)):
            if max_reach<i:
                return False
            max_reach = max(max_reach,nums[i]+i)
            if max_reach == tarIdx:
                return True
        

        return True

class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        tgas = 0
        tcost = 0

        for g in gas:
            tgas+=g

        for c in cost:
            tcost+=c

        if tcost>tgas:
            return -1
        
        fuel_tank = 0
        startIdx = 0

        for i in range(len(gas)):
            delta = gas[i]-cost[i]
            fuel_tank+=delta

            if fuel_tank<0:
                fuel_tank = 0
                startIdx = i+1

        
        return startIdx
        
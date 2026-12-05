class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted([(p, s) for p, s in zip(position, speed)])
        fleets = len(cars)
        nextFinishTime = (target - cars[-1][0]) / cars[-1][1] 
        
        for p, s in cars[-2::-1]:
            currFinishTime = (target - p) / s
            if currFinishTime <= nextFinishTime:
                fleets -= 1
            else:
                nextFinishTime = currFinishTime
        
        return fleets

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # N cars moving one higway
        # Per car we have postion and speed bounded by n

        # Idea have a stack of cars
        # Calcualte time arives at end
        # Comapre time to next car if next car is same time 
        # or before then that is part of a fleet
        # If a car is slower we change the value we compare with to that value
        # Every cahnge in value is another fleet

        # time = ( target - postion[i] )/ speed[i]

        
        cars = [tuple([position[i], speed[i]]) for i in range(len(position))]

        cars.sort(key = lambda x: x[0])

        # print(cars)

        fleets = 0
        time= float("-inf")
        for x in range(len(cars)):
            currentCar = cars.pop()
            newTime = ( target - currentCar[0] )/ currentCar[1]
            if(time < newTime):
                print(currentCar, "current time", newTime, "lastTime: ", time)
                time = newTime
                fleets += 1
        return fleets


            

        
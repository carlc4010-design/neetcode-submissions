class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
       #sort position first:
       # time1 = (target - position1)/speed1
       # time2 = (target - position2)/speed2
       # if time2 <= time1----> in fleet
       # time 2 == time1
        car = zip(position,speed)
        car = sorted(car,reverse = True)
        n = len(position)
        if n == 1:
            return 1
        if n < 1:
            return 0 
        count = 1
        # tf = (target-car[0][0])/car[0][1]
        # for i in range(1,n):
        #     tc = (target-car[i][0])/car[i][1]
        #     if tc > tf:
        #         count += 1
        #         tf = tc
        # return count 
        mystack = []
        f = (target-car[0][0])/car[0][1]
        mystack.append(f)
        for i in range(1,n):
            c =  (target-car[i][0])/car[i][1]
            if c > mystack[-1]:
                mystack.pop()
                mystack.append(c)
                count +=1
        return count


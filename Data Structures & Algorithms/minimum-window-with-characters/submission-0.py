from math import inf
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        m = len(s)
        n = len(t)
        if m < n:
            return ""
        al1  = {}
        al2  = {}
        #save al2
        for c in t:
            if c not in al2:
                al2[c] = 0
            al2[c] += 1
        #------> how many items we wanna get from al1:
        count = 0
        for c in al2:
            count += 1
        #start to save letters in s which occurs in t.
        l = 0
        bestleft = 0
        bestlen  = inf
        for i in range(m):
            if s[i] in al2:
                # if its in al2, then al1 + 1 
                if s[i] not in al1:al1[s[i]] = 0
                al1[s[i]]+=1
                # if nums of one item in al1 = to it in al2 --->mean count-1
                if al1[s[i]] == al2[s[i]]:
                    count -=1
            while count == 0:
                #len now from i to l = i-l+1 when count = 0  
                # check if this is the best len
                if i-l+1 < bestlen:
                    bestlen = i -l+ 1 
                    bestleft = l
                # try remove 1 left    
                if s[l] in al1:
                    al1[s[l]] -= 1
                #check if make this smaller then it in al2, if yes count+1 
                    if  al1[s[l]] < al2[s[l]]:
                        count +=1
                #move l to next
                l += 1
        if bestlen == inf:
            return ""
        return s[bestleft:bestleft+bestlen]


                

             
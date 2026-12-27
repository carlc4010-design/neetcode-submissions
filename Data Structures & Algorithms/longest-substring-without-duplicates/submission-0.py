class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mymap = {}
        i = 0
        j = 0
        mymax = 0
        while i < len(s):
            if s[i] not in mymap:
                mymap[s[i]] = i
               
            else: 
                if mymap[s[i]] >= j:
                    j = mymap[s[i]] + 1
                mymap[s[i]] = i
            mymax = max(mymax,i-j+1)
            i += 1  
        return mymax
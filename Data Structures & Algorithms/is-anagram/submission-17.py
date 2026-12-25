class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMapS = {}
        hashMapT = {}

        for a in s:
            hashMapS[a] = hashMapS.get(a, 0)+1
            
        for b in t:
           
            hashMapT[b] = hashMapT.get(b,0)+1
            
        if hashMapS == hashMapT:
            return True
        else:
            return False
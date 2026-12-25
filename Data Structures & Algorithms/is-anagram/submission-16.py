class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMapS = {}
        hashMapT = {}

        for a in s:
            if a in hashMapS:
                hashMapS[a] = hashMapS.get(a)+1
            else:
                hashMapS[a] = 0
        for b in t:
            if b in hashMapT:
                hashMapT[b] = hashMapT.get(b)+1
            else:
                hashMapT[b] = 0

        if hashMapS == hashMapT:
            return True
        else:
            return False
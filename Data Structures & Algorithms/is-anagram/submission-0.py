class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        match=0
        hashMap1 = Counter(s)
        hashMap2 = Counter(t)
        for string in hashMap1:
            if hashMap1[string]== hashMap2[string] :
                print("1 " ,string , "hashMap1: ", hashMap1[string] , "hashMap2 :" ,hashMap2[string])
                match+=1
            print(match)
        if match == len(hashMap1):
            return True
        return False
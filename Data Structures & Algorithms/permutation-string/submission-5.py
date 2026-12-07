class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        for i in range(len(s2)):
            j =0
            count = Counter(s1)
            while (i+j) < len(s2) and count[s2[i+j]] > 0  :
                count[s2[i+j]] -=1
                j+=1

            if max(count.values()) == 0:
                return True
        return False
        
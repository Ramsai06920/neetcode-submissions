class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 , n2 = len(s1) , len(s2)

        count1 = Counter(s1)
        wins = Counter(s2[:n1])

        if count1 == wins :
            return True 

        for i in range(n1,n2):
            wins[s2[i]] +=1

            wins[s2[i-n1]] -=1
            if wins[s2[i-n1]] == 0:
                del wins[s2[i-n1]]
            if count1 == wins:
                return True

        return False


            

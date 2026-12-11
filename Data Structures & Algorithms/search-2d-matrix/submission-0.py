class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        re = len(matrix) -1
        rs = 0
        if matrix[0][0] > target or matrix[-1][-1] < target:
            return False

        while rs <= re :
            midr = rs + ((re -rs)//2)
            if matrix[midr][0] == target:
                return True
            elif matrix[midr][0] < target:
                if matrix[midr][-1] == target:
                    return True
                elif matrix[midr][-1] < target:
                    rs = midr + 1
                elif matrix[midr][-1] > target:
                    rs = midr
                    break
            elif matrix[midr][0] > target:
                re = midr -1
        if rs > re :
            return False
        ce = len(matrix[0]) -1
        cs = 0
        while cs <= ce:
            midc = cs + ((ce - cs)//2)
            if matrix[rs][midc] == target:
                return True
            elif matrix[rs][midc] < target:
                cs = midc + 1
            elif matrix[rs][midc] > target:
                ce = midc -1
        return False


        

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #rows
        for i in board:
            h=set()
            for j in i:
                if j in h and j!=".":
                    return False
                h.add(j)

        #columns
        for i in range(len(board[0])):
            h=set()
            for j in board:
                if j[i] in h and j[i]!='.':
                    return False
                h.add(j[i])

        #3x3

        for i in range(0,9,3):
            for j in range(0,9,3):
                h=set()
                for n in range(3):
                    z=board[i:i+3][n][j:j+3]
                    for q in z:
                        if q in h and q!='.':
                            return False
                        h.add(q)
                

        return True
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            row_list = []
            for j in range(9):
                if board[i][j] != ".":
                    row_list.append(board[i][j])
            if len(row_list) != len(set(row_list)):
                return False
        for i in range(9):
            col_list = []
            for j in range(9):
                if board[j][i] != ".":
                    col_list.append(board[j][i])
            if len(col_list) != len(set(col_list)):
                return False
            for box_r in (0,3,6):
                for box_c in (0,3,6):
                    box_list = []
                    for i in range(box_r, box_r + 3):
                        for j in range(box_c, box_c + 3): 
                            #print(box_r, box_c, i, j)
                            if board[i][j] != ".":
                                        box_list.append(board[i][j])
                        if len(box_list) != len(set(box_list)):
                            return False
        return True

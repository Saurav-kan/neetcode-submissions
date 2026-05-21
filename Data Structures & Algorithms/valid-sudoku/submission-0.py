class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # sodokuList = set()

        for elem in board:
            sodokuList=set()
            for num in elem:
                if(num != "."):
                    if(num not in sodokuList):
                        sodokuList.add(num)
                    else:
                        return False;
        
        for i in range(len(board)):
            sodokuList=set()
            for j in range (len(board[0])):
                num = board[j][i]
                if(num != "."):
                    if(num not in sodokuList):
                        sodokuList.add(num)
                    else:
                        return False;

        for i in range(0, len(board), 3):
            for j in range (0, len(board[0]), 3):
                sodokuList=set()
                for sql in range(i-3,i):
                    for sqw in range (j-3,j):        
                        num = board[sql][sqw]
                        if(num != "."):
                            if(num not in sodokuList):
                                sodokuList.add(num)
                            else:
                                return False;
        return True

        


        


# store values in a dictionary/ hashmap
# check if any value repeats, do this for row collom and each 3x3 space
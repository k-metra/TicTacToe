class board:
    def __init__(self):
        self.board = [
        [None, None, None],
        [None, None, None],
        [None, None, None]
        ]

        self.full = False
    
    def get(self, x, y):
        return self.board[x][y]

    def make_move(self, x, y, letter):

        if self.is_board_full():
            self.full = True
            return True

        if self.get(y, x) is not None:
            return False
        
        self.board[y][x] = letter
        return True
    
    def get_board_column(self):
        board_column = [
            [self.get(0, 0), self.get(1, 0), self.get(2, 0)],
            [self.get(0, 1), self.get(1, 1), self.get(2, 1)],
            [self.get(0, 2), self.get(1, 2), self.get(2, 2)]
        ]

        return board_column
    
    def get_board_rows(self):
        board_rows = [
            [self.get(0, 0), self.get(0, 1), self.get(0, 2)],
            [self.get(1, 0), self.get(1, 1), self.get(1, 2)],
            [self.get(2, 0), self.get(2, 1), self.get(2, 2)]
        ]

        return board_rows
    
    def get_board_diagonals(self):
        board_diagonals = [
            [self.get(0, 0), self.get(1, 1), self.get(2, 2)],
            [self.get(2, 0), self.get(1,1), self.get(0,2)]
        ]

        return board_diagonals
    
    def is_board_full(self):
        filled_rows = 0
        for row in self.board:
            item = 0
            for column in row:
                if column is not None:
                    item += 1
            
            if item == 3:
                filled_rows += 1

        
        return (filled_rows == 3)
    

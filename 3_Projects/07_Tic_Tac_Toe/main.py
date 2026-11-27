board = [str(i) for i in range(1, 10)]
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def show():
    print()
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---|---|---")

player = "X"
for _ in range(9):
    show()
    pos = int(input(f"Player {player}, choose (1-9): ")) - 1
    if pos < 0 or pos > 8 or board[pos] in ("X", "O"):
        print("Invalid move!")
        continue
    board[pos] = player
    if any(board[a] == board[b] == board[c] == player for a, b, c in wins):
        show()
        print(f"Player {player} wins!")
        break
    player = "O" if player == "X" else "X"
else:
    show()
    print("It's a Draw!")

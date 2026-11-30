def print_grid(cells):
    print("---------")
    for i in range(3):
        row = " | ".join(cells[i*3:(i+1)*3])
        print(f"| {row} |")
    print("---------")

def check_win(cells, player):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8), # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8), # cols
        (0, 4, 8), (2, 4, 6)             # diagonals
    ]
    return any(cells[a] == player and cells[b] == player and cells[c] == player for a, b, c in wins)

def analyze_state(cells):
    x_count = cells.count('X')
    o_count = cells.count('O')
    x_wins = check_win(cells, 'X')
    o_wins = check_win(cells, 'O')
    
    if abs(x_count - o_count) >= 2 or (x_wins and o_wins):
        return "Impossible"
    if x_wins:
        return "X wins"
    if o_wins:
        return "0 wins"
    if '_' not in cells and ' ' not in cells:
        return "Draw"
    return "Game not finished"

def main():
    cells = list("_________")
    print_grid(cells)
    current_player = 'X'
    
    while True:
        coord_input = input("Enter the coordinates: ").split()
        if len(coord_input) != 2:
            print("You should enter numbers!")
            continue
        if not (coord_input[0].isdigit() and coord_input[1].isdigit()):
            print("You should enter numbers!")
            continue
        
        row, col = int(coord_input[0]), int(coord_input[1])
        if not (1 <= row <= 3 and 1 <= col <= 3):
            print("Coordinates should be from 1 to 3!")
            continue
            
        index = (row - 1) * 3 + (col - 1)
        if cells[index] != '_' and cells[index] != ' ':
            print("This cell is occupied! Choose another one!")
            continue
            
        cells[index] = current_player
        print_grid(cells)
        
        state = analyze_state(cells)
        if state in ["X wins", "0 wins", "Draw"]:
            print(state)
            break
            
        current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    main()

import random

def get_pencils():
    print("How many pencils would you like to use:")
    while True:
        pencils_str = input()
        if not pencils_str.lstrip('-').isdigit():
            print("The number of pencils should be numeric")
            continue
        pencils = int(pencils_str)
        if pencils <= 0:
            print("The number of pencils should be positive")
            continue
        return pencils

def get_first_player(p1, p2):
    print(f"Who will be the first ({p1}, {p2}):")
    while True:
        first = input().strip()
        if first not in (p1, p2):
            print(f"Choose between {p1} and {p2}")
            continue
        return first

def get_bot_move(pencils):
    if pencils == 1:
        return 1
    rem = pencils % 4
    if rem == 0:
        return 3
    elif rem == 3:
        return 2
    elif rem == 2:
        return 1
    else:
        return random.randint(1, min(3, pencils))

def main():
    p1, p2 = "John", "Jack"
    pencils = get_pencils()
    current_player = get_first_player(p1, p2)
    
    while pencils > 0:
        print("|" * pencils)
        if current_player == p1:
            print(f"{p1}'s turn!")
            while True:
                take_str = input()
                if take_str not in ('1', '2', '3'):
                    print("Possible values: '1', '2' or '3'")
                    continue
                take = int(take_str)
                if take > pencils:
                    print("Too many pencils were taken")
                    continue
                break
        else:
            print(f"{p2}'s turn:")
            take = get_bot_move(pencils)
            print(take)
            
        pencils -= take
        if pencils == 0:
            winner = p2 if current_player == p1 else p1
            print(f"{winner} won!")
            break
            
        current_player = p2 if current_player == p1 else p1

if __name__ == "__main__":
    main()

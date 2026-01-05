import random
import time

GRID_SIZE = 12

def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def random_position():
    return (random.randint(0, GRID_SIZE - 1),
            random.randint(0, GRID_SIZE - 1))

def get_valid_position(occupied):
    while True:
        pos = random_position()
        if pos not in occupied:
            return pos

def move_entity(position):
    x, y = position
    direction = random.choice(["N", "S", "E", "W"])

    if direction == "N" and y > 0:
        y -= 1
    elif direction == "S" and y < GRID_SIZE - 1:
        y += 1
    elif direction == "E" and x < GRID_SIZE - 1:
        x += 1
    elif direction == "W" and x > 0:
        x -= 1

    return (x, y)

def main():
    print("Welcome to the Dungeon!")
    print("Find the key and the exit to escape.\n")

    start_time = time.time()
    moves = 0

    player = random_position()

    # Place monster far enough away
    while True:
        monster = random_position()
        if manhattan_distance(player, monster) >= 5:
            break

    exit_pos = get_valid_position({player, monster})
    key_pos = get_valid_position({player, monster, exit_pos})
    weapon_pos = get_valid_position({player, monster, exit_pos, key_pos})
    map_pos = get_valid_position({player, monster, exit_pos, key_pos, weapon_pos})

    has_key = False
    has_weapon = False
    has_map = False
    monster_alive = True

    while True:
        elapsed_time = int(time.time() - start_time)

        print(f"\nMoves: {moves} | Time in dungeon: {elapsed_time} seconds")

        if monster_alive:
            monster_dist = manhattan_distance(player, monster)
            print(f"Monster is {monster_dist} moves away.")

        if has_map:
            exit_dist = manhattan_distance(player, exit_pos)
            print(f"Exit is {exit_dist} moves away.")

        command = input("Move (N/S/E/W): ").strip().upper()

        if command not in ["N", "S", "E", "W"]:
            print("Invalid move.")
            continue

        x, y = player

        if command == "N" and y > 0:
            y -= 1
        elif command == "S" and y < GRID_SIZE - 1:
            y += 1
        elif command == "E" and x < GRID_SIZE - 1:
            x += 1
        elif command == "W" and x > 0:
            x -= 1
        else:
            print("You can't move that way.")
            continue

        player = (x, y)
        moves += 1

        # Monster moves
        if monster_alive:
            monster = move_entity(monster)

        # Item checks
        if player == key_pos and not has_key:
            has_key = True
            print("You found the KEY!")

        if player == weapon_pos and not has_weapon:
            has_weapon = True
            print("You found a WEAPON!")

        if player == map_pos and not has_map:
            has_map = True
            print("You found a MAP!")

        # Monster encounter
        if monster_alive and player == monster:
            if has_weapon:
                monster_alive = False
                print("You killed the monster!")
            else:
                print("The monster kills you. Game Over.")
                break

        # Exit encounter
        if player == exit_pos:
            if has_key:
                elapsed_time = int(time.time() - start_time)
                print("\nYou unlock the exit and escape!")
                print(f"Final moves: {moves}")
                print(f"Total time in dungeon: {elapsed_time} seconds")
                break
            else:
                print("The exit is locked. You need the key.")

if __name__ == "__main__":
    main()

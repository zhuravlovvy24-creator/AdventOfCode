from pathlib import Path

left = "L"
right = "R"
file_path = Path(__file__).parent/"Input"/"Puzzle_input_day1.csv"

def process_input(file_path,start_position):
    start = start_position
    password = 0
    instructions = []

    #read the Puzzle_input_day1.csv
    try :
        with open(file_path, mode='r') as file:
            content = file.read()
            raw_list = content.replace('\n',',').split(',')
            instructions = [move.strip() for move in raw_list if move.strip()]

        for move in instructions:
            direction = move[0].upper()
            steps = int(move[1:])

            if direction == right:
                start += steps
            elif direction == left:
                start -= steps
            start = start % 100
            if start == 0:
                password += 1
            print(f"Moving: {move:4} | New position: {start} | Password: {password}")

        return start, password

    except FileNotFoundError:
        print("Puzzle_input_day1.csv not found")
        return None
#Part two
def part_two(moves: list[str]| str, start_pos: int = 50)-> int:
    if isinstance(moves, str):
        moves = moves.replace(",", " ").split()

    current_pos = start_pos
    total_zero_hits = 0

    for move in moves:
        move = move.strip()
        if not move:
            continue

        direction = move[0].upper()
        distance = int(move[1:])

        if distance == 0:
            continue

        # Determine step count to the very first '0'
        if direction == "R":
            first_hit = 100 if current_pos == 0 else 100 - current_pos
            current_pos = (current_pos + distance) % 100
        elif direction == "L":
            first_hit = 100 if current_pos == 0 else current_pos
            current_pos = (current_pos - distance) % 100
        else:
            continue

        # Count the first hit plus any full 100-step loops after it
        if distance >= first_hit:
            total_zero_hits += 1 + (distance - first_hit) // 100

    return total_zero_hits


def main():
    initial_start = 50
    moves_data = file_path.read_text(encoding="utf-8")
    password = part_two(moves_data)
    print(f"Total zero hits: {password}")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()


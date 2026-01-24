
left = "L"
right = "R"

def process_input(file_path,start_position):
    start = start_position
    password = 0
    instructions = []

    #read the Puzzle_input_day1.csv
    try :
        with open("Puzzle_input_day1.csv", mode='r') as file:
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

def main():
    csv_file = 'Puzzle_input_day1.csv'
    initial_start = 50
    process_input(csv_file,initial_start)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()


import math
import csv

def is_repeating(n):
    if n<10: return False

    num_digits = int(math.log10(n))+1
    half_len = num_digits//2
    divisors = 10**half_len

    first_half = n//divisors
    second_half = n%divisors

    return first_half == second_half

def process_csv_ranges(file_path):
    print(f"{'RANGE':<25} | {'FOUND Repeating numbers'}")
    print("-"*60)
    results = 0

    #read the Puzzle_input_day2.csv
    try :
        with open(file_path, mode='r') as file:
            content = csv.reader(file)

            for row in content:
                range_string = row[0]
                start_str, end_str = range_string.split("-")

                start = int(start_str)
                end = int(end_str)
                print(f"Iterating from {start} to {end}")

                current_range_sum = 0

                for i in range(start, end+1):
                    if is_repeating(i):
                        current_range_sum += i
                        print(f"Found match: {i}")
                results += current_range_sum
                print(F"Total range: {results}")
    except FileNotFoundError:
        print("Puzzle_input_day2.csv not found")


#part Two

def is_repeating_in_part_two(n: int) -> bool:
    s = str(n)
    return s in (s+s)[1:-1]

def process_csv_part_two(file_path: str) -> int:
    print(f"{'RANGE':<25} | {'FOUND Repeating numbers'}")
    print("-" * 60)
    results = 0

    with open(file_path, mode='r') as file:
        content = csv.reader(file)

        for row in content:
            if not row:
                continue

            range_string = row[0]
            start_str, end_str = range_string.split("-")

            start = int(start_str)
            end = int(end_str)
            print(f"Iterating from {start} to {end}")

            current_range_sum = 0

            for i in range(start, end + 1):
                if is_repeating_in_part_two(i):
                    current_range_sum += i
                    print(f"Found match: {i}")
            results += current_range_sum
            print(F"Total range: {results}")

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    process_csv_part_two('Puzzle_input_day2.csv')
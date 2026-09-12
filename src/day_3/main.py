from pathlib import Path

file_path = Path(__file__).parent / 'input.txt'
banks = file_path.read_text().splitlines()

#for i, bank in enumerate(banks,1):
    #print(f"Bank{i} has {len(bank)} digits")

def joltage_sum(file_path: Path) -> int:
    join_digits = 0
    for bank in banks:
        max_first_digit = max(bank[:-1])
        max_first_digit_idx = bank.index(max_first_digit)
        max_second_digit = max(bank[max_first_digit_idx+1:])
        join_digits += int(max_first_digit + max_second_digit)
    return join_digits

#part two
def joltage_max_digits_12(bank: str) -> int:
    k = 12
    result = []
    start_idx = 0

    for i in range(k):
        remaining_needed = k-1-i
        end_idx = len(bank) - remaining_needed

        search_window = bank[start_idx:end_idx]
        max_digit = max(search_window)

        start_idx += search_window.index(max_digit) + 1
        result.append(max_digit)
    return int("".join(result))

def sum_part2(file_path: Path) -> int:
    total_sum = 0

    for bank in Path(file_path).read_text().splitlines():
        bank_max=joltage_max_digits_12(bank)
        total_sum += bank_max
    return total_sum

if __name__ == "__main__":
    print(joltage_sum(file_path))
    print(sum_part2(file_path))

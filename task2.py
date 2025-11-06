import re

def generator_numbers(text):
    nums = re.findall(r"\d+.?\d*", text)
    for num in nums:
        yield num

def sum_profit(text, gen):
    total = 0
    for value in gen(text):
        try:
            sum = float(value)
        except ValueError:
            print(f"Unable to parse value: {value}")
        else:
            total += sum
    return total


def main():

    text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."

    total_income = sum_profit(text, generator_numbers)

    print(f"Загальний дохід: {total_income}")


if __name__ == "__main__":
    main()

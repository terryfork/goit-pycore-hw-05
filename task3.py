import sys

def open_log(file_path): # It's really bad idea to load entire log into RAM with function "load_logs(file_path: str) -> list".
                         # Real log files can be as big as hundreds gigabytes or even more. We should process log file line by line
    try:
        with open(file_path, "r", encoding='utf-8') as f:
            for line in f.readlines():
                yield line.strip()

    except Exception as e:
        print(f"Can't read file: {e}")
        exit()


def parse_log_line(line):
    parsed = {}
    split_line = line.split(' ')
    if len(split_line) < 4: #Minimal number of space-separated fields in normal log line
        print(f"Unable to parse line: {line}")
        return None
    parsed['datetime'] = " ".join(split_line[0:2])
    parsed['loglevel'] = split_line[2]
    parsed['msg'] = " ".join(split_line[3:])
    return parsed


def filter_logs_by_level(log_entry, log_level):
    if log_level != "" and log_entry['loglevel'].upper() == log_level:
        return True
    return False


def counters_keeper(): #Counters incapsulation by closure to avoid using global var
    counters = {}

    def count_logs_by_level(log_entry):
        nonlocal counters
        counters[log_entry['loglevel']] = 1 if log_entry['loglevel'] not in counters else counters[log_entry['loglevel']] + 1

    def get_counters():
        return counters

    return count_logs_by_level, get_counters

count_logs_by_level, get_counters = counters_keeper()


def display_log_counts(counters):
    levels_header = "Рівень логування"
    counters_header = "Кількість записів"
    #Calculate table fields width by maximum content length
    field1_width = max(map(len, list(counters.keys())+[levels_header]))
    field2_width = max(map(lambda n: len(str(n)), list(counters.values())+[counters_header]))
    #Print table
    print()
    print(levels_header.center(field1_width) + '│' + counters_header.center(field2_width))
    print("─"*(field1_width + field2_width + 1))
    for level, counter in counters.items():
        print(level.ljust(field1_width)+ '│' + str(counter).rjust(field2_width))


def main():
    argv = sys.argv
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print(f"Usage: {sys.argv[0]} <log_path> [log_level]")
    else:
        if len(sys.argv) == 3:
            log_level = sys.argv[2].upper()
            print(f"Записи логів для рівня '{log_level}':")
        else:
            log_level = ""

        log_reader = open_log(sys.argv[1])
        for line in log_reader:
            log_entry = parse_log_line(line)
            if log_entry != None:
                count_logs_by_level(log_entry)
                if filter_logs_by_level(log_entry, log_level):
                    print(line)

        display_log_counts(get_counters())


if __name__ == "__main__":
    main()
from pathlib import Path

ids: dict[int, int] = {}
largest_values: list[int] = [0, 0, 0]
input_path: Path = Path("input-1.txt").resolve()

with open(input_path, "r") as file:
    for line in file:
        formatted_line = int(line.replace("\n", ""))
        ids.setdefault(formatted_line, 0)
        ids[formatted_line] += 1

        current_value = ids[formatted_line]
        if current_value <= largest_values[2]:
            continue
        elif current_value <= largest_values[1]:
            largest_values.insert(2, current_value)
            largest_values.pop()
        elif current_value <= largest_values[0]:
            largest_values.insert(1, current_value)
            largest_values.pop()
        else:
            largest_values.insert(0, current_value)
            largest_values.pop()

largest_total = 1
smallest_values: list[int] = [9, 9, 9]
smallest_ids: list[int, None] = [None, None, None]
for identifier, current_value in ids.items():
    current_value = ids[identifier]
    if current_value in largest_values:
        largest_total *= identifier
        continue

    if current_value >= smallest_values[2]:
        continue
    elif current_value >= smallest_values[1]:
        smallest_values.insert(2, current_value)
        smallest_values.pop()
        smallest_ids.insert(2, identifier)
        smallest_ids.pop()
    elif current_value >= smallest_values[0]:
        smallest_values.insert(1, current_value)
        smallest_values.pop()
        smallest_ids.insert(1, identifier)
        smallest_ids.pop()
    else:
        smallest_values.insert(0, current_value)
        smallest_values.pop()
        smallest_ids.insert(0, identifier)
        smallest_ids.pop()

print(largest_total)
print(smallest_ids)
print(smallest_ids[0] * smallest_ids[1] * smallest_ids[2])

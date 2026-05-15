file_path = "data.txt"

new_item = input("Enter new item: ").strip()

with open(file_path, "r") as file:
    items = [line.strip() for line in file.readlines()]

low = 0
high = len(items)

while low < high:
    mid = (low + high) // 2

    print(f"\nIs '{new_item}' better than '{items[mid]}'?")
    answer = input("(y/n): ").lower()

    if answer == "y":
        high = mid
    else:
        low = mid + 1

items.insert(low, new_item)

with open(file_path, "w") as file:
    for item in items:
        file.write(item + "\n")

print(f"\n'{new_item}' inserted at rank #{low + 1}")
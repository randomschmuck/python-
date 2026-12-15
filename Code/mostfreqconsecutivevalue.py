def find_longest_run():
    values = []
    
    # Read integers until -1 is entered
    while True:
        try:
            val = int(input())
            if val == -1:
                break
            values.append(val)
        except ValueError:
            continue

    if not values:
        print("No values entered.")
        return

    max_val = values[0]
    max_run = 1
    
    current_val = values[0]
    current_run = 1

    for i in range(1, len(values)):
        if values[i] == current_val:
            current_run += 1
        else:
            if current_run > max_run:
                max_run = current_run
                max_val = current_val
            current_val = values[i]
            current_run = 1

    # Check the final sequence run
    if current_run > max_run:
        max_run = current_run
        max_val = current_val

    print(f"Value: {max_val}, Run: {max_run}")

if __name__ == "__main__":
    find_longest_run()

    
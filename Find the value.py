#Creating the dictionary with integer keys and values
d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

# 1. Get user input (keys in this dict are integers, so we convert input to int)

Given_int = int(input("Enter a key to look up (1-6): "))

    # 2. Check if the key exists and return the value
if Given_int in d:
    print(f"The value for key {Given_int} is: {d[Given_int]}")
elif Given_int < 1 or Given_int > 6:
    print("Key not found in the dictionary.")
else:
    print("Please enter a valid whole number.")
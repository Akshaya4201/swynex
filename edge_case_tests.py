def check_logic(reset, enable, a, b):

    values = [reset, enable, a, b]

    if None in values:
        return "ERROR: Missing input"

    if any(value not in [0, 1] for value in values):
        return "ERROR: Invalid input"

    output = (1 - reset) * enable * a * b

    return output


print("Test 1 - Normal input:")
print(check_logic(0, 1, 1, 1))

print("Test 2 - Missing input:")
print(check_logic(0, 1, None, 1))

print("Test 3 - Invalid input:")
print(check_logic(0, 1, 2, 1))
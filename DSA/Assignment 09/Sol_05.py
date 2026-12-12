def climb_stairs(n):
    if n <= 2:
        return n

    a, b = 1, 2

    # Calculate the number of ways to reach each stair
    for i in range(3, n + 1):
        a, b = b, a + b

    return b


n = int(input("\nEnter the number of stairs: "))
print("Number of ways:", climb_stairs(n))
print("\n")
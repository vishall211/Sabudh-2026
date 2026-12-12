def decrypt(code, k):
    n = len(code)
    result = [0] * n

    for i in range(n):

        # Sum the next k elements
        if k > 0:
            for j in range(1, k + 1):
                result[i] += code[(i + j) % n]

        # Sum the previous k elements
        elif k < 0:
            for j in range(1, abs(k) + 1):
                result[i] += code[(i - j) % n]

    return result


code = list(map(int, input("\nEnter array elements: ").split()))
k = int(input("\nEnter the value of k: "))

print("\nDecrypted code:", decrypt(code, k))
print("\n")
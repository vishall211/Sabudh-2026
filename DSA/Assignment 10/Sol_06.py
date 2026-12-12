def min_flips(nums, k):
    n = len(nums)
    flipped = [0] * n
    active = 0
    count = 0

    for i in range(n):

        # Remove the effect of expired flips
        if i >= k:
            active ^= flipped[i - k]

        # Flip if the current bit is 0
        if nums[i] ^ active == 0:
            if i + k > n:
                return -1

            flipped[i] = 1
            active ^= 1
            count += 1

    return count


nums = list(map(int, input("\nEnter binary array: ").split()))
k = int(input("\nEnter the value of k: "))

print("\nMinimum flips:", min_flips(nums, k))
print("\n")
def count_bst(n):
    dp = [0] * (n + 1)
    dp[0] = dp[1] = 1

    # Consider each node as the root
    for i in range(2, n + 1):
        for j in range(1, i + 1):
            dp[i] += dp[j - 1] * dp[i - j]

    return dp[n]


n = int(input("\nEnter the number of nodes: "))
print("Number of unique BSTs:", count_bst(n))
print("\n")
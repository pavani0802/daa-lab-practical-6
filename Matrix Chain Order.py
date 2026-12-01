def matrix_chain_order(p):
    n = len(p) - 1

    dp = [[0 for _ in range(n + 1)] for _ in range(n + 1)]

    for length in range(2, n + 1):
        for i in range(1, n - length + 2):
            j = i + length - 1
            dp[i][j] = float('inf')

            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + p[i - 1] * p[k] * p[j]

                if cost < dp[i][j]:
                    dp[i][j] = cost

    return dp[1][n]


n = int(input("Enter number of matrices: "))

p = list(map(int, input("Enter dimensions: ").split()))

if len(p) != n + 1:
    print("Invalid input! Enter", n + 1, "dimensions.")
else:
    result = matrix_chain_order(p)
    print("Minimum multiplication cost:", result)
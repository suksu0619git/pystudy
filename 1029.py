n = int(input())
prices = []

for i in range(n):
    line = input().strip()
    row = []
    for j in range(n):
        row.append(int(line[j]))
    prices.append(row)

totalMasks = 2 ** n
rowCount = totalMasks // 2
dp = []

for i in range(rowCount):
    dp.append([10] * n)
dp[0][0] = 0
answer = 1

for mask in range(1, totalMasks, 2):
    rowIndex = mask // 2
    if min(dp[rowIndex]) == 10:
        continue

    ownerCount = bin(mask).count("1")
    answer = max(answer, ownerCount)

    for owner in range(n):
        boughtPrice = dp[rowIndex][owner]
        if boughtPrice == 10:
            continue

        for buyer in range(n):
            buyerBit = 1 << buyer
            if mask & buyerBit:
                continue

            sellPrice = prices[owner][buyer]
            if sellPrice >= boughtPrice:
                nextMask = mask | buyerBit
                nextRow = nextMask // 2
                dp[nextRow][buyer] = min(dp[nextRow][buyer], sellPrice)

print(answer)
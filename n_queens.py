
N = 8

columns = [False] * N
diag1 = [False] * (2 * N - 1)
diag2 = [False] * (2 * N - 1)
queens = [-1] * N
solutions = []


def solve(row):
    if row == N:
        solutions.append(queens.copy())
        return

    for col in range(N):
        d1 = row - col + N - 1
        d2 = row + col

        if not columns[col] and not diag1[d1] and not diag2[d2]:
            queens[row] = col
            columns[col] = True
            diag1[d1] = True
            diag2[d2] = True

            solve(row + 1)

            queens[row] = -1
            columns[col] = False
            diag1[d1] = False
            diag2[d2] = False


solve(0)

print("Total solutions:", len(solutions))

for solution in solutions:
    print([col + 1 for col in solution])

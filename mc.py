
def is_valid(m, c):
    return (m == 0 or m >= c) and (3 - m == 0 or 3 - m >= 3 - c)

def dfs():
    start = (3, 3, 1)
    goal = (0, 0, 0)

    visited = set()

    def solve(state, path):
        m, c, boat = state

        if state in visited:
            return False

        visited.add(state)
        path.append(state)

        if state == goal:
            print("Solution:\n")
            for i in range(len(path)-1):
                m1, c1, b1 = path[i]
                m2, c2, b2 = path[i+1]

                # find move
                dm = abs(m1 - m2)
                dc = abs(c1 - c2)

                direction = "Left → Right" if b1 == 1 else "Right → Left"

                print(f"Step {i}: ({m1},{c1},{b1})")
                print(f"   Move: {dm}M {dc}C  [{direction}]")

            # print final state
            print(f"Step {len(path)-1}: {path[-1]}")
            return True

        moves = [(1,0), (2,0), (0,1), (0,2), (1,1)]

        for dm, dc in moves:
            if boat == 1:
                new = (m - dm, c - dc, 0)
            else:
                new = (m + dm, c + dc, 1)

            nm, nc, nb = new

            if 0 <= nm <= 3 and 0 <= nc <= 3 and is_valid(nm, nc):
                if solve(new, path.copy()):
                    return True

        return False

    if not solve(start, []):
        print("No solution found!")

dfs()
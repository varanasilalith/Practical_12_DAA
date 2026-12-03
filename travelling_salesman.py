from functools import lru_cache


def tsp_exact(dist_matrix):
    n = len(dist_matrix)
  
    @lru_cache(None)
    def dp(mask, pos):
        
        if mask == (1 << n) - 1:
            return dist_matrix[pos][0], [0]

        best_cost = float("inf")
        best_path = []

        for nxt in range(n):
            if not (mask & (1 << nxt)):
                cost, path = dp(mask | (1 << nxt), nxt)
                total_cost = dist_matrix[pos][nxt] + cost

                if total_cost < best_cost:
                    best_cost = total_cost
                    best_path = [nxt] + path

        return best_cost, best_path

    min_cost, path = dp(1, 0)
    return min_cost, [0] + path

distances = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0],
]

cost, route = tsp_exact(distances)
print(f"Optimal Route: {route}")
print(f"Minimum Cost: {cost}")  

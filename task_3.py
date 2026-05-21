import heapq

def min_cable_connection_cost(cables):
    if not cables:
        return 0

    heapq.heapify(cables)

    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        connection_cost = first + second
        total_cost += connection_cost

        heapq.heappush(cables, connection_cost)

    return total_cost

if __name__ == "__main__":
    cables = [4, 3, 2, 6]

    result = min_cable_connection_cost(cables)

    print("Мінімальна загальна вартість з'єднання кабелів:", result)
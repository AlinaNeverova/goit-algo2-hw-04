"""Побудова моделi графа"""

from collections import deque, defaultdict

# Основні вершини графа
terminals = ["Термінал 1", "Термінал 2"]
warehouses = ["Склад 1", "Склад 2", "Склад 3", "Склад 4"]
shops = [f"Магазин {i}" for i in range(1, 15)]

vertices = terminals + warehouses + shops

# Ребра графа з пропускними здатностями
edges = [
    ("Термінал 1", "Склад 1", 25),
    ("Термінал 1", "Склад 2", 20),
    ("Термінал 1", "Склад 3", 15),

    ("Термінал 2", "Склад 3", 15),
    ("Термінал 2", "Склад 4", 30),
    ("Термінал 2", "Склад 2", 10),

    ("Склад 1", "Магазин 1", 15),
    ("Склад 1", "Магазин 2", 10),
    ("Склад 1", "Магазин 3", 20),

    ("Склад 2", "Магазин 4", 15),
    ("Склад 2", "Магазин 5", 10),
    ("Склад 2", "Магазин 6", 25),

    ("Склад 3", "Магазин 7", 20),
    ("Склад 3", "Магазин 8", 15),
    ("Склад 3", "Магазин 9", 10),

    ("Склад 4", "Магазин 10", 20),
    ("Склад 4", "Магазин 11", 10),
    ("Склад 4", "Магазин 12", 15),
    ("Склад 4", "Магазин 13", 5),
    ("Склад 4", "Магазин 14", 10),
]

print("Кількість основних вершин:", len(vertices))


"""Пошук максимального потоку"""

def add_edge(graph, capacity, start, end, value):
    # Додаємо пряме і зворотне ребро
    graph[start].append(end)
    graph[end].append(start)

    capacity[(start, end)] += value
    capacity[(end, start)] += 0


def bfs(graph, capacity, source, sink):
    # Шукаємо найкоротший шлях
    parent = {source: None}
    queue = deque([(source, float("inf"))])

    while queue:
        current, flow = queue.popleft()

        for next_node in graph[current]:
            if next_node not in parent and capacity[(current, next_node)] > 0:
                parent[next_node] = current
                new_flow = min(flow, capacity[(current, next_node)])

                if next_node == sink:
                    return new_flow, parent

                queue.append((next_node, new_flow))

    return 0, parent


def edmonds_karp(edges, terminals, shops):
    graph = defaultdict(list)
    capacity = defaultdict(int)
    flow = defaultdict(int)

    source = "Джерело"
    sink = "Сток"

    # Додаємо основні ребра
    for start, end, value in edges:
        add_edge(graph, capacity, start, end, value)

    # Додаємо джерело до терміналів
    for terminal in terminals:
        terminal_capacity = sum(value for start, end, value in edges if start == terminal)
        add_edge(graph, capacity, source, terminal, terminal_capacity)

    # Додаємо магазини до стоку
    for shop in shops:
        shop_capacity = sum(value for start, end, value in edges if end == shop)
        add_edge(graph, capacity, shop, sink, shop_capacity)

    max_flow = 0
    steps = []
    terminal_shop_flow = defaultdict(int)

    while True:
        path_flow, parent = bfs(graph, capacity, source, sink)

        if path_flow == 0:
            break

        max_flow += path_flow

        path = []
        current = sink

        # Відновлюємо шлях
        while current is not None:
            path.append(current)
            current = parent[current]

        path.reverse()

        # Оновлюємо залишкові пропускні здатності
        current = sink
        while current != source:
            previous = parent[current]

            capacity[(previous, current)] -= path_flow
            capacity[(current, previous)] += path_flow

            flow[(previous, current)] += path_flow
            flow[(current, previous)] -= path_flow

            current = previous

        steps.append((path, path_flow))

        terminal = path[1]
        shop = path[-2]
        terminal_shop_flow[(terminal, shop)] += path_flow

    return max_flow, flow, steps, terminal_shop_flow


"""Розрахунок максимального потоку"""

max_flow, flow, steps, terminal_shop_flow = edmonds_karp(edges, terminals, shops)

print("Максимальний потік:", max_flow)


"""Логіка кожного кроку"""

print("Кроки збільшення потоку:")

for i, (path, value) in enumerate(steps, start=1):
    print(f"{i}. {' -> '.join(path)} | +{value}")


"""Підготовка таблиці"""

def print_result_table(terminals, shops, terminal_shop_flow):
    # Виводимо таблицю результатів
    print(f"{'Термінал':<12} {'Магазин':<12} {'Фактичний потік'}")

    for terminal in terminals:
        for shop in shops:
            value = terminal_shop_flow[(terminal, shop)]
            print(f"{terminal:<12} {shop:<12} {value}")


print_result_table(terminals, shops, terminal_shop_flow)
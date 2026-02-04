import heapq #El módulo heapq implementa colas de prioridad (heaps)

class Node:
    def __init__(self, position, parent=None, path_cost=0, action=None): #AGREGAR ACTION
        self.position = position
        self.parent = parent
        self.path_cost = path_cost
        self.action = action  #acción que llevó a este nodo

    def __lt__(self, other):
        return self.path_cost < other.path_cost


class Problem:
    #DEFINA la Class problem como lo considere necesario, puede basarse del ejemplo de Bucharest#
    def __init__(self, maze, start, goal):
        self.maze = maze
        self.start = start
        self.goal = goal

        # Acciones posibles: arriba, abajo, izquierda, derecha
        self.actions = {
            "UP": (-1, 0),
            "DOWN": (1, 0),
            "LEFT": (0, -1),
            "RIGHT": (0, 1)
            }

    #estructura formal del problema
    def actions_available(self, state):
        valid_actions = []
        for action, move in self.actions.items():
            nx = state[0] + move[0]
            ny = state[1] + move[1]
            if self.maze[nx][ny] != "#":
                valid_actions.append(action)
        return valid_actions

    def result(self, state, action):
        move = self.actions[action]
        return (state[0] + move[0], state[1] + move[1])

    def action_cost(self, state, action):
        return 1


def find_exit(maze):
    start = (1, 1)  # Posición inicial basado en la documentación suministrada
    end = (1, 6)    # Posición de la salida basado en la documentación suministrada

    #DEFINA el conjunto de actions posibles#
    problem = Problem(maze, start, end) #COMPLETE LA DEFINICIÓN DEL OBJETO Y ADAPTELO EN LOS PUNTOS QUE LO REQUIERAN

    def manhatan_distance(pos, goal):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])  # Distancia de Manhattan

    def get_neighbors(pos):  #ESTA ES LA FUNCIÓN QUE DEBERIA AJUSTAR PARA HACER TRACKING DE LOS MOVIMIENTOS (Up, Down, Right, Left)
        neighbors = [] #lista de vecinos
        for action, move in problem.actions.items():  #Tenga en cuenta que para que esto sea funcional ya debio haber definido el objeto problem
            neighbor = (pos[0] + move[0], pos[1] + move[1])
            if maze[neighbor[0]][neighbor[1]] != "#": #si el vecino es diferente a "#" pared agregarlo a la lista de vecinos
                neighbors.append((neighbor, action))
        return neighbors

    start_node = Node(start, path_cost=0)
    frontier = [(manhatan_distance(start, end), start_node)]
    heapq.heapify(frontier) #Convierte la lista frontier en una cola de prioridad (heap)
    reached = {start: start_node}

    while frontier:
        _, node = heapq.heappop(frontier)

        if node.position == end:
            return reconstruct_path(node)

        for neighbor, action in get_neighbors(node.position):
            new_cost = node.path_cost + problem.action_cost(node.position, action)

            if neighbor not in reached or new_cost < reached[neighbor].path_cost:
                reached[neighbor] = Node(
                    neighbor,
                    parent=node,
                    path_cost=new_cost,
                    action=action
                )
                priority = new_cost + manhatan_distance(neighbor, end)
                heapq.heappush(frontier, (priority, reached[neighbor]))

    return None  # No se encontró salida


def reconstruct_path(node):  #AJUSTAR FUNCIONES PARA ADEMAS DE LAS POSICIONES, MOSTRAR LAS ACCIONES TOMADAS
    path = []
    while node:
        path.append((node.position, node.action))
        node = node.parent
    path.reverse()
    return path


maze = [
    ["#", "#", "#", "#", "#", "#", "#","#"],
    ["#", "S", "#", " ", "#", " ", "E","#"],
    ["#", " ", " ", " ", "#", " ", " ","#"],
    ["#", " ", "#", " ", " ", " ", "#","#"],
    ["#", "#", "#", "#", "#", "#", "#","#"],
    ["#", "#", "#", "#", "#", "#", "#","#"]
]

path = find_exit(maze)
print("Path to exit:", path)

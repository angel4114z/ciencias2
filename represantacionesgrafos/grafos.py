import random

class Vertice:
    """Representa un vértice en un grafo, con su id y datos."""
    
    def __init__(self, id, data=None):
        self.id = id
        self.data = data

    def __repr__(self):
        return f"{self.id}[{self.data}]"

class Grafo:
    """Representa un grafo, manejando las operaciones y representaciones."""

    def __init__(self):
        self.vertices = {}
        self.aristas = set()

    def agregar_vertice(self, vertice_obj):
    
        self.vertices[vertice_obj.id] = vertice_obj

    def agregar_arista(self, id1, id2):    
        
        if id1 in self.vertices and id2 in self.vertices:
            # Usamos un conjunto para evitar aristas duplicadas
            self.aristas.add(tuple(sorted((id1, id2))))
        else:
            print(f"Error: Uno o ambos vértices ({id1}, {id2}) no existen.")

    def generar_grafo_aleatorio(self, num_vertices):
        
        for i in range(1, num_vertices + 1):
            data = random.randint(10, 100) # Datos aleatorios entre 10 y 100
            self.agregar_vertice(Vertice(i, data))
            
        ids_vertices = list(self.vertices.keys())
        for i in range(num_vertices):
            for j in range(i + 1, num_vertices):
                if random.random() > 0.5:
                    self.agregar_arista(ids_vertices[i], ids_vertices[j])

    def crear_grafo_manual(self):
        
        while True:
            try:
                num_vertices = int(input("Ingrese el número de vértices (4-1000): "))
                if 4 <= num_vertices <= 1000:
                    break
                else:
                    print("ingrese un número entre 4 y 1000")
            except ValueError:
                print("ingrese un número")
        
        for i in range(1, num_vertices + 1):
            data = input(f"Ingrese el vértice {i}: ")
            self.agregar_vertice(Vertice(i, data))

        print(f"\nGrafo creado con {num_vertices} vértices.")
        print("ingrese las aristas como pares de vértices (1 2) o 'fin' para terminar.")
        while True:
            entrada = input("> ")
            if entrada.lower() == 'fin':
                break
            try:
                id1, id2 = map(int, entrada.split())
                self.agregar_arista(id1, id2)
            except (ValueError, IndexError):
                print("Formato de entrada incorrecto Use 'id1 id2'")
    
    def mostrar_representaciones(self):
        
        
        if not self.vertices:
            print("El grafo no tiene vértices, No se pueden generar representaciones.")
            return

        ids_vertices = sorted(list(self.vertices.keys()))
        aristas = list(self.aristas)
        num_vertices = len(ids_vertices)
        num_aristas = len(aristas)
        
        
        
        print("\nMatriz de Adyacencia")
        adj_matrix = [[0] * num_vertices for _ in range(num_vertices)]
        for u, v in aristas:
            idx_u = ids_vertices.index(u)
            idx_v = ids_vertices.index(v)
            adj_matrix[idx_u][idx_v] = 1
            adj_matrix[idx_v][idx_u] = 1
        
        
        for i, row in enumerate(adj_matrix):
            print(" ".join(map(str, row)))
            
        
        
        
        print("\nMatriz de Incidencia")
        inc_matrix = [[0] * num_aristas for _ in range(num_vertices)]
        for j, (u, v) in enumerate(aristas):
            inc_matrix[ids_vertices.index(u)][j] = 1
            inc_matrix[ids_vertices.index(v)][j] = 1
        
        for i, row in enumerate(inc_matrix):
            print(" ".join(map(str, row)))





        print("\nLista de Adyacencia")
        adj_list = {v_id: [] for v_id in ids_vertices}
        for u, v in aristas:
            adj_list[u].append(self.vertices[v])
            adj_list[v].append(self.vertices[u])

        
        for vertice_id, vecinos in adj_list.items():
            print(f"{self.vertices[vertice_id]}: {[v.data for v in vecinos]}")



        print("\nLista de Incidencia")
        inc_list = {v_id: [] for v_id in ids_vertices}
        for i, (u, v) in enumerate(aristas):
            inc_list[u].append(f"a{i+1}")
            inc_list[v].append(f"a{i+1}")

        
        for vertice_id, aristas_inc in inc_list.items():
            print(f"{self.vertices[vertice_id]}: {aristas_inc}")

def main():

    grafo = Grafo()

    opcion = input("crear grafo manualmente o automaticamente m/a: ").lower()

    if opcion == 'm':
        grafo.crear_grafo_manual()
    elif opcion == 'a':
        while True:
            try:
                num_vertices = int(input("Ingrese el número de vértices para el grafo aleatorio max 1000 min 4: "))
                if 4 <= num_vertices <= 1000:
                    grafo.generar_grafo_aleatorio(num_vertices)
                    break
                else:
                    print("ingrese numero valido")
            except ValueError:
                print("ingrese un numero")
    else:
        print("Opcion no valida")
        return
        
    print("\nGrafo Creado:")
    print(f"Vértices: {[v for v in grafo.vertices.values()]}")
    print(f"Aristas: {list(grafo.aristas)}")
    
    grafo.mostrar_representaciones()

if __name__ == "__main__":
    main()
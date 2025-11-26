# Árbol de peso mínimo con el algoritmo de Prim
import networkx as nx
import matplotlib.pyplot as plt

def construir_grafica_ejemplo():
    """
    Construye la gráfica ponderada de ejemplo
    (la misma del material de Matemáticas Discretas).
    """
    G = nx.Graph()
    G.add_weighted_edges_from([
        (1, 7, 85), (7, 16, 61), (12, 16, 68), (10, 11, 34),
        (14, 10, 65), (6, 5, 99), (15, 13, 64), (1, 11, 60),
        (16, 12, 85), (11, 12, 93), (1, 2, 79), (1, 15, 92),
        (17, 13, 89), (15, 6, 40), (15, 2, 99), (1, 3, 75),
        (15, 14, 69), (6, 17, 79), (2, 5, 59), (1, 12, 82),
        (7, 10, 89), (5, 3, 73), (15, 12, 80)
    ])
    return G


def prim(G):
    """
    Implementación del algoritmo de Prim tal como se explica en el link.
    Regresa una lista de aristas (u, v, peso) que forman el árbol de peso mínimo.
    Además imprime paso a paso qué arista se va eligiendo.
    """
    masinf = float('inf')

    # A: diccionario con info para cada vértice aún no conectado
    # Formato: A[v] = (mejor_vecino_en_T, peso)
    A = {v: (None, masinf) for v in G.nodes}
    v0 = list(A.keys())[0]   # vértice inicial arbitrario
    del A[v0]

    aristas_buenas = []
    print("=== Algoritmo de Prim ===")
    print(f"Vértice inicial: {v0}")

    # Inicializamos las mejores aristas para los vecinos de v0
    for v in G.neighbors(v0):
        A[v] = (v0, G[v][v0]['weight'])

    paso = 1
    while A:
        # Encontrar la mejor arista de T a A
        mejor_peso = masinf
        mejor_v = None
        for v in A.keys():
            if A[v][1] < mejor_peso:
                mejor_v = v
                mejor_peso = A[v][1]

        vecino_T, peso = A[mejor_v]
        aristas_buenas.append((mejor_v, vecino_T, peso))
        print(f"Paso {paso}: agrego arista ({vecino_T}, {mejor_v}) con peso {peso}")
        paso += 1

        # Quitamos este vértice de A (ya está en T)
        del A[mejor_v]

        # Actualizamos, si es necesario, la mejor arista para sus vecinos
        for v in G.neighbors(mejor_v):
            if v in A:  # solo vértices que aún no están en T
                w = G[v][mejor_v]['weight']
                if w < A[v][1]:
                    A[v] = (mejor_v, w)

    return aristas_buenas


def main():
    G = construir_grafica_ejemplo()

    # Ejecutamos Prim y construimos el árbol de peso mínimo H
    mst_edges = prim(G)
    H = nx.Graph()
    H.add_weighted_edges_from(mst_edges)

    # Posiciones y etiquetas de pesos
    pos = nx.kamada_kawai_layout(G)
    labels_full = nx.get_edge_attributes(G, 'weight')
    labels_mst = nx.get_edge_attributes(H, 'weight')

    # Gráfica comparativa
    fig, ax = plt.subplots(1, 2, figsize=(12, 6))

    # Gráfica original
    ax[0].set_title("Gráfica original")
    nx.draw(G, pos=pos, ax=ax[0],
            with_labels=True, node_color="#bbbb22", node_size=500)
    nx.draw_networkx_edge_labels(G, pos, ax=ax[0], edge_labels=labels_full)

    # Árbol de peso mínimo (Prim)
    ax[1].set_title("Árbol de peso mínimo (Prim)")
    nx.draw(H, pos=pos, ax=ax[1],
            with_labels=True, node_color="#bbbb22", node_size=500)
    nx.draw_networkx_edge_labels(H, pos, ax=ax[1], edge_labels=labels_mst)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()

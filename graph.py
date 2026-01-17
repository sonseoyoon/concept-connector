import networkx as nx
import math
from topics import extract_topics_from_paper

def build_topic_graph(papers):
    # undirected graph 
    G = nx.Graph()

    # topic co-occurrence graph
    for paper in papers:
        topics = list(extract_topics_from_paper(paper))
        for i in range(len(topics)):
            for j in range(i + 1, len(topics)):
                G.add_edge(topics[i], topics[j])

    # penalise generic nodes
    node_cost = {}
    for node in G.nodes():
        
		# no.of neighbours each node has --> more=higher degree
        degree = G.degree(node) 
        node_cost[node] = math.sqrt(degree) # in btw linear & log. log overpenalises no.of hops while linear can be too narrow/technical

    # edge weights -> networkx only understands edge weights, so simulate edge costs as sum of all nodes in the path (except for starting node)
    for u, v in G.edges():
        # cost of entering v 
        G[u][v]["weight"] = node_cost[v]

    return G

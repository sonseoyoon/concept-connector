import networkx as nx

def find_top_k_topic_paths(G, start, end, k=5, max_hops=6):
    start = start.lower()
    end = end.lower()

    if start not in G or end not in G:
        return []

    try:
        # shortest -> lowest total weight, simple-> no loops
        paths_generator = nx.shortest_simple_paths(
            G, start, end, weight="weight"
        )

        results = []
        for path in paths_generator: # paths are from best to worse
            # safety constraint
            if len(path) <= max_hops:
                results.append(path)

            if len(results) >= k:
                break

        return results

    except nx.NetworkXNoPath: # if no paths exist
        return []

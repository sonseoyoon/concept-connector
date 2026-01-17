from api import fetch_papers
from graph import build_topic_graph
from path import find_top_k_topic_paths

topic_a = input("Enter start topic: ").strip().lower()
topic_b = input("Enter end topic: ").strip().lower()

papers_a = fetch_papers(topic_a, limit=30)
papers_b = fetch_papers(topic_b, limit=30)

all_papers = papers_a + papers_b

G = build_topic_graph(all_papers)

# print("Graph nodes:", G.number_of_nodes())
# print("Graph edges:", G.number_of_edges())

paths = find_top_k_topic_paths(G, topic_a, topic_b, k=5)

if paths:
    print("\nTop topic paths found:\n")
    for i, path in enumerate(paths, 1):
        print(f"Path {i}:")
        print(" — ".join(path))
        print()
else:
    print("\nNo topic paths found.")


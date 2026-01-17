# Concept Connector (Academic Literature)

This project explores how two research topics are conceptually connected by building a **topic co-occurrence graph** from academic literature and finding the most meaningful paths between them.

The system uses papers as evidence, extracts topics (concepts), and applies graph-based reasoning to surface explanatory connections while down-weighting overly generic concepts.

---

## What this project does

1. Prompts the user to enter two topics
2. Fetches academic papers for each topic using the OpenAlex API
3. Extracts concepts (topics) from the papers
4. Builds a topic co-occurrence graph
5. Penalises generic topics using node degree
6. Finds the best (lowest-cost) conceptual paths between the topics

---

## Example output
Top topic paths found:

Path 1:
architecture — abstraction — machine learning

Path 2:
architecture — unsupervised learning — machine learning

Path 3:
architecture — deep neural networks — machine learning

Path 4:
architecture — systems engineering — machine learning

Path 5:
architecture — architectural design — computer science — cybernetics — machine learning


These paths represent **conceptual associations**, not causality.

---

## How it works (methodology)

- **Nodes**: Topics / concepts extracted from papers  
- **Edges**: Two topics co-occur in the same paper  
- **Graph type**: Undirected  
- **Node cost**: Square root of node degree (generic topics are penalised)  
- **Path cost**: Sum of node costs along the path  
- **Algorithm**: Weighted shortest simple paths (NetworkX)

This balances specificity and interpretability in dense topic graphs.

---

## Project structure
concept-connector/
├─ api.py # Fetches papers from OpenAlex
├─ topics.py # Extracts topics from papers
├─ graph.py # Builds the topic graph and assigns costs
├─ path.py # Finds top-k weighted paths
├─ main.py # User interface and orchestration
├─ requirements.txt
└─ README.md

---

## How to run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```
### 2. Run 
python main.py

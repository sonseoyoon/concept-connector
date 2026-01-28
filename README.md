# Concept Connector 

This project explores how two research topics are conceptually connected by building a **topic co-occurrence graph** from academic literature and finding the most meaningful paths between them.

The system uses papers as evidence, extracts topics (concepts), and applies graph-based reasoning to surface explanatory connections while down-weighting overly generic concepts.

---

## What this project does

1. Prompts the user to enter two topics
2. Fetches relevant academic papers using the OpenAlex API
3. Extracts topics from the retrieved papers
4. Builds a topic co-occurrence graph
5. Identifies meaningful conceptual connections between the topics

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

## How It Works (Methodology)

Academic papers are represented as a topic graph, where nodes correspond to extracted topics or concepts, and edges connect topics that co-occur within the same paper.  
The resulting graph is undirected.

To reduce the influence of overly generic topics, each node is assigned a cost proportional to the square root of its degree, penalising highly connected nodes.  
Path cost is defined as the sum of node costs along a path.

Connections between concepts are identified using weighted shortest simple paths computed with NetworkX.  
This approach balances interpretability and specificity when exploring dense topic graphs.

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
```bash
python main.py
```


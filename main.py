import nltk
from nltk.corpus import wordnet as wn
import networkx as nx
import matplotlib.pyplot as plt

nltk.download('wordnet')

word = "dog"
synset = wn.synsets(word)[0]

G = nx.Graph()

G.add_node(word)


for lemma in synset.lemmas()[:3]:
    G.add_edge(word, lemma.name())

for hyper in synset.hypernyms():
    G.add_edge(word, hyper.lemma_names()[0])

for hypo in synset.hyponyms()[:5]:
    G.add_edge(word, hypo.lemma_names()[0])

plt.figure(figsize=(8, 6))
pos = nx.spring_layout(G, seed=42)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=2500,
    font_size=9
)

plt.title(f"WordNet Graph for '{word}'")
plt.show()
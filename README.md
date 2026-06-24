# WordNet Semantic Graph Visualization

A simple Python project that visualizes semantic relationships of a word using WordNet, NetworkX, and Matplotlib.

## Features

- Retrieves semantic relationships from WordNet
- Displays synonyms, hypernyms, and hyponyms
- Creates a graph visualization using NetworkX
- Easy to customize for any word

## Project Structure

```text
.
├── main.py
├── output_image/
└── requirement.txt
```

## Requirements

Install dependencies:

```bash
pip install -r requirement.txt
```

### requirement.txt

```txt
pyvis
nltk
```

Additional packages used by the project:

```bash
pip install networkx matplotlib
```

## Usage

Run the script:

```bash
python main.py
```

The first run will automatically download the WordNet dataset.

## Configuration

Change the target word in `main.py`:

```python
word = "tree"
```

Example words:

```python
word = "dog"
word = "car"
word = "computer"
word = "house"
```

## How It Works

1. Retrieves the first WordNet synset for the given word.
2. Extracts:
   - Synonyms
   - Hypernyms (parent concepts)
   - Hyponyms (child concepts)
3. Creates a graph using NetworkX.
4. Displays the graph using Matplotlib.

## Example Graph Structure

```text
          plant
            |
            |
           tree
       /    |    \
    wood  timber  tree_diagram
             |
      ┌──────┴──────┐
      │             │
  oak_tree     pine_tree
```

## Libraries Used

- nltk
- networkx
- matplotlib
- pyvis

## Applications

- Natural Language Processing (NLP)
- Semantic Network Visualization
- Educational Projects
- Linguistic Analysis

## License

This project is open source and available for educational purposes.
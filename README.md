# Artificial Intelligence in Concrete Materials: A Scientometric View

This repository provides a Python/PyTorch implementation of the research detailed in the paper [Artificial Intelligence in Concrete Materials: A Scientometric View](https://arxiv.org/pdf/2209.09636v1) by Zhanzhao Li and Aleksandra Radlińska. The paper explores the intersection of artificial intelligence (AI) and concrete materials science, analyzing the research trends and opportunities in this field using scientometric methods.

## Core Concept

The research focuses on applying AI to concrete materials, a crucial area in civil engineering. AI has shown great potential in optimizing mixture designs and predicting the service life of cementitious systems. The authors use scientometric analysis to examine published literature (1990–2020) to identify key trends, co-occurrence of keywords, and co-citation patterns. This systematic approach helps to uncover the knowledge structure of the field and highlights emerging research opportunities.

### What is Scientometric Analysis?

Scientometric analysis is a quantitative method used to study and evaluate scientific literature. By analyzing patterns such as keyword co-occurrence and document co-citation, researchers can map the evolution of a research field, identify influential works, and uncover gaps in knowledge.

## Repository Overview

This repository contains Python code, primarily using PyTorch and related data analysis libraries, to reproduce the scientometric analysis described in the paper. The implementation includes data preprocessing, visualization of keyword co-occurrence networks, and co-citation analysis.

### Key Features

1. **Data Preprocessing**: 
   - Cleans and organizes bibliographic data retrieved from the Web of Science.
   - Extracts relevant metadata such as keywords, authors, and publication years.

2. **Keyword Co-Occurrence Analysis**:
   - Builds a co-occurrence matrix from keywords in the dataset.
   - Visualizes research trends using network graphs.

3. **Co-Citation Analysis**:
   - Analyzes relationships between cited documents to identify influential publications.
   - Constructs and visualizes a co-citation network.

4. **Visualization Tools**:
   - Generates heatmaps, network graphs, and temporal trends to present insights.
   - Uses libraries such as Matplotlib, Seaborn, and NetworkX for visualization.

5. **Reproducible Workflow**:
   - Includes detailed scripts to ensure the scientometric analysis can be reproduced with similar datasets.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/ai-concrete-scientometric.git
   cd ai-concrete-scientometric
   ```

2. Create a Python virtual environment and activate it:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Prepare the Dataset**:
   - Download and preprocess the bibliographic data from the Web of Science or similar platforms.
   - Save the data in the `data/` directory in CSV or JSON format.

2. **Run Keyword Co-Occurrence Analysis**:
   ```bash
   python keyword_analysis.py
   ```
   This script processes the dataset, builds the co-occurrence matrix, and generates visualizations.

3. **Run Co-Citation Analysis**:
   ```bash
   python co_citation_analysis.py
   ```
   This script identifies co-citation relationships and creates a network graph of influential papers.

4. **Generate Visualizations**:
   - Additional scripts for customized plots and analysis can be found in the `visualization/` directory.

## Code Structure

```
ai-concrete-scientometric/
│
├── data/                     # Directory to store input datasets
├── results/                  # Directory to store analysis outputs
├── keyword_analysis.py       # Script for keyword co-occurrence analysis
├── co_citation_analysis.py   # Script for co-citation analysis
├── visualization/            # Scripts for generating visualizations
├── utils/                    # Utility functions for data processing
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

## Example Outputs

1. **Keyword Co-Occurrence Network**:
   Visualizes how frequently keywords appear together in research, highlighting major themes in AI for concrete materials.

2. **Co-Citation Network**:
   Displays relationships among frequently cited documents, identifying influential studies in the field.

3. **Temporal Trends**:
   Plots the growth of publications and keyword usage over time, showcasing how the field has evolved.

## Dependencies

- Python 3.8 or higher
- PyTorch
- NumPy
- Pandas
- Matplotlib
- Seaborn
- NetworkX

See `requirements.txt` for the full list of dependencies.

## Contributions

Contributions are welcome. If you wish to add features or improve the implementation, please fork the repository and submit a pull request. Ensure that your code follows the repository's coding guidelines.

## Citation

If you use this code in your research, please cite the original paper:

```
@article{li2022ai_concrete,
  title={Artificial Intelligence in Concrete Materials: A Scientometric View},
  author={Zhanzhao Li and Aleksandra Radlińska},
  journal={arXiv preprint arXiv:2209.09636},
  year={2022}
}
```

## License

This repository is licensed under the MIT License. See the `LICENSE` file for details.
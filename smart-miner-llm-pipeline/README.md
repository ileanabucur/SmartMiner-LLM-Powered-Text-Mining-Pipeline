# SmartMiner: LLM-Powered Text Mining Pipeline

SmartMiner is a modular text mining pipeline powered by Large Language Models (LLMs). It performs document classification, keyword extraction, summarization, and topic labeling using few-shot prompting and vector search.

## Features
- 🔍 LLM-based semantic enrichment of documents
- 🧠 Few-shot document classification via OpenAI/GPT or LLaMA
- 🪄 Keyword and summary extraction with zero-shot prompting
- 🗂️ Topic assignment with unsupervised topic models (optional)
- 📦 Easily pluggable with Elasticsearch / FAISS for indexing

## Requirements
- Python 3.9+
- `openai`, `scikit-learn`, `pandas`, `langchain`, `tqdm`

## Quickstart

```bash
pip install -r requirements.txt
python pipeline.py data/sample_docs.csv
```

## Future Ideas
- Integration with RAG pipelines
- Adding NER & relation extraction steps
- Active learning loop with LLM feedback

## License
MIT

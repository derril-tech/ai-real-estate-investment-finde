# Retrievers Package - LangChain Retrievers

This package contains custom LangChain retrievers for real estate data and document search.

## Purpose
- Custom retrievers for property and document search
- Vector similarity search implementations
- Real estate domain-specific retrieval logic

## Structure
```
packages/retrievers/
├── src/
│   ├── retrievers/     # Custom retriever implementations
│   ├── embeddings/     # Embedding generation utilities
│   ├── filters/        # Search and filtering logic
│   └── utils/          # Retriever utilities
├── dist/               # Built retrievers
└── package.json        # Package configuration
```

## Retrievers to Implement
- Property Comparable Retriever (geospatial + similarity)
- Document Search Retriever (T12, rent rolls, OMs)
- Market Data Retriever (trends, analytics)
- Geospatial Retriever (location-based search)
- Hybrid Retriever (BM25 + semantic similarity)

## Guidelines
- Use pgvector for vector similarity search
- Implement hybrid search strategies
- Include proper filtering and ranking
- Ensure citations and confidence scores
- Optimize for real estate domain queries

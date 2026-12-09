
# A18 – AI Embeddings and Vector Databases

## Student Information

- University: Vistula University
- Student: Elshan Ustayev
- Student ID: 73809
- Course: Team Project – IT
- Topic: A18 – AI Embeddings and Vector Databases
- Level: Advanced
- Date: 09.12.2026

## Project Overview

This project explains AI embeddings and vector databases through theoretical explanations and a practical semantic search application.

The application converts text into numerical vectors and finds relevant documents based on their meaning instead of exact keywords.

## Presentation Materials

- [GitHub Repository](https://github.com/vistula-team-project-73809/A18-Embeddings-Vector-Databases)
- [PowerPoint Presentation](A18_Modern_Presentation.pptx)
- [PDF Presentation](A18_Modern_Presentation.pdf)
- [Speaking Script](A18_Individual_20_Minute_Script.pdf)
- YouTube Recording: Link will be added after uploading.

## Presentation Contents

1. Introduction to artificial intelligence
2. What are embeddings?
3. How embeddings work
4. Understanding vectors
5. Cosine similarity
6. Vector databases
7. Traditional databases vs vector databases
8. Vector database architecture
9. Semantic search
10. Practical application and code
11. Testing and limitations
12. Conclusion

## Technologies Used

- Python 3.12
- Streamlit
- Sentence Transformers
- ChromaDB
- all-MiniLM-L6-v2 embedding model
- GitHub

## Application Features

- Text-to-vector conversion
- 384-dimensional embeddings
- Vector storage using ChromaDB
- Semantic search
- Cosine similarity calculation
- Display of the three most similar documents
- Interactive web interface
- Query embedding visualization

## System Architecture

```mermaid
flowchart TD
    A[User Search Query] --> B[Streamlit Interface]
    B --> C[Sentence Transformer Model]
    C --> D[384-Dimensional Query Vector]
    F[Original Documents] --> G[Document Embeddings]
    G --> E[ChromaDB Vector Database]
    D --> E
    E --> H[Cosine Similarity Search]
    H --> I[Top 3 Search Results]
    I --> J[Display Results and Scores]
```

## Installation and Running Instructions

### Step 1: Clone the repository

```bash
git clone https://github.com/vistula-team-project-73809/A18-Embeddings-Vector-Databases.git
cd A18-Embeddings-Vector-Databases
```

### Step 2: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Run the application

```bash
python -m streamlit run app.py
```

### Step 4: Open the application

Open the following address in your browser:

http://localhost:8501

An internet connection is required when downloading the embedding model for the first time.

## Source Code

- [app.py](app.py)
- [requirements.txt](requirements.txt)

## Application Testing

The application was manually tested using five different search queries.

| Search Query | Expected Relevant Result |
|---|---|
| Soccer | Football |
| Animals | Cats and dogs |
| Coding | Python programming |
| How to protect my account? | Passwords and authentication |
| Artificial intelligence | AI and machine learning |

The Soccer test returned a football-related document as the first result with a cosine similarity score of 0.5961.

## Testing Screenshots

### Test 1 – Soccer

![Soccer Test](soccer-test.png)

### Test 2 – Animals

![Animals Test](animals-test.png)

### Test 3 – Coding

![Coding Test](coding-test.png)

### Test 4 – Account Security

![Security Test](security-test.png)

### Test 5 – Artificial Intelligence

![AI Test](ai-test.png)

## Limitations

- The application contains only ten sample documents.
- Search results are not always perfectly relevant.
- The application always returns three results.
- The vector database is stored in memory.
- A larger dataset could improve the usefulness of the application.

## Future Improvements

- Add more documents.
- Implement persistent vector storage.
- Add a minimum similarity threshold.
- Support document uploads.
- Compare different embedding models.

## Individual Contributions

Elshan Ustayev:

- Preparation of the A18 technical presentation.
- Explanation of embeddings and vector databases.
- Implementation of the semantic search application.
- Manual application testing.
- Preparation of screenshots and documentation.
- Recording of the individual technical presentation.

AI tools were used to assist with presentation preparation, source code and documentation.

## References

- Python: https://www.python.org/
- Streamlit: https://docs.streamlit.io/
- ChromaDB: https://docs.trychroma.com/
- Sentence Transformers: https://www.sbert.net/
- Embedding Model: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

## Conclusion

This project demonstrates how AI embeddings and vector databases can work together to perform semantic search. The practical application shows how information can be converted into vectors, stored and retrieved based on semantic similarity.

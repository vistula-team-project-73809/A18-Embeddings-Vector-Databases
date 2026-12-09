
import streamlit as st
import chromadb
from sentence_transformers import SentenceTransformer

st.set_page_config(
    page_title="AI Semantic Search",
    page_icon="🔍"
)

@st.cache_resource
def setup():
    model = SentenceTransformer("all-MiniLM-L6-v2")

    client = chromadb.Client()

    collection = client.get_or_create_collection(
        name="documents",
        metadata={"hnsw:space": "cosine"}
    )

    documents = [
        "Football is a popular team sport.",
        "Cats and dogs are common pets.",
        "Python is a programming language.",
        "Artificial intelligence can understand text.",
        "Strong passwords help protect online accounts.",
        "Two-factor authentication improves security.",
        "Vector databases store numerical embeddings.",
        "Swimming is a good physical exercise.",
        "Machine learning helps computers learn from data.",
        "Cybersecurity protects computer systems."
    ]

    embeddings = model.encode(documents).tolist()

    collection.upsert(
        ids=[str(i) for i in range(len(documents))],
        documents=documents,
        embeddings=embeddings
    )

    return model, collection

st.title("AI Semantic Search Engine")
st.caption("A18 - AI Embeddings and Vector Databases")
st.write("Developed by Elshan Ustayev")

model, collection = setup()

st.success("Vector database is ready!")

query = st.text_input("Enter your search query:")

if st.button("Search"):
    if query.strip():
        query_vector = model.encode([query]).tolist()

        results = collection.query(
            query_embeddings=query_vector,
            n_results=3
        )

        st.subheader("Search Results")

        for i, document in enumerate(results["documents"][0]):
            distance = results["distances"][0][i]
            similarity = 1 - distance

            st.markdown(f"### Result {i + 1}")
            st.write(document)
            st.write(f"Cosine similarity: {similarity:.4f}")
            st.divider()

        with st.expander("Show query embedding"):
            st.write("Vector dimensions:", len(query_vector[0]))
            st.write(query_vector[0])
    else:
        st.warning("Please enter a search query.")

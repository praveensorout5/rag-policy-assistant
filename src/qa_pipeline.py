import logging
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain_community.retrievers import BM25Retriever, EnsembleRetriever
from src.prompts import improved_prompt


# Configure logging
logging.basicConfig(filename="rag_log.txt", level=logging.INFO)

def build_hybrid_retriever(chunks, vectorstore):
    """Combine BM25 keyword retriever with semantic vector retriever."""
    bm25 = BM25Retriever.from_documents(chunks)
    bm25.k = 3
    vector_retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    hybrid = EnsembleRetriever(
        retrievers=[bm25, vector_retriever],
        weights=[0.5, 0.5]
    )
    return hybrid

def build_qa_chain(chunks, vectorstore):
    """Build QA chain with hybrid retriever and JSON-enforced prompt."""
    llm = ChatOpenAI(model="gpt-4", temperature=0)

    retriever = build_hybrid_retriever(chunks, vectorstore)

    # JSON-enforced prompt
    json_prompt = """
    You are a company policy assistant.
    Answer ONLY from the retrieved context.
    Output must be valid JSON with keys:
    {
      "answer": "...",
      "supporting_details": ["...", "..."],
      "citation": "..."
    }
    If no information is found, output:
    {
      "answer": "No relevant policy information found",
      "supporting_details": [],
      "citation": null
    }
    """

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": json_prompt}
    )
    return qa_chain

def ask_question(qa_chain, query):
    """Ask a question and log the query + answer."""
    answer = qa_chain.run(query)
    logging.info(f"Q: {query}\nA: {answer}\n")
    return answer

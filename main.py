print(">>> main.py started, waiting for input...")

from src.data_loader import load_documents, chunk_documents
from src.vector_store import build_vector_store
from src.qa_pipeline import build_qa_chain, ask_question
from src.evaluation import evaluate



def main():
    docs = load_documents("data")
    if not docs:
        print("⚠️ No policy documents found in the 'data/' folder.")
        return

    chunks = chunk_documents(docs)
    vectorstore = build_vector_store(chunks)
    qa_chain = build_qa_chain(chunks, vectorstore)

    print("Policy Assistant Ready!")
    mode = input("Type 'eval' to run evaluation or 'chat' to ask questions: ")

    if mode.lower() == "eval":
        results = evaluate(qa_chain)
        print("\n--- Evaluation Results ---")
        for q, res in results.items():
            print(f"Q: {q}\nA: {res['answer']}\nScore: {res['score']}\n")
    else:
        while True:
            query = input("Ask a question (or type 'exit'): ")
            if query.lower() == "exit":
                break
            answer = ask_question(qa_chain, query)
            print("\n--- Answer ---\n", answer)


if __name__ == "__main__":
    main()

import time

from retriever import retrieve_documents
from prompt import MASTER_SYSTEM_PROMPT
from llm import ask_llm
from config import TOP_K_RESULTS


def ask_question(question):

    total_start = time.time()

    retrieval_start = time.time()

    results = retrieve_documents(
        question,
        top_k=TOP_K_RESULTS
    )

    retrieval_time = round(time.time() - retrieval_start, 2)

    documents = results["documents"][0]

    context = "\n\n".join(documents)

    llm_start = time.time()

    answer = ask_llm(
        MASTER_SYSTEM_PROMPT,
        context,
        question
    )

    llm_time = round(time.time() - llm_start, 2)

    total_time = round(time.time() - total_start, 2)

    source = documents[0][:120] + "..." if documents else "Knowledge Base"

    return {
        "answer": answer,
        "source": source,
        "retrieved_context": documents,
        "retrieval_time": retrieval_time,
        "llm_time": llm_time,
        "response_time": total_time
    }
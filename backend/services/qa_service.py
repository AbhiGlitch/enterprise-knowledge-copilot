
from backend.services.llm_service import model
from backend.services.retrieval_service import search_documents


def get_answer(question):
    results = search_documents(question)

    context_parts = []

    for index, doc in enumerate(results):
        context_parts.append(
            f"""
            SOURCE {index + 1}
            File: {doc.metadata["source"]}
            Page: {doc.metadata.get("page_label", "N/A")}
            Content: {doc.page_content}
            """
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
    Answer the question using only the context below.

    If the answer is not available, say:
    "I could not find this information in the provided documents."

    At the end, list only the SOURCE numbers that directly
    support your answer.

    Use this format:
    Answer: your answer
    Relevant Sources: 1, 2

    Context:
    {context}

    Question:
    {question}
    """

    response = model.invoke(prompt)
    output = response.content[0]["text"]

    answer = output
    relevant_sources = []

    if "Relevant Sources:" in output:

        answer = output.split("Relevant Sources:")[0].replace(
            "Answer:", ""
        ).strip()

        source_text = output.split("Relevant Sources:")[1]

        source_numbers = [
            item.strip()
            for item in source_text.split(",")
        ]

        for index, doc in enumerate(results):

            if str(index + 1) in source_numbers:

                source = {
                    "source": doc.metadata["source"],
                    "page": doc.metadata.get("page_label", "N/A")
                }

                if source not in relevant_sources:
                    relevant_sources.append(source)

    return {
        "answer": answer,
        "sources": relevant_sources
    }

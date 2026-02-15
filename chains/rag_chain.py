from langchain_core.runnables import (
    RunnableParallel, RunnablePassthrough, RunnableLambda
)
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from config import LLM_MODEL
from utils.formatting import format_docs
from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()

def build_rag_chain(retriever):

    prompt = PromptTemplate(
        template="""
        
        You are a helpful assistant.
        Answer ONLY from the provided transcript context.
        If the context is insufficient, just say you don't know.

        {context}
        Question: {question}
        """,
        input_variables=["context", "question"]
    )

    llm = ChatGoogleGenerativeAI(model=LLM_MODEL, temperature=0.15)

    parallel_chain = RunnableParallel({
        "context": retriever | RunnableLambda(format_docs),
        "question": RunnablePassthrough()
    })

    return parallel_chain | prompt | llm | parser


import json
import re
from pathlib import Path
import os
import streamlit as st
import networkx as nx

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# --------------------------------------------------
# Configuration
# --------------------------------------------------

load_dotenv()

VECTORSTORE_DIR = "vectorstore/faiss_index"
GRAPH_FILE = Path("knowledge_graph/agriculture_graph.json")

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "gpt-4o-mini"


# --------------------------------------------------
# Load Vector Database
# --------------------------------------------------

@st.cache_resource
def load_vectorstore():

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    vectorstore = FAISS.load_local(
        VECTORSTORE_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore


# --------------------------------------------------
# Load Knowledge Graph
# --------------------------------------------------

@st.cache_resource
def load_knowledge_graph():

    if not GRAPH_FILE.exists():
        raise FileNotFoundError(
            f"Knowledge Graph not found: {GRAPH_FILE}"
        )

    with open(GRAPH_FILE, "r", encoding="utf-8") as file:
        graph_data = json.load(file)

    graph = nx.node_link_graph(graph_data)

    return graph


# --------------------------------------------------
# Knowledge Graph Retrieval
# --------------------------------------------------

def retrieve_from_graph(question, graph):

    question_lower = question.lower()

    matched_nodes = []

    for node, attributes in graph.nodes(data=True):

        node_name = str(node).lower()

        # Match full entity name
        if node_name in question_lower:
            matched_nodes.append(node)
            continue

        # Match abbreviations inside parentheses
        abbreviations = re.findall(
            r"\((.*?)\)",
            node_name
        )

        if any(
            abbreviation.strip() in question_lower
            for abbreviation in abbreviations
        ):
            matched_nodes.append(node)

    graph_results = []

    for node in matched_nodes:

        graph_results.append(f"Entity: {node}")

        # Outgoing relationships
        for neighbor in graph.successors(node):

            relationship = graph[node][neighbor].get(
                "relationship",
                "related_to"
            )

            graph_results.append(
                f"{node} --{relationship}--> {neighbor}"
            )

        # Incoming relationships
        for neighbor in graph.predecessors(node):

            relationship = graph[neighbor][node].get(
                "relationship",
                "related_to"
            )

            graph_results.append(
                f"{neighbor} --{relationship}--> {node}"
            )

    return "\n".join(graph_results)


# --------------------------------------------------
# Vector Retrieval
# --------------------------------------------------

def retrieve_from_vectorstore(question, vectorstore):

    documents = vectorstore.similarity_search(
        question,
        k=4
    )

    context = []

    for index, document in enumerate(documents):

        context.append(
            f"Source {index + 1}:\n"
            f"{document.page_content}"
        )

    return documents, "\n\n".join(context)


# --------------------------------------------------
# Generate Answer using OpenAI
# --------------------------------------------------

def generate_answer(
    question,
    vector_context,
    graph_context
):

    llm = ChatOpenAI(
        model=LLM_MODEL,
        temperature=0.2
    )

    prompt = f"""
You are an agricultural schemes assistant.

Answer the user's question using the provided information.

Rules:
1. Use the supplied context as your primary source.
2. Do not invent scheme details, eligibility or benefits.
3. If the information is unavailable, clearly say so.
4. Give simple and clear answers.
5. Use bullet points when appropriate.
6. Distinguish Tamil Nadu schemes from Central Government schemes.

VECTOR DATABASE CONTEXT:
{vector_context}

KNOWLEDGE GRAPH CONTEXT:
{graph_context}

USER QUESTION:
{question}

ANSWER:
"""

    response = llm.invoke(prompt)

    return response.content


# --------------------------------------------------
# Streamlit Application
# --------------------------------------------------

st.set_page_config(
    page_title="Tamil Nadu Agriculture Schemes Chatbot",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 Agricultural Schemes Chatbot")

st.write(
    "Ask questions about Tamil Nadu and Central "
    "Government agricultural schemes."
)


# Sidebar settings
st.sidebar.header("Retrieval Settings")

use_vector = st.sidebar.checkbox(
    "Enable Vector Search",
    value=True
)

use_graph = st.sidebar.checkbox(
    "Enable Knowledge Graph",
    value=True
)

show_sources = st.sidebar.checkbox(
    "Show Retrieved Sources",
    value=True
)


# Check API key
if not os.getenv("OPENAI_API_KEY"):
    st.error(
        "OPENAI_API_KEY is missing. "
        "Please configure it in your .env file."
    )
    st.stop()

# Load resources
try:
    vectorstore = load_vectorstore()
    graph = load_knowledge_graph()

except Exception as error:
    st.error(f"Error loading resources: {error}")
    st.stop()


# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
question = st.chat_input(
    "Ask something about agricultural schemes..."
)


if question:

    if not use_vector and not use_graph:
        st.warning(
            "Please enable at least one retrieval method."
        )
        st.stop()

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching agricultural schemes..."):

            try:

                vector_context = ""
                graph_context = ""
                retrieved_documents = []

                # Vector retrieval
                if use_vector:

                    retrieved_documents, vector_context = (
                        retrieve_from_vectorstore(
                            question,
                            vectorstore
                        )
                    )

                # Knowledge Graph retrieval
                if use_graph:

                    graph_context = retrieve_from_graph(
                        question,
                        graph
                    )

                # Generate response
                answer = generate_answer(
                    question,
                    vector_context,
                    graph_context
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                # Display retrieved sources
                if show_sources:

                    with st.expander("View Retrieved Sources"):

                        if retrieved_documents:

                            st.subheader("Vector Search Results")

                            for index, document in enumerate(
                                retrieved_documents
                            ):

                                st.markdown(
                                    f"**Source {index + 1}**"
                                )

                                st.write(
                                    document.page_content
                                )

                        if graph_context:

                            st.subheader("Knowledge Graph Results")

                            st.code(graph_context)

                        if not retrieved_documents and not graph_context:
                            st.info(
                                "No matching context was retrieved."
                            )

            except Exception as error:

                st.error(f"Error generating response: {error}")

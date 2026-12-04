import streamlit as st
from ingestion.indexer import ingest_website
from rag.chain import answer_question
from rag.retriever import build_retriever
from utils.config import get_embeddings, get_llm, get_vectorstore


## this is the tab title and icon for the Streamlit app, and it sets the layout to "wide".
st.set_page_config(page_title="Web Knowledge Assistant", page_icon="🌐", layout="wide")
## this is the main title and caption for the Streamlit app, which describes its purpose as a tool for indexing public webpages and asking questions grounded in their content.
st.title("🌐 Web Knowledge Assistant")
st.caption("Index public webpages and ask questions grounded in their content.")

## this is the streamlit cache decorator that caches the results of the load_embeddings,
#  load_vectorstore, and load_llm functions
#  to improve performance by avoiding repeated loading of embeddings, vectorstore, and language model (LLM) resources.

@st.cache_resource
def load_embeddings():
    return get_embeddings()

@st.cache_resource
def load_vectorstore():
    return get_vectorstore(load_embeddings())

@st.cache_resource
def load_llm():
    return get_llm()

vectorstore = load_vectorstore()


## this is the sidebar section of the Streamlit app, which allows users to input website URLs for ingestion and indexing.
with st.sidebar:
    st.header("Knowledge base")
    urls_text = st.text_area(
        "Website URLs (one per line)",
        placeholder="https://example.com/article",
        height=130,
    )
    if st.button("Ingest website(s)", type="primary", use_container_width=True):
        urls = [u.strip() for u in urls_text.splitlines() if u.strip()]
        if not urls:
            st.warning("Enter at least one URL.")
        else:
            ## progress bar and success counter for the ingestion process, which iterates over the provided URLs, 
            # attempts to ingest each one, and updates the progress bar and success count accordingly.
            progress = st.progress(0)
            successful = 0
            for i, url in enumerate(urls):
                try:
                    result = ingest_website(url, vectorstore)
                    successful += 1
                    st.success(f"{url}: {result['pages']} page(s), {result['chunks']} chunk(s) indexed.")
                except Exception as exc:
                    st.error(f"Could not ingest {url}: {exc}")
                ## this is the progress bar update for the ingestion process, 
                # which calculates the progress as a fraction of the total number of URLs and updates the progress bar accordingly.
                progress.progress((i + 1) / len(urls))
            st.info(f"Finished: {successful} of {len(urls)} URL(s) indexed.")

    try:
        chunk_count = len(vectorstore.get().get("ids", []))
    except Exception:
        chunk_count = 0
    st.metric("Indexed chunks", chunk_count)
    st.caption("Persistent local database: ./chroma_db")

st.subheader("Chat with your website")
st.caption("Each question is currently handled independently; chat messages are displayed as history.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("Sources used"):
                for source in message["sources"]:
                    st.write(source)

if chunk_count == 0:
    st.info("Ingest at least one website from the sidebar to begin.")
else:
    question = st.chat_input("Ask a question about your indexed websites...")
    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            with st.spinner("Retrieving relevant content and generating an answer..."):
                try:
                    answer, sources = answer_question(
                        question, build_retriever(vectorstore, k=4), load_llm()
                    )
                    st.markdown(answer)
                    if sources:
                        with st.expander("Sources used"):
                            for source in sources:
                                st.write(source)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer, "sources": sources}
                    )
                except Exception as exc:
                    message = f"Sorry, something went wrong: {exc}"
                    st.error(message)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": message}
                    )

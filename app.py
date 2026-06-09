import streamlit as st


from loaders import load_pdfs
from splitter import split_documents
from embeddings_store import create_vectorstore
from qa_chain import build_qa_chain
from employee_data import get_employee_data


st.set_page_config(
    page_title="Personalized Leave Policy Assistant",
    layout="wide"
)


@st.cache_resource
def load_chain():
    docs = load_pdfs([
        "data/leave.pdf"
    ])

    split_docs = split_documents(docs)
    vectorstore = create_vectorstore(split_docs)
    qa_chain = build_qa_chain(vectorstore)

    return qa_chain


st.title("Personalized Leave Policy Assistant")

st.sidebar.header("Employee Login")

employee_id = st.sidebar.text_input("Enter Employee ID")

if not employee_id:
    st.info("Please enter your Employee ID from the sidebar.")
    st.stop()

employee_data = get_employee_data(employee_id)

if employee_data is None:
    st.error("Employee data not found. Please check Employee ID.")
    st.stop()

st.sidebar.success("Employee Found")

st.sidebar.write("Name:", employee_data["name"])
st.sidebar.write("Employee ID:", employee_data["employee_id"])
st.sidebar.write("Band:", employee_data["grade"])
st.sidebar.write("PL Taken:", employee_data["PL_taken"])
st.sidebar.write("CL Taken:", employee_data["CL_taken"])
st.sidebar.write("SL Taken:", employee_data["SL_taken"])

qa_chain = load_chain()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

query = st.chat_input("Ask your leave question...")

if query:
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.write(query)

    full_query = f"""
Employee Data:
Employee ID: {employee_data["employee_id"]}
Name: {employee_data["name"]}
Band: {employee_data["grade"]}
PL Taken: {employee_data["PL_taken"]}
CL Taken: {employee_data["CL_taken"]}
SL Taken: {employee_data["SL_taken"]}

User Question:
{query}
"""

    with st.chat_message("assistant"):
        with st.spinner("Generating answer..."):
            response = qa_chain.invoke({"query": full_query})
            answer = response["result"].replace("**", "")

            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
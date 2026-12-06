"""A simple Streamlit interface for the grounded text checker."""

import streamlit as st

from grounded import check_answer


st.set_page_config(page_title="Grounded or not", page_icon="🔎")
st.title("Grounded or not")
st.write("Compare an answer with a reference and review each sentence-like claim.")

reference = st.text_area("Reference text", height=180)
answer = st.text_area("Answer", height=180)

if st.button("Check answer", type="primary"):
    if not answer.strip():
        st.info("Enter an answer to check.")
    else:
        results = check_answer(reference, answer)
        st.subheader("Claim results")
        for number, result in enumerate(results, start=1):
            with st.container(border=True):
                st.caption(f"Claim {number}")
                st.write(result["claim"])
                st.write(f"**Label:** {result['label']}")

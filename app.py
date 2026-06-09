import warnings

# Suppress noisy Transformers deprecation warnings
warnings.filterwarnings(
    "ignore",
    message=".*Accessing `__path__`.*"
)

import streamlit as st
from openmed import analyze_text

st.set_page_config(
    page_title="OpenMed Demo",
    page_icon="🏥",
    layout="wide"
)


@st.cache_data(show_spinner=False)
def run_disease_model(text: str):
    return analyze_text(
        text,
        model_name="disease_detection_superclinical",
        group_entities=True,
    )


@st.cache_data(show_spinner=False)
def run_pharma_model(text: str):
    return analyze_text(
        text,
        model_name="pharma_detection_superclinical",
        group_entities=True,
    )


st.title("OpenMed Clinical Entity Extraction")

st.markdown(
    """
    Paste a clinical note below and click **Analyze**.
    """
)

sample_text = """
Patient: John Doe, 65-year-old male

Chief Complaint:
Chest pain and shortness of breath

History:
Patient presents with acute onset chest pain radiating to left arm,
associated with shortness of breath and diaphoresis.

Past Medical History:
Type 2 diabetes mellitus diagnosed 2015,
Hypertension diagnosed 2010

Current Medications:
Metformin 1000mg BID,
Lisinopril 10mg daily,
Atorvastatin 40mg HS
"""

clinical_text = st.text_area(
    "Clinical Text",
    value=sample_text,
    height=300
)

if st.button("Analyze"):

    with st.spinner("Running disease model..."):
        disease_result = run_disease_model(clinical_text)

    with st.spinner("Running pharmaceutical model..."):
        pharma_result = run_pharma_model(clinical_text)

    st.success("Analysis complete")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Disease Entities")

        if disease_result.entities:

            disease_table = [
                {
                    "Entity": entity.text,
                    "Type": entity.label,
                }
                for entity in disease_result.entities
            ]

            st.dataframe(
                disease_table,
                use_container_width=True,
                hide_index=True,
            )

        else:
            st.info("No disease entities found.")

    with col2:

        st.subheader("Medication Entities")

        if pharma_result.entities:

            pharma_table = [
                {
                    "Entity": entity.text,
                    "Type": entity.label,
                }
                for entity in pharma_result.entities
            ]

            st.dataframe(
                pharma_table,
                use_container_width=True,
                hide_index=True,
            )

        else:
            st.info("No medication entities found.")
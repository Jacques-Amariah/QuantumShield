import streamlit as st
import pandas as pd

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="QuantumShield",
    page_icon="🔐",
    layout="wide"
)

# ==========================================
# DATA
# ==========================================

algorithms = {
    "RSA": {
        "Type": "Classical",
        "Quantum Safe": "No",
        "Usage": "HTTPS, VPN",
        "Risk Score": 95
    },

    "ECC": {
        "Type": "Classical",
        "Quantum Safe": "No",
        "Usage": "SSL/TLS",
        "Risk Score": 85
    },

    "Kyber": {
        "Type": "Post-Quantum",
        "Quantum Safe": "Yes",
        "Usage": "Key Exchange",
        "Risk Score": 10
    },

    "Dilithium": {
        "Type": "Post-Quantum",
        "Quantum Safe": "Yes",
        "Usage": "Digital Signatures",
        "Risk Score": 15
    }
}

# ==========================================
# HEADER
# ==========================================

st.title("🔐 QuantumShield")

st.markdown("""
### Post-Quantum Cryptography Readiness Dashboard

QuantumShield helps organizations assess their readiness for
migration from traditional cryptographic algorithms to
Post-Quantum Cryptography (PQC).
""")

# ==========================================
# DASHBOARD METRICS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Classical Algorithms", "2")

with col2:
    st.metric("PQC Algorithms", "2")

with col3:
    st.metric("Migration Goal", "100%")

# ==========================================
# SIDEBAR
# ==========================================

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Learn PQC",
        "Compare Algorithms",
        "Migration Advisor",
        "Readiness Score"
    ]
)

# ==========================================
# LEARN PQC
# ==========================================

if menu == "Learn PQC":

    st.header("📚 Learn Post-Quantum Cryptography")

    st.info("""
Current public key cryptography algorithms such as RSA and ECC
may become vulnerable to large-scale quantum computers.

Post-Quantum Cryptography introduces new algorithms designed
to resist attacks from both classical and quantum computers.

NIST-selected algorithms include:

• CRYSTALS-Kyber (Key Exchange)

• CRYSTALS-Dilithium (Digital Signatures)
""")

    df = pd.DataFrame(algorithms).T

    st.dataframe(
        df,
        use_container_width=True
    )

# ==========================================
# COMPARE ALGORITHMS
# ==========================================

elif menu == "Compare Algorithms":

    st.header("⚖️ Compare Cryptographic Algorithms")

    algo1 = st.selectbox(
        "First Algorithm",
        list(algorithms.keys())
    )

    algo2 = st.selectbox(
        "Second Algorithm",
        list(algorithms.keys()),
        index=1
    )

    comparison = pd.DataFrame(
        [algorithms[algo1],
         algorithms[algo2]],
        index=[algo1, algo2]
    )

    st.dataframe(
        comparison,
        use_container_width=True
    )

# ==========================================
# MIGRATION ADVISOR
# ==========================================

elif menu == "Migration Advisor":

    st.header("🚀 Migration Advisor")

    current_algorithm = st.selectbox(
        "Current Algorithm",
        list(algorithms.keys())
    )

    if st.button("Analyze Risk"):

        if algorithms[current_algorithm]["Quantum Safe"] == "No":

            st.error(
                f"{current_algorithm} is not quantum safe."
            )

            st.write(
                "Recommended Migration Strategy:"
            )

            st.success(
                "Kyber → Quantum-Safe Key Exchange"
            )

            st.success(
                "Dilithium → Quantum-Safe Signatures"
            )

            st.warning(
                "Migration should be planned before practical quantum computers become available."
            )

        else:

            st.success(
                f"{current_algorithm} is already quantum safe."
            )

# ==========================================
# READINESS SCORE
# ==========================================

elif menu == "Readiness Score":

    st.header("📊 PQC Readiness Assessment")

    algorithm = st.selectbox(
        "Select Algorithm",
        list(algorithms.keys())
    )

    readiness_score = (
        100 -
        algorithms[algorithm]["Risk Score"]
    )

    st.metric(
        "PQC Readiness Score",
        f"{readiness_score}/100"
    )

    if readiness_score < 30:
        st.error("High Quantum Risk")

    elif readiness_score < 70:
        st.warning("Moderate Quantum Risk")

    else:
        st.success("Quantum Ready")

    st.subheader("Risk Visualization")

    chart_data = pd.DataFrame({
        "Algorithm": [
            "RSA",
            "ECC",
            "Kyber",
            "Dilithium"
        ],

        "Risk Score": [
            95,
            85,
            10,
            15
        ]
    })

    st.bar_chart(
        chart_data.set_index("Algorithm")
    )

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")
st.caption(
    "QuantumShield | Educational Post-Quantum Cryptography Dashboard"
)
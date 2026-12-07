from sklearn.tree import DecisionTreeClassifier
import streamlit as st

st.sidebar.title("GeneGuard AI")

page = st.sidebar.radio(
"Choose Module",
[
"DNA Analysis",
"AI Prediction",
"About Project"
]
)
st.title("🧬 GeneGuard AI")
X = [
[1],
[2],
[3],
[5],
[7],
[8],
[10]
]

y = [
"Low",
"Low",
"Low",
"Medium",
"Medium",
"High",
"High"
]

model = DecisionTreeClassifier()
model.fit(X, y)
dna = st.text_input("Enter DNA Sequence")

if st.button("Analyze DNA"):
 st.write("Length:", len(dna))
 st.write("A:", dna.count("A"))
 st.write("T:", dna.count("T"))
 st.write("C:", dna.count("C"))
 st.write("G:", dna.count("G"))

 st.header("🤖 AI Disease Risk Predictor")

mutation_count = st.number_input(
"Enter Mutation Count",
min_value=0,
step=1
)
length = st.number_input(
"Enter DNA Length",
min_value=1,
value=100
)
if st.button("Predict Risk"):

    prediction = model.predict(
        [[mutation_count]]
    )

    st.success(
        f"Disease Risk: {prediction[0]}"
    )
if st.button("Calculate Mutation Percentage"):

   percentage = (mutation_count / length) * 100

   st.info(
        f"Mutation Percentage: {percentage:.2f}%"
)
st.image("risk_graph.png")
st.markdown("---")

st.header("About GeneGuard AI")

st.write("""
GeneGuard AI is a Bioinformatics and AI project.

Features:
✅ DNA Statistics
✅ Mutation Detection
✅ Disease Risk Prediction
✅ Mutation Percentage Calculator

Built Using:
• Python
• Biopython
• Scikit-Learn
• Streamlit
""")
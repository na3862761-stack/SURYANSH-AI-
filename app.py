import streamlit as st
import ast
import operator
from datetime import datetime

st.set_page_config(
    page_title="SURYANSH AI",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #071426;
    color: #eafaff;
}
h1, h2, h3, p, label {
    color: #eafaff !important;
}
.stChatMessage {
    background: #10243b;
    border: 1px solid #00d9ff;
    border-radius: 14px;
}
.stButton button {
    background: #00c9ed;
    color: #061426;
    border-radius: 12px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 SURYANSH AI")
st.caption("Your Personal AI Assistant")
st.markdown("---")

KNOWLEDGE = {
    "hello": "Hello! Welcome to SURYANSH AI. How can I help you?",
    "hi": "Hi there! What would you like to know?",
    "who are you": "I am SURYANSH AI, your personal assistant.",
    "what is ai": "AI stands for Artificial Intelligence. It enables computers to perform tasks that normally require human intelligence.",
    "who made you": "I was created as a project by SURYANSH ANAND.",
    "motivate me": "Believe in your ideas, work consistently, and never stop learning!",
    "tell me a joke": "Why did the computer go to the doctor? Because it had a virus!",
    "what is python": "Python is a popular programming language used in AI, automation, websites and software.",
    "thank you": "You're welcome! Keep learning and exploring!"
}

def calculate(expression):
    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            return operations[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = evaluate(node.operand)
            return value if isinstance(node.op, ast.UAdd) else -value
        raise ValueError("Unsupported calculation")

    tree = ast.parse(expression, mode="eval")
    return evaluate(tree.body)

def answer_question(question):
    q = question.lower().strip()

    if q in KNOWLEDGE:
        return KNOWLEDGE[q]

    try:
        result = calculate(q)
        return f"The answer is: {result}"
    except Exception:
        pass

    if "time" in q:
        return "Current time: " + datetime.now().strftime("%I:%M %p")

    if "date" in q:
        return "Today's date: " + datetime.now().strftime("%d %B %Y")

    return (
        "That's an interesting question! I don't have that information "
        "in my current knowledge base yet. Try asking me something else."
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask SURYANSH AI anything..."):
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    response = answer_question(prompt)

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

st.markdown("---")
st.caption("© 2026 SURYANSH AI | Created by SURYANSH ANAND")

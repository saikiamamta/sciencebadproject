import streamlit as st
from learniq.tutor import Tutor
from learniq.data import TOPICS

st.set_page_config(page_title="LearnIQ Class 8 Science Tutor", layout="wide")

st.title("LearnIQ Class 8 Science Tutor")

if "progress" not in st.session_state:
    st.session_state.progress = {
        "topic": None,
        "concept": None,
        "step": 1,
        "answers": {},
        "score": 0,
        "message": "",
    }

student_name = st.text_input("Student name", value=st.session_state.get("student_name", ""))
if student_name:
    st.session_state["student_name"] = student_name

if not student_name:
    st.warning("Enter student name to start the lesson.")
    st.stop()

topic_options = list(TOPICS.keys())
selected_topic = st.selectbox("Choose topic", topic_options, index=topic_options.index(st.session_state.progress.get("topic")) if st.session_state.progress.get("topic") in topic_options else 0)

concept_options = list(TOPICS[selected_topic]["concepts"].keys())
selected_concept = st.selectbox("Choose concept", concept_options, index=concept_options.index(st.session_state.progress.get("concept")) if st.session_state.progress.get("concept") in concept_options else 0)

st.session_state.progress.update({"topic": selected_topic, "concept": selected_concept})

tutor = Tutor()
question = tutor.ask_concept_question(selected_topic, selected_concept)
notes = TOPICS[selected_topic]["concepts"][selected_concept].get("notes", "")

st.markdown(f"### Step {st.session_state.progress['step']}: {['Pre-check', 'Own words', 'Real-life example', 'Quick teaching', 'Reflection', 'Summary'][st.session_state.progress['step']-1]} ")
if st.session_state.progress["step"] == 1:
    st.write(f"**Question:** {question}")
    answer = st.text_area("Answer this question:")
elif st.session_state.progress["step"] == 2:
    st.write("Explain the concept in 2-3 sentences:")
    answer = st.text_area("Your explanation:")
elif st.session_state.progress["step"] == 3:
    st.write("Give a real-life example for this concept:")
    answer = st.text_area("Real-life example:")
elif st.session_state.progress["step"] == 4:
    st.write("How would you teach this concept to a classmate in one minute?")
    answer = st.text_area("Your teaching script:")
elif st.session_state.progress["step"] == 5:
    st.write("What part is still unclear for you?")
    answer = st.text_area("Unclear points:")
elif st.session_state.progress["step"] == 6:
    st.write("Review concept notes:")
    st.info(notes)
    answer = ""

if st.session_state.progress["step"] < 6:
    if st.button("Submit step"):
        is_correct = tutor.evaluate_answer(selected_topic, selected_concept, answer)
        st.session_state.progress["answers"][f"step_{st.session_state.progress['step']}"] = {
            "value": answer,
            "correct": is_correct,
        }
        if is_correct:
            st.success("Good! You included key ideas.")
            st.session_state.progress["score"] += 1
        else:
            st.warning("Try again with some keywords from the concept.")
        st.session_state.progress["step"] += 1

        # Streamlit reruns automatically when a button is pressed, so no explicit rerun call is needed.
else:
    st.success("All steps complete — final summary:")
    st.write(f"**Topic:** {selected_topic}")
    st.write(f"**Concept:** {selected_concept}")
    st.write(f"**Score:** {st.session_state.progress['score']} / 5")
    learned = "Learned" if st.session_state.progress["score"] >= 3 else "Needs practice"
    st.write(f"**Status:** {learned}")
    st.write("#### Detailed answers")
    for k, v in st.session_state.progress["answers"].items():
        st.write(f"{k}: {v['value']} (Correct: {v['correct']})")

st.sidebar.header("Concept notes")
st.sidebar.write(notes)

if st.sidebar.button("Reset session"):
    st.session_state.progress = {
        "topic": None,
        "concept": None,
        "step": 1,
        "answers": {},
        "score": 0,
        "message": "",
    }
    # Streamlit reruns automatically after button click.

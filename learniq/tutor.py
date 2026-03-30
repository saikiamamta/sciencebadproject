from dataclasses import dataclass, field
from typing import Dict, List

from learniq.data import TOPICS

@dataclass
class StudentProgress:
    name: str
    current_topic: str = ""
    current_concept: str = ""
    attempts: int = 0
    correctly_answered: bool = False
    learned: List[str] = field(default_factory=list)
    needs_practice: List[str] = field(default_factory=list)


class Tutor:
    def __init__(self, data: Dict = TOPICS):
        self.data = data

    def list_topics(self) -> List[str]:
        return list(self.data.keys())

    def get_topic_details(self, topic_key: str) -> Dict:
        return self.data.get(topic_key, {})

    def ask_concept_question(self, topic_key: str, concept_key: str) -> str:
        topic = self.get_topic_details(topic_key)
        concept = topic.get("concepts", {}).get(concept_key, {})
        return concept.get("question", "")

    def evaluate_answer(self, topic_key: str, concept_key: str, student_answer: str) -> bool:
        topic = self.get_topic_details(topic_key)
        concept = topic.get("concepts", {}).get(concept_key, {})
        keywords = concept.get("answer_keywords", [])
        student_text = student_answer.lower()
        hits = sum(1 for kw in keywords if kw.lower() in student_text)
        required = max(1, len(keywords) // 2)
        return hits >= required

    def run_tutor_session(self, student_name: str):
        progress = StudentProgress(name=student_name)
        print(f"\nHello {student_name}! Welcome to LearnIQ Class 8 Science Tutor.\n")

        print("Available concepts:")
        for section_key, section in self.data.items():
            print(f"- {section_key}: {section['title']}")

        topic_choice = input("\nChoose a topic key (e.g., matter): ").strip().lower()
        if topic_choice not in self.data:
            print("Topic not found, defaulting to 'matter'.")
            topic_choice = "matter"

        progress.current_topic = topic_choice
        topic_details = self.get_topic_details(topic_choice)

        print(f"\nTopic selected: {topic_choice} - {topic_details['title']}\n")
        concept_choice = input("Enter one concept key from topic (e.g., states_of_matter): ").strip().lower()
        concept_list = list(topic_details.get("concepts", {}).keys())

        if concept_choice not in concept_list:
            print("Invalid concept, selecting first available.")
            concept_choice = concept_list[0] if concept_list else ""

        progress.current_concept = concept_choice

        for step in range(1, 7):
            if step == 1:
                print("\nStep 1: Check prior knowledge (pre-question)")
                question = self.ask_concept_question(topic_choice, concept_choice)
                print(f"Question: {question}")
                answer = input("Your answer: ")
                is_correct = self.evaluate_answer(topic_choice, concept_choice, answer)
                progress.attempts += 1
                progress.correctly_answered = is_correct

                if is_correct:
                    print("Great! You got the key ideas right. We will extend further.")
                else:
                    print("Not quite yet, that is OK. Let’s revisit key points and move step by step.")

            elif step == 2:
                print("\nStep 2: Explain the concept in your own words.")
                if progress.correctly_answered:
                    print("You already have a good start. Please explain again in 2-3 simple sentences.")
                else:
                    print("This is your chance to rephrase and learn:")
                answer = input("Your explanation: ")
                is_correct = self.evaluate_answer(topic_choice, concept_choice, answer)
                if is_correct:
                    print("Nice improvement!")
                else:
                    print("Try to include the main terms from the concept notes.")

            elif step == 3:
                print("\nStep 3: Mini-quiz to test depth")
                followup = "What real-life example can show this concept?"
                print(followup)
                answer = input("Your example: ")
                if len(answer.strip()) < 8:
                    print("Keep adding detail. One sentence is fine.")
                else:
                    print("Good context-based understanding!")

            elif step == 4:
                print("\nStep 4: Demonstrate with a short scenario")
                print("Imagine you’re explaining this to a classmate in 1 minute.")
                _ = input("Write your mini explanation: ")
                print("Well done, teaching is a strong learning method.")

            elif step == 5:
                print("\nStep 5: Reflection and next question")
                _ = input("What part is still unclear? ")
                print("Great self-assessment.")

            elif step == 6:
                print("\nStep 6: Score and categorize progress")
                if progress.correctly_answered:
                    progress.learned.append(concept_choice)
                    print("✅ Concept moved to 'learned'.")
                else:
                    progress.needs_practice.append(concept_choice)
                    print("⚠️ Concept moved to 'needs practice'.")

        print("\nSession summary:")
        print(f"Topic: {progress.current_topic}, Concept: {progress.current_concept}")
        print(f"Learned: {progress.learned}")
        print(f"Needs practice: {progress.needs_practice}")
        print("Thank you for learning with LearnIQ!")

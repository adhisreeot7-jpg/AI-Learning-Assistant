from backend.app.services.groq_service import GroqService


class LearningService:
    def __init__(self):
        self.groq_service = GroqService()

    def explain_topic(self, topic: str) -> str:
        prompt = f"""
        Explain the topic "{topic}" in simple student-friendly language.
        Include an easy example if possible.
        """
        return self.groq_service.generate_response(prompt)

    def generate_notes(self, topic: str) -> str:
        prompt = f"""
        Create concise study notes for the topic "{topic}".
        Use headings and bullet points.
        """
        return self.groq_service.generate_response(prompt)

    def generate_summary(self, topic: str) -> str:
        prompt = f"""
        Write a short summary of the topic "{topic}" in 5-7 lines.
        """
        return self.groq_service.generate_response(prompt)

    def generate_quiz(self, topic: str) -> str:
        prompt = f"""
        Create 10 multiple-choice questions for the topic "{topic}".
        Each question should have 4 options.
        Clearly mention the correct answer after each question.
        """
        return self.groq_service.generate_response(prompt)

    def generate_keypoints(self, topic: str) -> str:
        prompt = f"""
        List the most important key points for quick revision of "{topic}".
        Keep the points short and clear.
        """
        return self.groq_service.generate_response(prompt)

    def answer_question(self, topic: str, question: str) -> str:
        prompt = f"""
        The student is studying "{topic}".
        Answer this follow-up question clearly:

        Question: {question}
        """
        return self.groq_service.generate_response(prompt)
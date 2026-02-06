import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

class EducationalAgents:
    def __init__(self):
        try:
            with open("curriculum.json", "r") as f:
                self.curriculum = json.load(f)
        except FileNotFoundError:
            self.curriculum = {}

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env file.")
            
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash',
            generation_config={"response_mime_type": "application/json"}
        )

    def get_grade_context(self, grade):
        return self.curriculum.get(str(grade), {})

    def generator_agent(self, grade: int, topic: str, feedback: str = None):
        rules = self.get_grade_context(grade)
        
        base_prompt = f"""
        You are an expert teacher for Grade {grade}.
        Context:
        - Max Depth: {rules.get('max_depth', 'General')}
        - Forbidden/Advanced Topics: {', '.join(rules.get('forbidden_topics', []))}
        
        Topic: "{topic}"
        """

        instructions = f"""
        INSTRUCTIONS:
        1. If "{topic}" is too advanced (e.g., Trigonometry for Grade 4), you must SIMPLIFY it to a basic conceptual level (use analogies).
        2. Do NOT refuse the topic. Just adapt the difficulty.
        3. Output strictly valid JSON.
        """

        if feedback:
            instructions += f"\nFIX PREVIOUS ISSUES: {feedback}"

        schema = """
        Output strictly in this JSON format:
        {
            "explanation": "2-3 paragraphs of lesson content",
            "mcqs": [
                {
                    "question": "Question text",
                    "options": ["A) ...", "B) ...", "C) ...", "D) ..."],
                    "answer": "Correct Option"
                }
            ]
        }
        """
        
        try:
            response = self.model.generate_content(base_prompt + instructions + schema)
            return json.loads(response.text)
        except Exception as e:
            return {"explanation": f"Error: {str(e)}", "mcqs": []}

    def reviewer_agent(self, content: dict, grade: int):
        rules = self.get_grade_context(grade)
        
        prompt = f"""
        Review this content for Grade {grade}.
        
        Content:
        {json.dumps(content)}
        
        Reference Rules (Internal Use Only):
        - Max Depth: {rules.get('max_depth')}
        - Forbidden concepts: {', '.join(rules.get('forbidden_topics', []))}
        
        TASK:
        Evaluate the content. If it fails, provide clear, simple feedback for a student/teacher.
        
        STRICT FEEDBACK RULES:
        - Do NOT mention "forbidden list" or "JSON rules".
        - BAD FEEDBACK: "Topic 'Calculus' found in forbidden_topics list."
        - GOOD FEEDBACK: "This explanation uses complex math formulas which are too hard for a Grade {grade} student."
        
        Output JSON:
        {{
            "status": "pass" OR "fail",
            "feedback": ["Clear reason 1", "Clear reason 2"]
        }}
        """
        
        try:
            response = self.model.generate_content(prompt)
            return json.loads(response.text)
        except Exception as e:
            return {"status": "error", "feedback": [str(e)]}
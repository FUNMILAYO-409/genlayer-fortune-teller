# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *
import json

class FortuneTeller(gl.Contract):
    last_question: str
    last_answer: str
    last_reason: str

    def __init__(self):
        self.last_question = "No question yet."
        self.last_answer = "..."
        self.last_reason = "The crystal ball is still asleep."

    @gl.public.write
    def ask_fortune(self, question: str) -> None:
        answer_prompt = f"""
        A visitor asks a mystical fortune teller: "{question}"
        Reply with ONLY one single word: Yes, No, Maybe, or Later.
        No punctuation, no extra words, nothing else.
        """

        def get_answer():
            res = gl.nondet.exec_prompt(answer_prompt)
            return res.strip()

        answer = gl.eq_principle.strict_eq(get_answer)

        reason_prompt = f"""
        You are a mystical fortune teller. A visitor asked: "{question}"
        Your answer was: "{answer}"
        Write one short, playful, mystical sentence (max 20 words) explaining why.
        Reply with ONLY the sentence, nothing else.
        """

        def get_reason():
            return gl.nondet.exec_prompt(reason_prompt).strip()

        reason = gl.eq_principle.prompt_comparative(
            get_reason,
            principle="Both responses give a short, playful, mystical-sounding reason for a fortune, even if worded differently."
        )

        self.last_question = question
        self.last_answer = answer
        self.last_reason = reason

    @gl.public.view
    def get_last_question(self) -> str:
        return self.last_question

    @gl.public.view
    def get_last_answer(self) -> str:
        return self.last_answer

    @gl.public.view
    def get_last_reason(self) -> str:
        return self.last_reason

import os
import json
from langchain.prompts import PromptTemplate
from langchain.output_parsers import PydanticOutputParser
from models import QuizOutput

def get_prompt_and_parser():
    output_parser = PydanticOutputParser(pydantic_object=QuizOutput)
    format_instructions = output_parser.get_format_instructions()
    prompt = PromptTemplate(
        input_variables=['article_text', 'url', 'title'],
        template=(
            'You are an assistant that reads a Wikipedia article and outputs a structured quiz and summary.\n\n'
            'Article title: {title}\n'
            'Article URL: {url}\n\n'
            'Article text:\n'
            '{article_text}\n\n'
            'INSTRUCTIONS:\n'
            '1) Produce a JSON strictly matching the schema described in the format instructions.\n'
            f'2) {format_instructions}\n\n'
            'The quiz should contain 5-10 questions, each with exactly 4 options. Provide the correct answer as the exact option text. Do not hallucinate new facts; if something is not in the article, mark as "not found in article" briefly. Return only valid JSON.'
        )
    )
    return prompt, output_parser

def generate_quiz_via_llm(article_text: str, url: str, title: str):
    """Replace the LLM initialization below with your LangChain + Gemini setup.
    Example placeholder included; adapt according to your langchain-google-genai version."""
    prompt, output_parser = get_prompt_and_parser()
    prompt_text = prompt.format(article_text=article_text, url=url, title=title)

    # --------- IMPORTANT: Replace this block with your exact LLM initialization ---------
    # Example (may need adjustments to match your langchain-google-genai API):
    # from langchain_google_genai import GoogleGenAI
    # llm = GoogleGenAI(api_key=os.getenv('GEMINI_API_KEY'), model='gemini-2.5-flash', temperature=0)
    # result = llm.generate([{'role': 'user', 'content': prompt_text}])
    # result_text = result.generations[0][0].text
    # -------------------------------------------------------------------------------------

    raise NotImplementedError(
        'Please implement generate_quiz_via_llm: initialize your Gemini/LangChain LLM client here and return a dict matching QuizOutput.'
    )

    # parsed = output_parser.parse(result_text)
    # return parsed.dict()

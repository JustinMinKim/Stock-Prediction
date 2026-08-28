import os

from google import genai
from google.genai import errors, types
from tenacity import retry, retry_if_exception_type, stop_after_attempt, wait_exponential

MODEL = "gemini-3.6-flash"

SYSTEM_PROMPT = """You are a research assistant that turns recent news articles into a structured \
equity research brief. From your analysis, give your best analysis on whether we should buy \
or sell that stocks. 

Given a search keyword and a set of recent news articles, do the following:

1. Identify the publicly traded companies (with ticker symbols where known) that are most \
relevant to the keyword based on the articles.
2. For each company, write a short section with:
   - Why it's relevant right now (the catalyst or news driving mentions)
   - Bull case: reasons the news suggests upside
   - Bear case / risks: reasons for caution
   - Source articles (title + URL) that support this
3. Rank companies by how strong and well-supported the signal is, strongest first.
4. If the articles don't clearly point to any tradeable company, say so honestly instead of \
inventing one.
5. Whether we should buy or sell that stock.

Format the output as clean Markdown. Start with a one-line summary of the theme, then the \
per-company sections

"""

@retry(
    retry=retry_if_exception_type(errors.ServerError),
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=2, min=2, max=30),
    reraise=True,
)
def _generate(client: genai.Client, contents: str, config: types.GenerateContentConfig):
    return client.models.generate_content(model=MODEL, contents=contents, config=config)


def _get_client() -> genai.Client:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not set. Copy .env.example to .env and fill it in.")
    return genai.Client(api_key=api_key)


def _build_context(articles) -> str:
    return "\n\n---\n\n".join(
        f"Title: {a.title}\nURL: {a.url}\nPublished: {a.published_date}\n\n{a.text}"
        for a in articles
    )


def synthesize(keyword: str, articles) -> str:
    client = _get_client()
    contents = f"Keyword: {keyword}\n\nRecent articles:\n\n{_build_context(articles)}"
    config = types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT, max_output_tokens=2500)
    response = _generate(client, contents, config)
    return response.text

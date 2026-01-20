from typing import List, Dict, Any

from .pdf_utils import load_pdf_text, chunk_text
from .ollama_client import OllamaLLM
from .prompts import ANALYSIS_PROMPT_TEMPLATE, MERGE_PROMPT_TEMPLATE


def load_and_chunk_node(state: Dict[str, Any]) -> Dict[str, Any]:
    pdf_path = state["pdf_path"]
    max_chars = state.get("max_chars", 6000)

    full_text = load_pdf_text(pdf_path)
    chunks = chunk_text(full_text, max_chars=max_chars)

    return {
        **state,
        "chunks": chunks,
    }


def analyze_chunk_node(state: Dict[str, Any]) -> Dict[str, Any]:
    llm: OllamaLLM = state["llm"]
    chunk: str = state["chunk"]

    prompt = ANALYSIS_PROMPT_TEMPLATE.format(chunk=chunk)
    analysis = llm.generate(prompt)

    return {
        "analysis": analysis,
    }


def merge_analyses_node(state: Dict[str, Any]) -> Dict[str, Any]:
    llm: OllamaLLM = state["llm"]
    analyses: List[str] = state["analyses"]

    all_analyses = "\n\n--- CHUNK ANALYSIS SEPARATOR ---\n\n".join(analyses)
    prompt = MERGE_PROMPT_TEMPLATE.format(all_analyses=all_analyses)
    final_report = llm.generate(prompt)

    return {
        **state,
        "final_report": final_report,
    }

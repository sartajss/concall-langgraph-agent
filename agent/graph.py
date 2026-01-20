from typing import Dict, Any, List

from langgraph.graph import StateGraph, END
from langgraph.graph.state import CompiledStateGraph

from .ollama_client import OllamaLLM
from .nodes import load_and_chunk_node, analyze_chunk_node, merge_analyses_node


def build_concall_graph() -> CompiledStateGraph:
    class GraphState(dict):
        pass

    graph = StateGraph(GraphState)

    graph.add_node("load_and_chunk", load_and_chunk_node)
    graph.add_node("analyze_chunk", analyze_chunk_node)
    graph.add_node("merge_analyses", merge_analyses_node)

    graph.set_entry_point("load_and_chunk")
    graph.add_edge("load_and_chunk", "analyze_chunk")
    graph.add_edge("analyze_chunk", "merge_analyses")
    graph.add_edge("merge_analyses", END)

    return graph.compile()


def run_concall_graph(pdf_path: str, model: str = "gemma:2b") -> str:
    llm = OllamaLLM(model=model)
    graph = build_concall_graph()

    # 1. Load + chunk
    initial_state: Dict[str, Any] = {
        "pdf_path": pdf_path,
        "llm": llm,
        "max_chars": 6000,
    }

    state_after_load = graph.invoke(
        initial_state,
        start_at="load_and_chunk",
        end_at="analyze_chunk",
    )

    chunks: List[str] = state_after_load["chunks"]

    # 2. Parallel map over chunks
    map_inputs = [{"llm": llm, "chunk": c} for c in chunks]
    map_results = graph.map("analyze_chunk", map_inputs)
    analyses = [r["analysis"] for r in map_results]

    # 3. Merge
    merge_state: Dict[str, Any] = {
        "llm": llm,
        "analyses": analyses,
    }
    final_state = graph.invoke(merge_state, start_at="merge_analyses")

    return final_state["final_report"]

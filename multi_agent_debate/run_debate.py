from langgraph.graph import StateGraph, END
from multi_agent_debate.nodes.state import DebateState
from multi_agent_debate.nodes.user_input_node import user_input_node
from multi_agent_debate.nodes.agent_node import agent_node
from multi_agent_debate.nodes.memory_node import memory_node
from multi_agent_debate.nodes.judge_node import judge_node


def build_graph():
    graph = StateGraph(DebateState)

    graph.add_node("input", user_input_node)
    graph.add_node("agent", agent_node)
    graph.add_node("memory", memory_node)
    graph.add_node("judge", judge_node)

    graph.set_entry_point("input")

    graph.add_edge("input", "agent")
    graph.add_edge("agent", "memory")

    # Loop until round > 8
    def should_continue(state):
        if state["round"] > 8:
            return "judge"
        return "agent"

    graph.add_conditional_edges(
        "memory",
        should_continue,
        {
            "agent": "agent",
            "judge": "judge"
        }
    )

    graph.add_edge("judge", END)

    return graph.compile()


if __name__ == "__main__":
    topic = input("Enter topic for debate: ").strip()
    app = build_graph()

    final_state = app.invoke({"topic": topic})

    print("\n[Judge] Summary:")
    print(final_state["verdict"]["summary"])
    print(f"\n[Judge] Winner: {final_state['verdict']['winner']}")
    print(f"Reason: {final_state['verdict']['reason']}")


def generate_dag_diagram(output_dir="."):
    """Generate a simple Graphviz diagram (PNG and SVG) for the debate DAG."""
    try:
        from graphviz import Digraph
        import os

        os.makedirs(output_dir, exist_ok=True)
        dot = Digraph("debate_dag")
        dot.attr(rankdir="LR")

        dot.node("input", "input")
        dot.node("agent", "agent")
        dot.node("memory", "memory")
        dot.node("judge", "judge")

        dot.edge("input", "agent")
        dot.edge("agent", "memory")
        dot.edge("memory", "agent", label="round <= 8")
        dot.edge("memory", "judge", label="round > 8")
        dot.edge("judge", "END")

        png_path = os.path.join(output_dir, "debate_dag.png")
        svg_path = os.path.join(output_dir, "debate_dag.svg")

        dot.format = "png"
        dot.render(filename=os.path.join(output_dir, "debate_dag"), cleanup=True)

        # Also write svg
        dot.format = "svg"
        dot.render(filename=os.path.join(output_dir, "debate_dag"), cleanup=True)

        return png_path, svg_path
    except Exception:
        return None, None
    

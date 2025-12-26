def judge_node(state):
    topic = state["topic"].lower()

    if any(word in topic for word in ["risk", "safety", "regulation"]):
        winner = "Agent A"
        reason = "Agent A focused on risk and safety."
    else:
        winner = "Agent B"
        reason = "Agent B focused on innovation."

    summary = " | ".join(
        [f"{t['agent']} spoke in round {t['round']}" for t in state["turns"]]
    )

    state["verdict"] = {
        "summary": summary,
        "winner": winner,
        "reason": reason
    }

    # Also persist verdict to logs
    try:
        import os, json
        from datetime import datetime
        base_dir = os.path.dirname(os.path.dirname(__file__))
        log_dir = os.path.join(base_dir, "logs")
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, "debate_verdict.log")
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps({
                "timestamp": datetime.now().isoformat(),
                "verdict": state["verdict"]
            }) + "\n")
    except Exception:
        pass

    return state

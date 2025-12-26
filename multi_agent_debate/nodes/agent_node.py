def agent_node(state):
    import os
    import json
    from datetime import datetime

    round_no = state["round"]
    agent = "Agent A" if round_no % 2 == 1 else "Agent B"

    text = f"{agent} argument for round {round_no}"

    if text in state["used_arguments"]:
        raise Exception(f"Repeated argument detected: {text}")

    state["used_arguments"].add(text)

    turn = {
        "round": round_no,
        "agent": agent,
        "text": text
    }

    # Append to turns
    state["turns"].append(turn)

    # Print round-by-round output for CLI
    print(f"[Round {round_no}] {agent}: {text}")

    # Log to file in project logs directory
    try:
        base_dir = os.path.dirname(os.path.dirname(__file__))
        log_dir = os.path.join(base_dir, "logs")
        os.makedirs(log_dir, exist_ok=True)
        log_file = os.path.join(log_dir, f"debate_rounds.log")
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps({"timestamp": datetime.now().isoformat(), **turn}) + "\n")
    except Exception:
        # Logging must not break execution
        pass

    return state

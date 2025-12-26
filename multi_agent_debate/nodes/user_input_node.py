def user_input_node(state):
    topic = state.get("topic")
    if not topic or len(topic) < 5:
        raise ValueError("Invalid debate topic")

    return {
        "topic": topic,
        "round": 1,
        "turns": [],
        "used_arguments": set(),
        "verdict": {}
    }

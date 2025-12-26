import unittest
from multi_agent_debate.nodes.user_input_node import user_input_node
from multi_agent_debate.nodes.agent_node import agent_node
from multi_agent_debate.nodes.memory_node import memory_node
from multi_agent_debate.nodes.judge_node import judge_node
from multi_agent_debate.run_debate import build_graph

class TestNodes(unittest.TestCase):
    def test_user_input_node_valid(self):
        state = {"topic": "Should AI be regulated?"}
        out = user_input_node(state)
        self.assertEqual(out["topic"], state["topic"])
        self.assertEqual(out["round"], 1)
        self.assertEqual(out["turns"], [])

    def test_user_input_node_invalid(self):
        state = {"topic": "hey"}
        with self.assertRaises(ValueError):
            user_input_node(state)

    def test_agent_adds_turn(self):
        state = {"topic": "Test topic", "round": 1, "turns": [], "used_arguments": set(), "verdict": {}}
        new_state = agent_node(state)
        self.assertEqual(len(new_state["turns"]), 1)
        self.assertIn("Agent A", new_state["turns"][0]["agent"])

    def test_full_graph_runs_8_rounds(self):
        app = build_graph()
        final = app.invoke({"topic": "water pollution"})
        self.assertIn("verdict", final)
        self.assertEqual(len(final["turns"]), 8)


if __name__ == "__main__":
    unittest.main()

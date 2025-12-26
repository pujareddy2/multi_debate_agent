from typing import List, Dict, Any
from typing_extensions import TypedDict


class DebateState(TypedDict):
    topic: str
    round: int
    turns: List[Dict[str, Any]]
    used_arguments: set
    verdict: Dict[str, Any]

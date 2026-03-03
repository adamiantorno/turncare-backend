from dataclasses import dataclass


@dataclass
class NodeChange:
    node: int
    change: str
    timestamp: str


@dataclass
class NodeStates:
    node_1: bool
    node_2: bool
    node_3: bool
    node_4: bool
    node_5: bool
    node_6: bool
    node_7: bool
    node_8: bool
    node_9: bool
    node_10: bool
    node_11: bool
    node_12: bool
    node_13: bool
    node_14: bool
    node_15: bool
    node_16: bool


@dataclass
class NodePressures:
    node_1: float
    node_2: float
    node_3: float
    node_4: float
    node_5: float
    node_6: float
    node_7: float
    node_8: float
    node_9: float
    node_10: float
    node_11: float
    node_12: float
    node_13: float
    node_14: float
    node_15: float
    node_16: float

# edge/edge_node.py

from dataclasses import dataclass
from typing import Literal, Dict


Decision = Literal["local", "cloud"]


@dataclass
class EdgeConfig:
    max_safe_temperature: float = 30.0
    max_safe_cpu_load: float = 0.7
    latency_local_ms: float = 10.0
    latency_cloud_ms: float = 80.0
    energy_local_cost: float = 1.0
    energy_cloud_cost: float = 0.5  # cloud offload can save device energy


class EdgeNode:
    """
    Simulated edge node that decides whether to process
    data locally or offload to the cloud based on a score.
    """

    def __init__(self, config: EdgeConfig | None = None):
        self.config = config or EdgeConfig()

    def decide(self, sample: Dict) -> Decision:
        """
        Very simple 'intelligent' rule:
        - If both temperature and load are low → process locally
        - If either is high → offload to cloud
        """
        temp = sample["temperature"]
        load = sample["cpu_load"]

        temp_score = temp / (self.config.max_safe_temperature + 5.0)
        load_score = load / self.config.max_safe_cpu_load

        combined_score = 0.5 * temp_score + 0.5 * load_score

        return "local" if combined_score < 1.0 else "cloud"

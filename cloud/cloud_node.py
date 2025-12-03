# cloud/cloud_node.py

from typing import Dict
from dataclasses import dataclass


@dataclass
class CloudConfig:
    extra_processing_latency_ms: float = 50.0
    smoothing_factor: float = 0.9  # pretend we do a better filter


class CloudNode:
    """
    Simulated cloud service. In a real system this would be a remote
    server (HTTP or MQTT subscriber); here we model behaviour + cost.
    """

    def __init__(self, config: CloudConfig | None = None):
        self.config = config or CloudConfig()

    def process(self, sample: Dict) -> Dict:
        # 'Heavier' processing: we "improve" the signal by smoothing
        filtered_temp = (
            self.config.smoothing_factor * sample["temperature"]
            + (1 - self.config.smoothing_factor) * 25.0  # reference baseline
        )

        result = dict(sample)
        result["filtered_temperature"] = filtered_temp
        result["processing_quality"] = "high"
        return result

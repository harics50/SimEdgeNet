# simulation/run_experiment.py

import csv
from pathlib import Path
from typing import Dict, List

import pandas as pd

from simulation.sensor_simulation import generate_sensor_data
from edge.edge_node import EdgeNode, EdgeConfig
from cloud.cloud_node import CloudNode, CloudConfig


def simulate_strategy(
    samples: List[Dict],
    strategy: str,
    edge: EdgeNode,
    cloud: CloudNode,
) -> pd.DataFrame:
    records = []

    for s in samples:
        sample_dict = {
            "timestamp": s.timestamp,
            "device_id": s.device_id,
            "temperature": s.temperature,
            "cpu_load": s.cpu_load,
        }

        if strategy == "all_local":
            decision = "local"
        elif strategy == "all_cloud":
            decision = "cloud"
        elif strategy == "hybrid":
            decision = edge.decide(sample_dict)
        else:
            raise ValueError(f"Unknown strategy: {strategy}")

        if decision == "local":
            latency = edge.config.latency_local_ms
            energy = edge.config.energy_local_cost
            processing_quality = "low"
        else:
            latency = edge.config.latency_cloud_ms + cloud.config.extra_processing_latency_ms
            energy = edge.config.energy_cloud_cost
            processing_quality = "high"

        records.append(
            {
                **sample_dict,
                "strategy": strategy,
                "decision": decision,
                "latency_ms": latency,
                "energy_cost_unit": energy,
                "processing_quality": processing_quality,
            }
        )

    return pd.DataFrame(records)


def main():
    # 1. Generate or load data
    samples = generate_sensor_data(num_devices=5, num_samples=200)

    # 2. Init components
    edge = EdgeNode(EdgeConfig())
    cloud = CloudNode(CloudConfig())

    # 3. Run strategies
    df_all_local = simulate_strategy(samples, "all_local", edge, cloud)
    df_all_cloud = simulate_strategy(samples, "all_cloud", edge, cloud)
    df_hybrid = simulate_strategy(samples, "hybrid", edge, cloud)

    df = pd.concat([df_all_local, df_all_cloud, df_hybrid], ignore_index=True)

    # 4. Save results
    out_path = Path("data/experiment_results.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)

    # 5. Simple summary
    summary = (
        df.groupby("strategy")[["latency_ms", "energy_cost_unit"]]
        .mean()
        .rename(columns={"latency_ms": "avg_latency_ms", "energy_cost_unit": "avg_energy"})
    )

    print("==== Strategy Comparison ====")
    print(summary)

    # 6. Optionally plot
    try:
        import matplotlib.pyplot as plt

        summary.plot(kind="bar")
        plt.title("Average Latency and Energy by Strategy")
        plt.ylabel("Value")
        plt.tight_layout()
        plt.savefig("data/strategy_comparison.png")
        print("Saved plot to data/strategy_comparison.png")
    except ImportError:
        print("matplotlib not installed, skipping plots")


if __name__ == "__main__":
    main()

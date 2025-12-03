# simulation/sensor_simulation.py

import random
from dataclasses import dataclass, asdict
from typing import List


@dataclass
class SensorSample:
    timestamp: int
    device_id: int
    temperature: float  # Celsius
    cpu_load: float     # 0.0–1.0


def generate_sensor_data(
    num_devices: int = 5,
    num_samples: int = 100
) -> List[SensorSample]:
    samples = []
    t = 0
    for _ in range(num_samples):
        for device in range(num_devices):
            # Simple pattern: some devices run hotter/heavier than others
            base_temp = 24 + device * 2
            base_load = 0.3 + device * 0.1

            temp = random.gauss(base_temp, 2.0)
            load = min(max(random.gauss(base_load, 0.1), 0.0), 1.0)

            samples.append(
                SensorSample(
                    timestamp=t,
                    device_id=device,
                    temperature=temp,
                    cpu_load=load
                )
            )
        t += 1
    return samples


if __name__ == "__main__":
    data = generate_sensor_data()
    # Example: write to CSV
    import csv
    from pathlib import Path

    out_path = Path("data/raw_samples.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["timestamp", "device_id", "temperature", "cpu_load"]
        )
        writer.writeheader()
        for sample in data:
            writer.writerow(asdict(sample))

    print(f"Wrote {len(data)} samples to {out_path}")

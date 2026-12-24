
from enum import Enum

class TrafficLight(Enum):
    RED = "Rot"
    RED_YELLOW = "Rot-Gelb"
    GREEN = "Grün"
    YELLOW = "Gelb"

DURATIONS = {
    TrafficLight.RED: 10,
    TrafficLight.RED_YELLOW: 2,
    TrafficLight.GREEN: 8,
    TrafficLight.YELLOW: 3,
}

def next_phase(current):
    phases = list(TrafficLight)
    index = phases.index(current)
    return phases[(index + 1) % len(phases)]

if __name__ == "__main__":
    phase = TrafficLight.RED

    for _ in range(4):
        print(f"{phase.value}: {DURATIONS[phase]} Sekunden")
        phase = next_phase(phase)
import random

class UAVMonitor:

    def detect_ambulance(self):
        
        ambulance_present = random.choice([True, False])

        if ambulance_present:
            road = random.choice(
                ["North", "South", "East", "West"]
            )

            return road

        return None
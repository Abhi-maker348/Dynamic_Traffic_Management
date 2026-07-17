import random

class TrafficEnvironment:

    def __init__(self):
        self.roads = {
            "North": random.randint(5, 20),
            "South": random.randint(5, 20),
            "East": random.randint(5, 20),
            "West": random.randint(5, 20)
        }

    def display_traffic(self):
        print("\nCurrent Traffic Density:")

        for road, vehicles in self.roads.items():
            print(f"{road}: {vehicles} vehicles")

    def update_traffic(self, green_road):
        
        self.roads[green_road] = max(
            0,
            self.roads[green_road] - 5
        )
        
        for road in self.roads:
            if road!=green_road:
                self.roads[road]+=random.randint(0,2)
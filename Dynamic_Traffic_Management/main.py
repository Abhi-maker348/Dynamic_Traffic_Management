import pandas as pd
from traffic_environment import TrafficEnvironment
from uav_monitor import UAVMonitor
from ai_controller import AIController

traffic = TrafficEnvironment()
uav = UAVMonitor()
ai = AIController()
results=[]
for cycle in range(1, 11):

    print("\n" + "="*40)
    print(f"Cycle {cycle}")
    print("="*40)

    traffic.display_traffic()
   
    ambulance_road = uav.detect_ambulance()

    if ambulance_road:
        print(f"\n🚑 Ambulance Detected on {ambulance_road} Road")
    else:
        print("\nNo Ambulance Detected")

    green_signal = ai.choose_signal(
        traffic.roads,
        ambulance_road
    )
    results.append({
    "Cycle": cycle,
    "North": traffic.roads["North"],
    "South": traffic.roads["South"],
    "East": traffic.roads["East"],
    "West": traffic.roads["West"],
    "GreenSignal": green_signal,
    "Ambulance": "Yes" if ambulance_road else "No"
})

    print(f"\n🚦 Green Signal Assigned To: {green_signal}")

    traffic.update_traffic(green_signal)

    print("\nTraffic After Signal Change:")
    traffic.display_traffic()
    df = pd.DataFrame(results)

df.to_csv(
    "results/simulation_results.csv",
    index=False
)

print("\nResults saved successfully!")
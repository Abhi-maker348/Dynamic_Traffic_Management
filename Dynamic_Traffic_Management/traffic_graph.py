import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/simulation_results.csv")

plt.plot(df["Cycle"], df["North"], label="North")
plt.plot(df["Cycle"], df["South"], label="South")
plt.plot(df["Cycle"], df["East"], label="East")
plt.plot(df["Cycle"], df["West"], label="West")

plt.xlabel("Cycle")
plt.ylabel("Vehicles")
plt.title("Traffic Density Analysis")
plt.legend()

plt.savefig("results/traffic_graph.png")

print("Graph saved successfully!")
plt.show()
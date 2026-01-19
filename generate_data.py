import pandas as pd
import numpy as np

np.random.seed(42)
rows = 10000
data = []

for i in range(rows):
    attack = np.random.choice([0, 1], p=[0.7, 0.3])
    data.append([
        f"D{np.random.randint(1,200)}",
        np.random.randint(300,600) if attack==0 else np.random.randint(900,1600),
        np.random.randint(0,2) if attack==0 else np.random.randint(2,8),
        np.random.randint(25,55) if attack==0 else np.random.randint(75,100),
        np.random.randint(80,180) if attack==0 else np.random.randint(350,800),
        attack
    ])

df = pd.DataFrame(data, columns=[
    "device_id","packet_size","failed_logins",
    "cpu_usage","network_traffic","attack"
])

df.to_csv("data/iiot_data.csv", index=False)
print("Dataset generated successfully")

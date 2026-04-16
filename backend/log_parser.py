import pandas as pd

def parse_logs(file_path):
    data = []

    with open(file_path, "r") as file:
        for line in file:
            parts = line.strip().split(" - ")

            ip = parts[0]
            action = parts[1]
            time = parts[2]

            hour = int(time.split(":")[0])
            failed = 1 if "failed" in action else 0

            data.append([ip, failed, hour])

    df = pd.DataFrame(data, columns=["ip", "failed", "hour"])

    # Count failures per IP
    df["fail_count"] = df.groupby("ip")["failed"].transform("sum")

    return df
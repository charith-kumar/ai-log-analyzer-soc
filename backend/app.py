import time
import threading
import win32evtlog
import pandas as pd
from flask import Flask, jsonify
from model import train_model

app = Flask(__name__)

# ---- Global storage ----
alert_history = []   # stores past alerts
alerts_data = []     # latest alerts
last_event_record = 0

# ---- Real-time Windows Log Monitoring ----
def monitor_logs():
    global alerts_data, last_event_record, alert_history

    while True:
        log_type = "Security"
        server = "localhost"

        hand = win32evtlog.OpenEventLog(server, log_type)

        flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ

        events = win32evtlog.ReadEventLog(hand, flags, 0)

        new_data = []

        for event in events:
            record_id = event.RecordNumber

            if record_id <= last_event_record:
                continue

            event_id = event.EventID & 0xFFFF

            if event_id == 4625:  # Failed login
                new_data.append({
                    "ip": "unknown",
                    "failed": 1,
                    "hour": event.TimeGenerated.hour
                })

            elif event_id == 4624:  # Success login
                new_data.append({
                    "ip": "unknown",
                    "failed": 0,
                    "hour": event.TimeGenerated.hour
                })

        # Update last processed record
        if events:
            last_event_record = events[0].RecordNumber

        # Process only new logs
        if new_data:
            df = pd.DataFrame(new_data)

            # ---- Add fail_count for ML ----
            df["fail_count"] = df.groupby("ip")["failed"].transform("sum")

            result = train_model(df)

            # ---- Attack classification ----
            def classify_attack(row):
                if row["failed"] == 1:
                    return "Failed Login Attempt"
                elif row["hour"] < 5:
                    return "Suspicious Time Activity"
                elif row["anomaly"] == -1:
                    return "Anomalous Behavior"
                else:
                    return "Normal"

            # ---- Severity mapping ----
            def assign_severity(row):
                if row["attack_type"] == "Failed Login Attempt":
                    return "High"
                elif row["attack_type"] == "Suspicious Time Activity":
                    return "Medium"
                elif row["attack_type"] == "Anomalous Behavior":
                    return "Low"
                else:
                    return "Info"

            # Apply classification
            result["attack_type"] = result.apply(classify_attack, axis=1)
            result["severity"] = result.apply(assign_severity, axis=1)

            # ---- Filter alerts ----
            alerts = result[result["severity"] != "Info"]

            new_alerts = alerts.to_dict(orient="records")

            # ---- Update current alerts ----
            alerts_data = new_alerts

            # ---- Store history ----
            alert_history.extend(new_alerts)

            # Limit history size (last 200 alerts)
            alert_history[:] = alert_history[-200:]

            print("✅ NEW Alerts found:", len(alerts_data))
        else:
            print("⏳ No new events")

        time.sleep(5)


# ---- API: latest alerts ----
@app.route("/analyze", methods=["GET"])
def analyze_logs():
    return jsonify(alerts_data)


# ---- API: alert history ----
@app.route("/history", methods=["GET"])
def get_history():
    return jsonify(alert_history)


# ---- Start thread ----
def start_monitor():
    thread = threading.Thread(target=monitor_logs)
    thread.daemon = True
    thread.start()


if __name__ == "__main__":
    start_monitor()
    app.run(debug=True)
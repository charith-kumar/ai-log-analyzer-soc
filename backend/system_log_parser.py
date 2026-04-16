import win32evtlog

def read_windows_logs():
    log_type = "Security"
    server = "localhost"

    hand = win32evtlog.OpenEventLog(server, log_type)

    flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ

    events = win32evtlog.ReadEventLog(hand, flags, 0)

    data = []

    for event in events[:50]:   # increase range
        event_id = event.EventID & 0xFFFF   # ✅ FIXED

        # 4625 = failed login
        if event_id == 4625:
            data.append({
                "ip": "unknown",
                "failed": 1,
                "hour": 2
            })

        # 4624 = successful login
        elif event_id == 4624:
            data.append({
                "ip": "unknown",
                "failed": 0,
                "hour": 10
            })

    # ✅ print inside function
    print("Logs fetched:", len(data))

    return data
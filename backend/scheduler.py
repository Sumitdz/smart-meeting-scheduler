import re
from collections import defaultdict

def detect_meeting_intent(chats):
    keywords = ["schedule", "meeting", "when", "time", "available", "free"]
    return any(any(word in c["message"].lower() for word in keywords) for c in chats)

def detect_availability(chats):
    availability = defaultdict(list)
    time_pattern = re.compile(r'\b(?:[1-9]|1[0-2]):[0-5][0-9] ?[ap]m\b|\b(?:[1-9]|1[0-2]) ?[ap]m\b', re.IGNORECASE)

    for chat in chats:
        matches = time_pattern.findall(chat["message"])
        if matches:
            for match in matches:
                cleaned = match.strip().lower().replace(" ", "")
                availability[chat["name"]].append(cleaned)

    return dict(availability)

def propose_meeting_time(availability):
    all_times = []
    for times in availability.values():
        all_times.extend(times)

    common = {}
    for t in all_times:
        common[t] = common.get(t, 0) + 1

    #Propose the time with most votes
    if not common:
        return None
    sorted_times = sorted(common.items(), key=lambda x: x[1], reverse=True)
    return sorted_times[0][0]

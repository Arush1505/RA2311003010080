import requests
from datetime import datetime
import heapq
from dotenv import load_dotenv
import os


load_dotenv()

ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

API_URL = "http://20.207.122.201/evaluation-service/notifications"



HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json"
}


WEIGHTS = {
    "Placement": 3,
    "Result": 2,
    "Event": 1
}




def parse_timestamp(ts: str):
    return datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")


def get_priority_tuple(notification):
    """
    Higher tuple = higher priority
    (weight, timestamp)
    """
    weight = WEIGHTS.get(notification.get("Type"), 0)
    timestamp = parse_timestamp(notification.get("Timestamp"))
    return (weight, timestamp)




def fetch_notifications():
    response = requests.get(API_URL, headers=HEADERS)

    if response.status_code != 200:
        raise Exception(f"API Error: {response.status_code} - {response.text}")

    data = response.json()
    return data.get("notifications", [])


def get_top_k_notifications(k=10):
    notifications = fetch_notifications()

    min_heap = []

    for notif in notifications:
        priority = get_priority_tuple(notif)

        item = (priority, notif)

        if len(min_heap) < k:
            heapq.heappush(min_heap, item)
        else:
            
            if item > min_heap[0]:
                heapq.heappushpop(min_heap, item)

    
    top_notifications = sorted(min_heap, key=lambda x: x[0], reverse=True)

    return [item[1] for item in top_notifications]




if __name__ == "__main__":
    try:
        top_notifications = get_top_k_notifications(10)

        print("\n===== TOP 10 PRIORITY NOTIFICATIONS =====\n")

        for idx, notif in enumerate(top_notifications, start=1):
            print(f"Rank {idx}")
            print(f"ID        : {notif['ID']}")
            print(f"Type      : {notif['Type']}")
            print(f"Message   : {notif['Message']}")
            print(f"Timestamp : {notif['Timestamp']}")
            print("-" * 50)

    except Exception as e:
        print("Error occurred:", str(e))
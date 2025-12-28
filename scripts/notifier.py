import requests

def send_mobile_alert(message):
    # Example using a simple Pushbullet or Firebase API
    webhook_url = "https://your-backend-api.com/send-alert"
    payload = {"title": "Shelf Alert!", "body": message, "priority": "high"}
    requests.post(webhook_url, json=payload)
    print(f"Alert Sent: {message}")
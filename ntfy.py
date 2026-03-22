import requests

def send_message(message, title = None, priority = None, tags = None, click = None):

    # Add optional headers (others exist https://docs.ntfy.sh/publish/#__tabbed_1_7)
    headers={
        "Title": title,
        "Priority": priority,
        "Tags": tags,
        "Click": click
    }
    for key in headers.copy().keys():
        if headers[key] is None:
            headers.pop(key, None)

    requests.post("https://ntfy.sh/2c9566f57203e8ee39dd85f5283f34b9", 
    data=message.encode(encoding='utf-8'),headers=headers)



send_message("Good Morning!", "Taylor Message", None, "heart", "https://www.google.com/")
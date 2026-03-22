import os
from dotenv import load_dotenv
import requests

load_dotenv() # Check for .env file and load the variable(s)
NTFY_TOPIC = os.getenv("NTFY_TOPIC")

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

    requests.post(f"https://ntfy.sh/{NTFY_TOPIC}", 
    data=message.encode(encoding='utf-8'),headers=headers)



send_message("This is my NTFY test from Github Actions", "Hello World!", None, "tada", "https://github.com/kpomer/github-actions-test/actions/")
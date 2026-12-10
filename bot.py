import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler



load_dotenv()

app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

ID = "U0A8AA05GMC"

#mention 

@app.event("message")
def check_mention(event, say):
    if event.get("bot_id"):
        return

    text = event.get("text", "")
    
    if f"<@{ID}>" in text:
        say(f"MEOWWW :cat-heart: <@{event['user']}>")


if __name__ == "__main__":
    print("meowWw krish")
    SocketModeHandler(app , os.environ.get("SLACK_APP_TOKEN")).start()

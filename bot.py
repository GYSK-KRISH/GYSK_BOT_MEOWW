import os
from dotenv import load_dotenv
from concurrent.futures import thread
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler



load_dotenv()

app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

ID = ["U0A8AA05GMC","U0AS3UCTVKK","U0ANSBEJBC7"]
GREETING_WORDS = ["hi", "hello", "hey", "hii", "heyy","hiii", "helloo", "hi everyone","eloo","eloooo","elooo","hello everyone", "good morning","good afternoon", "good evening" ,"gn","gn","good night","meow", "meowww","gmmm","gmm"]
MEOW_WORDS = ["meow :cat-heart: ", "meow", "meowww", ":cat-heart: meowwww", "meow :cat-heart: meow", ":cat-heart: meow meoww", "meow meowww :cat-heart:","meoww",]
HELP_WORDS = ["help", "help me", "need help", "anyone help", "support"]


#mention 
@app.event("message")
def on_message(event, say):
    if event.get("bot_id") or event.get("subtype"):
        return 

    text = event.get("text", "")
    lcase = text.lower()
    user = event.get("user")
    thread = event.get("thread_ts") or event.get("ts")

    #ping 
    for uid in ID:
        if f"<@{uid}>" in text:
            say(
                text=f"MEOWWW :cat-heart: <@{user}>",
                thread_ts=thread
            )
            return
        
    #hello
    if any(word in lcase for word in GREETING_WORDS):
        say(
            text=f"MEOWWW :cat-heart: Hello <@{user}>! hello to hackmalayas",
            thread_ts=thread
        )
        return

    #meow
    if any(word in lcase for word in MEOW_WORDS):
        say(
            text=f"MEOWWW :cat-heart:",
            thread_ts=thread
        )
        return

    #hello
    if any(word in lcase for word in GREETING_WORDS):
        say(
            text=f"MEOWWW :cat-heart: Hello <@{user}>!",
            thread_ts=thread
        )
        return
    
    #help
    if any(word in lcase for word in HELP_WORDS):
        say(
            text=f"MEOWWW :cat-heart: <@{user}> Need help then ask in <#hackmalayas-help>! if not need any help then you can cat meowww :cat-heart: ",
            thread_ts=thread
        )
        return


if __name__ == "__main__":
    print("meowWw krish")
    SocketModeHandler(app , os.environ.get("SLACK_APP_TOKEN")).start()
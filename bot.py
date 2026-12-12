import os
import random
import re 
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler



load_dotenv()

app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

ID = ["U0A8AA05GMC","U0AS3UCTVKK","U0ANSBEJBC7"]
HELP_ID = "C0CKR2D2M6D"
GREETING_WORDS = ["hi", "hello", "hey", "hii", "heyy","hiii", "helloo", "hi everyone","eloo","eloooo","elooo","elloo","elloooo","ellooo","hello everyone"]
MEOW_WORDS = ["meow :cat-heart: ", "meow", "meowww", ":cat-heart: meowwww", "meow :cat-heart: meow", ":cat-heart: meow meoww", "meow meowww :cat-heart:","meoww", "good morning","good afternoon", "good evening" ,"gn","gnnn","gnn","good night","gmm","gmmm"]
HELP_WORDS = ["help", "help me", "need help", "anyone help", "support","how many "]
BAD_WORDS = ["wtf","fu_k","fuck","f_ck","f_u_c_k","fucking","bitch","asshole","wf"]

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
                text=f"MEOWWW :cat-heart: <@{user}> any he",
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
    if lcase.strip("!.,?") in GREETING_WORDS:
        say(
            text=f"MEOWWW :cat-heart: Hello <@{user}>!",
            thread_ts=thread
        )
        return
    
    #help
    if any(word in lcase for word in HELP_WORDS):
        say(
            text=f"MEOWWW :cat-heart: <@{user}> Need help then ask in <#{HELP_ID}> if not need any help then you can cat meowww :cat-heart: ",
            thread_ts=thread
        )
        return

    #bad
    if any(word in lcase.split() for word in BAD_WORDS):
        say(
            text=f"MEOWWW! Hey <@{user}>, don't use bad words in this channel! Be nice or the cat will be angry! :cat-gun:",
            thread_ts=thread
        )
        return


'''
# Welcome new members
@app.event("member_joined_channel")
def welcome_new_member(event, say):

    user = event.get("user")
    channel = event.get("channel")

    if not user or not channel:
        return

    say(
        text=(f"MEOWWW :cat-heart: everyone, welcome  <@{user}> to hackmalayas! :cat-heart:"
        ),
        channel=channel
    )
'''


if __name__ == "__main__":
    print("meowWw krish")
    SocketModeHandler(app , os.environ.get("SLACK_APP_TOKEN")).start()
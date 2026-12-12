'''#mention 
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
                text=f"MEOWWW :cat-heart: <@{user}> ",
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
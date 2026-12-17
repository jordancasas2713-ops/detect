import random

def gen_emoji(emoji_length):
    emojis = "😂❤️🤣😭😍🙏🥺😊🤔🔥👏👍🙄🥺🎶"
    emoji_string = ""
    
    for i in range(emoji_length):
        emoji_string += random.choice(emojis)
    
    return emoji_string
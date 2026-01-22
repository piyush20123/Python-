def emoji_convertor(words):
    words=message.split(" ")
    dict={
        ":)":"😀",
        ":(":"😟"
    }
    output=""
    for word in words:
        output+=dict.get(word,word)+" "
    return output


message=input(">")
print(emoji_convertor(message))

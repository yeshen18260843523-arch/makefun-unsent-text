"""The draft that stayed in the notes app instead of being sent."""


drafts_never_sent = {
    "hoodie": (
        "hey I know it's been three months but I still keep your hoodie "
        "by my door like you might come back for it someday."
    ),
}


def pick_the_honest_one() -> str:
    return drafts_never_sent["hoodie"]


if __name__ == "__main__":
    message_i_swallowed = pick_the_honest_one()
    if not 90 <= len(message_i_swallowed) <= 140:
        raise ValueError("the unsent text should stay between 90 and 140 characters")
    if message_i_swallowed.count(".") != 1:
        raise ValueError("one sentence means exactly one period")
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as drawer:
            drawer.write(message_i_swallowed + "\n")
    except OSError:
        pass
    print(message_i_swallowed)

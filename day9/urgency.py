# Support ticket urgency rules
message = input("Describe the problem: ").strip().lower()
count_text = input("How many people are affected? ").strip()

if not message:                       # empty text counts as False
    print("INVALID: describe the problem.")
elif not count_text.isdecimal() or int(count_text) == 0:
    print("INVALID: enter a whole number, 1 or more.")
else:
    people = int(count_text)

    if "hacked" in message or ("down" in message and people >= 2) or people >= 10:
        print("URGENT")
    elif "cannot" in message or "error" in message or "down" in message or people >= 2:
        print("NORMAL")
    else:
        print("LOW")
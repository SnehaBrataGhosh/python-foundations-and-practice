# These programs help with spam detection

comment = "Click this to make a lot of money"

if "make a lot of money" in comment or "buy now" in comment or "subscribe this" in comment or "click this" in comment:
    print("Spam detected")
else:
    print("Not spam")

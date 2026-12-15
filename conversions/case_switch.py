
def to_upper(text):

    new = text.split(" ")

    for i in range(len(new)):
        if i > 0 and i < len(new) and new[i].lower() == "(up)":
            new[i-1] = new[i-1].upper()

            new = new[:i]+new[i+1:]

    return " ".join(new)

def to_lower(text):

    new = text.split(" ")

    for i in range(len(new)):
        if i > 0 and i < len(new) and new[i] == "(low)":
            new[i-1] = new[i-1].lower()
            new = new[:i]+new[i+1:]

    return " ".join(new)


def to_upper(test):

    new = test.split(" ")

    for i in range(len(new)):
        if i > 0 and i < len(new) and new[i].lower() == "(up)":
            new[i-1] = new[i-1].upper()

            new = new[:i]+new[i+1:]

    return " ".join(new)


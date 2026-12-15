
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


def to_title(text):

    new = text.split(" ")

    for i in range(len(new)):
        if i > 0 and i < len(new) and new[i] == "(cap)":
            new[i-1] = new[i-1].title()
            new = new[:i] + new[i+1:]

    return " ".join(new)




def to_upper_nth_time(text):
    new = text.split(" ")

    for i in range(len(new)):
        if i > 0 and i < len(new) and new[i].lower() == "(up,":
            next_num = new[i+1][:-1]
            print(next_num)
            for j in range(int(next_num)):
                new[i-1-j] = new[i-1-j].upper()
            new = new[:i]+new[i+2:]

    return " ".join(new)



def to_lower_nth_time(text):

    new = text.split(" ")

    for i in range(len(new)):
        if i > 0 and i < len(new) and new[i] == "(low,":
            next_num = new[i+1][:-1]
            for j in range(int(next_num)):
                new[i-1-j] = new[i-1-j].lower()
            new = new[:i]+new[i+2:]
    return " ".join(new)

print(to_lower_nth_time("hello WORLD YEAH (low, 2)"))
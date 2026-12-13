

def hex_dec(text):

    new = text.split()

    for i in range(len(new)):
        if i < len(new) and new[i] == "(hex)":
            new[i-1] = str(int(new[i-1], 16))   
            new = new[:i] + new[i+1:]     

    return " ".join(new)

def bin_dec(text):

    new = text.split(" ")

    for i in range(len(new)):
        if i < len(new) and new[i] == "(bin)":
            new[i-1] = str(int(new[i-1], 2))
            new = new[:i] + new[i+1:]
            print(new)
    return " ".join(new)


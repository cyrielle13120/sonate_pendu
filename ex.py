import random 

def getWord():
    file = open("dictionnaire.txt", "r", encoding="utf-8")

    lines = file.readlines()

    file.close()

    n_line = random.randint(0, len(lines))

    line = lines[n_line]

    word = line.strip().split(";")[0]

    return word

print(getWord())
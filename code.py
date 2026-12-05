import termcolor
from num2words import num2words
SpecialCharacter = "|"


Correct = []
print()
while True:
    raw = input(termcolor.colored(f"Enter your format. Use {SpecialCharacter} as the number or type def for default.","blue")).lower().strip()
    if SpecialCharacter in raw:
        index = raw.find(SpecialCharacter)
        Leftside = raw[:index]
        Rightside = raw[index + 1:len(raw)]
        break
    elif raw == "def":
        Leftside = "This sentence contains "
        Rightside = " characters."
        break
    else:
        print("Use " + SpecialCharacter + " as the number.")




while True:
        RemoveSpace = input(termcolor.colored("Do you want to remove spaces?(y,n)","blue")).lower()
        if RemoveSpace in ["yes","y"]:
            RemoveSpace = True
            break
        elif RemoveSpace in ["no","n"]:
            RemoveSpace = False
            break
        else:
            continue


while True:
        RemoveHyphen = input(termcolor.colored("Do you want to remove hyphens?(y,n)","blue")).lower()
        if RemoveHyphen in ["yes","y"]:
            RemoveHyphen = True
            break
        elif RemoveHyphen in ["no","n"]:
            RemoveHyphen = False
            break
        else:
            continue




def let():
    global sentence
    global word
    sentence = Leftside + str(word) + Rightside


letter = len(Leftside) + len(Rightside)
while True:
    word = num2words(letter)
    if RemoveSpace:
        word = word.replace(" ","")
    if RemoveHyphen:
        word = word.replace("-","")
    let()
    if len(sentence) == letter:
        Correct.append(sentence)
        print(termcolor.colored(f"\"{sentence}\" has {str(len(sentence))} characters.","green"))
    else:
        print(termcolor.colored(f"\"{sentence}\" has {str(len(sentence))} characters.","white"))
    if letter - len(sentence) > 30:
        break
    letter += 1
print(termcolor.colored("ERROR EXCEEDED LIMIT. ESCAPING LOOP.","red"))




print()
print(f"Found {str(len(Correct))} combination(s):")
for words in Correct:
    print(termcolor.colored(words,"green"))
print()

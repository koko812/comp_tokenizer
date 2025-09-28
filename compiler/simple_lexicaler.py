import sys

TOKENS = {'+':"PLUS",
          '-':"MINUS",
          '*':"MUL",
          '/':"DIV"}

text = sys.argv[1]
print(text)

ptr=0
tokens = []

while ptr<len(text):
    ch = text[ptr]

    if ch.isdigit():
        print(ch)
        tokens.append(('NUM', ch))
    else:
        tokens.append((TOKENS[ch], None))

    ptr+=1

print(tokens)

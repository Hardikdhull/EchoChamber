from email.mime import text
from tokenize import String
def main():
    b = input('Enter message to decode:')
    a = ""
    for char in b:
        if char == '\u200B':
            a += '1'
        elif char == '\u200C':
            a += '0'
        elif char == '\u200D':
            a += ' '
    text = "".join(chr(int(b, 2)) for b in a.split())
    print(text)
if __name__ == "__main__":
    main()
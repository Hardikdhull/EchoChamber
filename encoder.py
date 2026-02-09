from email.mime import text
from tokenize import String
def main():
    b = input('Enter message:')
    a = input('Enter seceret message to encode:')
    filename = input('Enter filename to save (e.g., output.txt): ')
    if not filename.endswith('.txt'):
        filename += '.txt'
    binary_output = ' '.join(format(ord(char), '08b') for char in a)
    d = ""
    aa = list(b)
    t=1
    for char in binary_output:
        if char == '1':
            d += '0'
        elif char == '0':
            d += '1'
        elif char == ' ':
            d += ' '
    for char in d:
        if char == '0':
            s = "\u200B"
        elif char == '1':
            s = "\u200C"
        elif char == ' ':
            s = "\u200D"
        aa.insert(t, s)
        t += 2
        b += s
    print(aa)
    aa.append('.')
    print("".join(aa))
    print(b)
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("".join(aa))
        print(f"\n[SUCCESS] Encoded message written to '{filename}'")
        print("You can now open that file and copy the text safely.")
    except Exception as e:
        print(f"Error writing file: {e}")

if __name__ == "__main__":
    main()

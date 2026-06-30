letters = "ABCDEFGHJKLMNPQRSTUVXYWZIO"
code = {}
for i in range(len(letters)):
    code[letters[i]] = i + 10

def check_id(s):
    if len(s) != 10:
        return False
    if s[0] not in code:
        return False
    if not s[1:].isdigit():
        return False
    if s[1] != "1" and s[1] != "2":
        return False
    num = code[s[0]]
    x1 = num // 10
    x2 = num % 10
    n1 = int(s[1])
    n2 = int(s[2])
    n3 = int(s[3])
    n4 = int(s[4])
    n5 = int(s[5])
    n6 = int(s[6])
    n7 = int(s[7])
    n8 = int(s[8])
    n9 = int(s[9])
    p = (x1 + 9 * x2 + 8 * n1 + 7 * n2 + 6 * n3 + 5 * n4 + 4 * n5 + 3 * n6 + 2 * n7 + n8 + n9)
    return p % 10 == 0

while True:
    try:
        s = input()
    except EOFError:
        break
    if check_id(s):
        print("CORRECT!!!")
    else:
        print("WRONG!!!")
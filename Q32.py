s = input()
k = int(input())
ans = ""
for ch in s:
    if "A" <= ch <= "Z":
        ans += chr((ord(ch) - ord("A") + k) % 26 + ord("A"))
    elif "a" <= ch <= "z":
        ans += chr((ord(ch) - ord("a") + k) % 26 + ord("a"))
    elif "0" <= ch <= "9":
        ans += chr((ord(ch) - ord("0") + k) % 10 + ord("0"))
    else:
        ans += ch

print(ans)
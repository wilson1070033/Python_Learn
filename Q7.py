class Solution:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def __add__(self, other):
        return Solution(self.a + other.a, self.b + other.b)
    def __sub__(self, other):
        return Solution(self.a - other.a, self.b - other.b)
    def __mul__(self, other):
        return Solution(self.a * other.a - self.b * other.b, self.a * other.b + self.b * other.a)
    def __repr__(self):
        return f"{self.a} {self.b}"

n = int(input())
for i in range(n):
    s = input().split(" ")
    op = s[0]
    a = Solution(int(s[1]), int(s[2]))
    b = Solution(int(s[3]), int(s[4]))
    if(op == "+"):
        c = a + b
    if(op == "-"):
        c = a - b
    if(op == "*"):
        c = a * b
    print(c)



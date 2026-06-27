suit_rank = {'S': 4, 'H': 3, 'D': 2, 'C': 1}

def camp(a, b):
    sa = suit_rank[a[0]]
    sb = suit_rank[b[0]]
    na = int(a[1:])
    nb = int(b[1:])
    if sa > sb:
        return True
    elif sa < sb:
        return False
    else:
        return na > nb

n = int(input())
for i in range(n):
    cards = input().split()
    for _ in range(len(cards)):
        for y in range(len(cards) - 1):
            if not camp(cards[y], cards[y + 1]):
                cards[y], cards[y + 1] = cards[y + 1], cards[y]
    print(' '.join(cards))

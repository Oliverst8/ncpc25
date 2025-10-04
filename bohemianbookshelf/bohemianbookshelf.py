n, h, w = map(int, input().split())
books = []
for _ in range(n):
    x, y = map(int, input().split())
    books.append((x, y))

books = sorted(books, key=lambda book: book[0])
print(books)

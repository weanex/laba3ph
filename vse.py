# 1

print(len(set(input().split())))

# 2

print(len(set(input().split()) & set(input().split())))

# 3

print(*sorted(set(map(int, input().split())) & set(map(int, input().split()))))

# 4

numbers = input().split()
seen = set()
for num in numbers:
    if num in seen:
        print("YES")
    else:
        print("NO")
        seen.add(num)

# 5 

n = int(input())
words = set()
for _ in range(n):
    line = input().split()
    words.update(line)
print(len(words))

# 6

n = int(input())
surnames = []
for _ in range(n):
    surnames.append(input())

count = 0
for surname in set(surnames):
    if surnames.count(surname) > 1:
        count += surnames.count(surname)

print(count)

# 7

text = input().split()
word_count = {}

for word in text:
    if word in word_count:
        print(word_count[word], end=' ')
        word_count[word] += 1
    else:
        print(0, end=' ')
        word_count[word] = 1 

# 8

n = int(input())
synonyms = {}

for _ in range(n):
    word1, word2 = input().split()
    synonyms[word1] = word2
    synonyms[word2] = word1

last_word = input()
print(synonyms[last_word])

# 9

n = int(input())
votes = {}

for _ in range(n):
    candidate, count = input().split()
    count = int(count)
    votes[candidate] = votes.get(candidate, 0) + count

for candidate in sorted(votes.keys()):
    print(candidate, votes[candidate])

    #10

    operations = {
    'read': 'R',
    'write': 'W',
    'execute': 'X'
}


n = int(input())
files = {}
for _ in range(n):
    data = input().split()
    filename = data[0]
    permissions = data[1:]
    files[filename] = permissions


m = int(input())
for _ in range(m):
    operation, filename = input().split()
    op_code = operations[operation]
    
    if filename in files and op_code in files[filename]:
        print("OK")
    else:
        print("Access denied")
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
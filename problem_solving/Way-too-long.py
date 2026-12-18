n = int(input())
x = []
y = []
for i in range(n):
    x.append(str(input()))

for word in x:
    if len(word)<= 10:
        y.append(word)
    else:
       f = word[0]
       l = word[-1]
       m = len(word)-2
       y.append(f"{f}{m}{l}")
for items in y:
    print(items)
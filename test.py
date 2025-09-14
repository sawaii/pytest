s = "selenium automation testing with python framework"

print(s.split())

print(s.split(" "))

print(s.split("a"))

print(s.split("e"))

print(s.split("i"))
print(s.split("o"))
print(s.split("au"))

print(s[0])
print(s[-1:20:-1])

print(s[::-1])

print(s[::2])

print(s[1::2])

print(s[2::2])
print(s[3::2])
print(s[4::2])
print(s[-10::])

y = "name, age, city"

print(y.index(","))
print(y[:y.index(",")])
print(y[y.index(",")+1:])
print(y[y.index(",")+1:].split(",")[0])
print(y[y.index(",")+1:].split(",")[1])
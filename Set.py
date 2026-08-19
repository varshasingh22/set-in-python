n={10,"hello",3.4,60}
print(n)
print(type(n))
n.add(20)
print(n)

a={}
print(type(a))

c={10,3,7,9,"Hello",3.4}
d=[23,5,"hii",4]
c.update(d[:5])
print(c)

print(c.pop())
print(c)
c.remove(7)
print(c)

Union 
x={1,2,3,'s',3.2}
y={9,7,3,'t',5.0}
# print(x.union(y))
print(x|y)
print(x&y)

z=set("This is training class")
print(z)

print('s' in z)

s=input("Enter a sentence :")
v=set(s)
p=('a','e','i','o','u')
r=v.intersection(p)
print(r)
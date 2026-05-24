# class A:
#     a=12
# class B(A):
#     b=21
# class C(B):
#     c=31

# obj=C()
# print(obj.b)
# print(obj.c)

class A:
    a=12
class B:
    b=21
class C(A,B):
    c=31

obj=C()
print(obj.b)
print(obj.c)
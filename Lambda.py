# LAMBDA FUNCTION

# def double(x):
#     return x*2

# def app(fx,val):
#     return 6+fx(val)

double = lambda x:x*2
cube = lambda x:x*3
power = lambda x:x**9
avg = lambda x,y:(x+y)/2
avg2 = lambda x,y,z:(x+y+z)/3
floor_div = lambda x,y:x//y
app = lambda fx,val:fx(val)+6

print(app(cube,5))
print(double(10))
print(cube(10))
print(power(2))
print(avg(2,3))
print(avg2(1,2,3))
print(floor_div(6,5))
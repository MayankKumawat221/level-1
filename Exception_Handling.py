# Try Except Exception Handling

num1 = input()
num2 = float(input())

try:
    print(num1*num2)
except Exception as e:
    print(e)

print("this line is very important")
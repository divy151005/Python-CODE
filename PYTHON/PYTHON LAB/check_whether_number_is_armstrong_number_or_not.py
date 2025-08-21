# WAP to check whether a number is Armstrong number or Strong or prime number or perfect number or magic number or not without function?
n = int(input("Enter a number: "))
a_sum = sum(int(d) ** len(str(n)) for d in str(n))
if n == a_sum:
    print(f"{n} is an Armstrong number.")
s_sum = 0
t = n
while t > 0:
    d = t % 10
    f_sum = 1
    for i in range(1, d + 1):
        f_sum *= i
    s_sum += f_sum
    t //= 10
if s_sum == n:
    print(f"{n} is a Strong number.")
p_flag = True
if n <= 1:
    p_flag = False
for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
        p_flag = False
if p_flag:
    print(f"{n} is a Prime number.")
p_sum = 0
for i in range(1, n):
    if n % i == 0:
        p_sum += i
if p_sum == n:
    print(f"{n} is a Perfect number.")
magic_numbers = [1, 28, 496, 8128, 33550336]
if n in magic_numbers:
    print(f"{n} is a Magic number.")
if not (n == a_sum or s_sum == n or p_flag or p_sum == n or n in magic_numbers):
    print(f"{n} is not a special number.")

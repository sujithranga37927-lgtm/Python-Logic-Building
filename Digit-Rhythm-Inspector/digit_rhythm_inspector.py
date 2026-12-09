n = input("Enter a number:")

digits = []
for i in n:
    j = int(i)
    digits.append(j)

digits_sum = sum(digits)

evens = []
odds = []

for i in digits:
    if i % 2 == 0:
        evens.append(i)
    else:
        odds.append(i)

even_count = len(evens)
odd_count = len(odds)

unique_digits = set(digits)

repeated_digits = []

for i in unique_digits:
    counter = 0
    for j in digits:
        if i == j:
            counter += 1
    if counter > 1:
        repeated_digits.append(i)

# Pattern classification

single = len(digits) == 1
constant = len(unique_digits) == 1

increasing = True
decreasing = True

for i in range(len(digits)-1):
    if digits[i] >= digits[i+1]:
        increasing = False
    if digits[i] <= digits[i+1]:
        decreasing = False

alternative = True

for i in range(len(digits)-2):
    if not (
        (digits[i] < digits[i+1] and digits[i+1] > digits[i+2])
        or
        (digits[i] > digits[i+1] and digits[i+1] < digits[i+2])
    ):
        alternative = False
        break

if single:
    pattern = "SINGLE"
elif constant:
    pattern = "CONSTANT"
elif increasing:
    pattern = "INCREASING"
elif decreasing:
    pattern = "DECREASING"
elif alternative and len(digits) >= 3:
    pattern = "ALTERNATING"
else:
    pattern = "MIXED"

result = {
    "digit_sum": digits_sum,
    "even_count": even_count,
    "odd_count": odd_count,
    "repeated_digits": repeated_digits,
    "pattern": pattern
}

print(result)
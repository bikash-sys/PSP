# import random
# target = list("python")
# current = list("aaaaaa") # Starting guess
# alphabet = "abcdefghijklmnopqrstuvwxyz"
# attempts = 0
# def get_random_char():
#     return random.choice(alphabet)
# # Student Challenge:
# # Write a loop that continues until 'current' equals 'target'.
# # Inside, loop through each index (0 to 5).
# # If current[i] is NOT the target letter, replace it with a new random char.
# # If it IS the target letter, do nothing (keep it locked).


import random

t = list("bikash")
c= list('a'*len(t))
a = "abcdefghijklmnopqrstuvwxyz"
k = 0


def r():
    return random.choice(a)

while c != t:
    k += 1
    for i in range(len(t)):
        if c[i]!= t[i]:
            c[i] = r()
    print(f"{k}: {''.join(c)}")

print("Done")
print("Tries:", k)
print("Word:", "".join(c))

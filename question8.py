# message = "khoor"
# alphabet = "abcdefghijklmnopqrstuvwxyz"
# # Try every possible key
# for key in range(1, 26):
#     candidate = ""
#     for char in message:
#         if char in alphabet:
#             # Shift logic here
#             pass
#     print(f"Key {key}: {candidate}")


msg = "khoor"
ab = "abcdefghijklmnopqrstuvwxyz"

for k in range(1, 26):
    out = ""
    for ch in msg:
        if ch in ab:
            i = ab.index(ch)
            out += ab[i - k]
        else:
            out += ch
    print(k, out)

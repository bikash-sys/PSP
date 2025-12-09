# import random
# words = ["fresh", "prince", "of", "bel", "air", "fresh", "fruits", "are", "good"]
# current_word = "fresh"
# sentence = [current_word]
# for _ in range(5):
#     possible_next_words = []
   
   
#     if len(possible_next_words) > 0:
#         next_word = random.choice(possible_next_words)
#         sentence.append(next_word)
#         current_word = next_word
#     else:
#         break
   
# print("Generated:", " ".join(sentence))


import random
w = ["the","cat","sat","on","the","mat","eating","the","food"]
x = []

for i in range(len(w)-1):
    if w[i] == "the":
        x.append(w[i+1])

print(x)
s=''
for i in range(10):
    s+=random.choice(x)+' '

print(s)

import tiktoken 


enc = tiktoken.encoding_for_model("gpt-4o")

text = "iam the sarvesh"

tokens = enc.encode(text)
print("token",tokens)
#token [5866, 290, 11511, 3350, 71]

decoded = enc.decode([5866, 290, 11511, 3350, 71])
print("decoded",decoded)
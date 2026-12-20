import tiktoken
 
# Carrega o tokenizador (vocabulário) usado por modelos da família GPT-4
enc = tiktoken.get_encoding("cl100k_base")
 
texto = "Eu amo programar em Python"
 
# Texto -> lista de IDs
ids = enc.encode(texto)
print(ids)           # lista de números inteiros
print(len(ids))      # quantidade de tokens
 
# Mostrando cada pedaço
for i in ids:
    print(i, repr(enc.decode([i])))
 
# IDs -> texto (o caminho de volta)
print(enc.decode(ids))
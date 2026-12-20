import tiktoken
 
enc = tiktoken.get_encoding("cl100k_base")
 
frases = {
    "Saudação":      ("Hello, world!", "Olá, mundo!"),
    "Frase curta":   ("I love programming in Python", "Eu amo programar em Python"),
    "Frase técnica": (
        "The context window is limited",
        "A janela de contexto é limitada",
    ),
}
 
for nome, (en, pt) in frases.items():
    t_en = len(enc.encode(en))
    t_pt = len(enc.encode(pt))
    print(f"{nome:15} EN: {t_en:3} tokens | PT: {t_pt:3} tokens")
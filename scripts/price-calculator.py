import tiktoken
 
# Preços HIPOTÉTICOS por 1 milhão de tokens (US$). Troque pelos reais.
PRECO_ENTRADA = 1.00
PRECO_SAIDA = 3.00
 
enc = tiktoken.get_encoding("cl100k_base")
 
 
def estimar_custo(prompt: str, tokens_saida_estimados: int = 500) -> dict:
    tokens_entrada = len(enc.encode(prompt))
    custo = (
        tokens_entrada * PRECO_ENTRADA
        + tokens_saida_estimados * PRECO_SAIDA
    ) / 1_000_000
    return {
        "tokens_entrada": tokens_entrada,
        "tokens_saida": tokens_saida_estimados,
        "custo_usd": round(custo, 6),
    }
 
 
print(estimar_custo("Explique o princípio da responsabilidade única do SOLID."))
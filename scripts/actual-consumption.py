from openai import OpenAI
 
client = OpenAI()  # usa a variável de ambiente OPENAI_API_KEY
 
resposta = client.chat.completions.create(
    model="gpt-4o-mini",  # troque pelo modelo que você utiliza
    messages=[{"role": "user", "content": "Explique tokens em uma frase."}],
)
 
uso = resposta.usage
print("Entrada:", uso.prompt_tokens)
print("Saída:  ", uso.completion_tokens)
print("Total:  ", uso.total_tokens)
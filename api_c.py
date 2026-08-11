import json
import os

LOG_REDE = "canal_sniffado.json"

# Palavras/fragmentos comuns em portugues, usados para pontuar cada
# tentativa de decifragem e apontar automaticamente a chave correta.
PALAVRAS_COMUNS = [
    " A ", " O ", " DE ", " DA ", " PARA ", " QUE ", " COM ", " NAO ",
    " PODE ", " EM ", "PROVA", "SEGURANCA", "MENSAGEM", "CONTAR",
    "CONFIRMADO", "SEXTA",
]


def cifrar_cesar(texto, chave):
    resultado = []
    for c in texto:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            resultado.append(chr((ord(c) - base + chave) % 26 + base))
        else:
            resultado.append(c)
    return "".join(resultado)


def pontuar(texto):
    texto_upper = f" {texto.upper()} "
    return sum(texto_upper.count(palavra) for palavra in PALAVRAS_COMUNS)


def forca_bruta(cifrado):
    melhor_chave, melhor_texto, melhor_pontuacao = None, None, -1

    print(f"\n[API C] Interceptado: {cifrado}")
    print("[API C] Testando as 26 chaves possiveis...")
    for chave in range(26):
        candidato = cifrar_cesar(cifrado, -chave)
        pontos = pontuar(candidato)
        print(f"   chave={chave:2d} -> {candidato}   (pontos={pontos})")
        if pontos > melhor_pontuacao:
            melhor_pontuacao = pontos
            melhor_chave = chave
            melhor_texto = candidato

    print(f"[API C] >>> Mensagem quebrada! chave={melhor_chave} | texto = \"{melhor_texto}\"\n")
    return melhor_chave, melhor_texto


if __name__ == "__main__":
    if not os.path.exists(LOG_REDE):
        print("Nenhum trafego capturado ainda. Rode api_b.py e depois api_a.py primeiro.")
    else:
        with open(LOG_REDE, "r", encoding="utf-8") as f:
            trafego = json.load(f)

        print(f"[API C] {len(trafego)} mensagens interceptadas na rede.")
        for msg in trafego:
            print(f"\n===== Origem: {msg['origem']} -> Destino: {msg['destino']} =====")
            forca_bruta(msg["cifrado"])

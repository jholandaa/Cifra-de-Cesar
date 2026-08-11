"""
API B - Servidor que recebe a mensagem cifrada da API A, decifra,
exibe o conteudo (visualiza a mensagem) e responde com outra
mensagem cifrada usando a mesma chave compartilhada com A.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

CHAVE_CESAR = 7  # mesma chave combinada previamente com a API A


def cifrar_cesar(texto, chave):
    resultado = []
    for c in texto:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            resultado.append(chr((ord(c) - base + chave) % 26 + base))
        else:
            resultado.append(c)
    return "".join(resultado)


def decifrar_cesar(texto, chave):
    return cifrar_cesar(texto, -chave)


@app.route("/receber", methods=["POST"])
def receber():
    dados = request.get_json()
    cifrado = dados["cifrado"]
    texto = decifrar_cesar(cifrado, CHAVE_CESAR)

    print(f"[API B] Mensagem cifrada recebida: {cifrado}")
    print(f"[API B] Mensagem decifrada .......: {texto}")

    resposta = "CONFIRMADO PODE CONTAR COMIGO"
    cifrado_resposta = cifrar_cesar(resposta, CHAVE_CESAR)
    print(f"[API B] Resposta enviada (cifrada): {cifrado_resposta}")

    return jsonify({"cifrado": cifrado_resposta})


if __name__ == "__main__":
    app.run(port=5001)

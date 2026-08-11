import requests
import json
import os

CHAVE_CESAR = 7

URL_API_B = "http://127.0.0.1:5001"
LOG_REDE = "canal_sniffado.json"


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


def registrar_no_canal(origem, destino, texto_cifrado):
    """
    Simula o trafego 'sniffado' na rede: apenas o texto CIFRADO fica
    registrado aqui, exatamente como um atacante enxergaria capturando
    pacotes com uma ferramenta tipo Wireshark - sem a chave, sem o
    texto original.
    """
    registro = {"origem": origem, "destino": destino, "cifrado": texto_cifrado}
    dados = []
    if os.path.exists(LOG_REDE):
        with open(LOG_REDE, "r", encoding="utf-8") as f:
            dados = json.load(f)
    dados.append(registro)
    with open(LOG_REDE, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)


def enviar_mensagem(mensagem):
    cifrado = cifrar_cesar(mensagem, CHAVE_CESAR)
    print(f"[API A] Mensagem original .......: {mensagem}")
    print(f"[API A] Mensagem cifrada enviada .: {cifrado}")

    registrar_no_canal("A", "B", cifrado)

    resposta = requests.post(f"{URL_API_B}/receber", json={"cifrado": cifrado})
    dados_resposta = resposta.json()
    cifrado_resposta = dados_resposta["cifrado"]

    registrar_no_canal("B", "A", cifrado_resposta)

    decifrado = decifrar_cesar(cifrado_resposta, CHAVE_CESAR)
    print(f"[API A] Resposta cifrada recebida: {cifrado_resposta}")
    print(f"[API A] Resposta decifrada .......: {decifrado}")


if __name__ == "__main__":
    # Limpa o log de rede a cada nova simulacao
    if os.path.exists(LOG_REDE):
        os.remove(LOG_REDE)

    enviar_mensagem("PROVA DE SEGURANCA MARCADA PARA SEXTA FEIRA")

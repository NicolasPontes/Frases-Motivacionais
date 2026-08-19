import requests
from datetime import datetime

def obter_frase():
    try:
        resposta = requests.get("https://api.quotable.io/random",timeout=5)

        dados = resposta.json()[0]

        frase = dados['q']
        autor = dados['a']

        return frase, autor

    except Exception:
        return ("Continue avançando, mesmo que devagar.","Mensagem local")

def exibir_frase():

    frase,autor = obter_frase()
    agora = datetime.now()

    print("\n" + "-"*50)

    if agora.hour < 12:
        print("Bom dia! Aqui está sua frase do dia:")

    elif 12 <= agora.hour < 18:
        print("Boa tarde! Aqui está sua frase do dia:")

    else:
        print("Boa noite! Aqui está sua frase do dia:")

    print("\nFrase do Momento: \n")
    print(f"\n{frase}\n- {autor}")

    print("\n" + "-"*50)

if __name__ == "__main__":
    exibir_frase()
import requests
from deep_translator import GoogleTranslator
from datetime import datetime

def obter_frase():
    try:
        resposta = requests.get("https://zenquotes.io/api/random",timeout=5)  # Desativa a verificação SSL

        resposta.raise_for_status()  # Levanta um erro se a resposta não for bem-sucedida

        dados = resposta.json()[0]

        frase = dados['q']
        autor = dados['a']

        return frase, autor

    except Exception as Erro:
        print(f"Erro ao obter a frase: {Erro}")

        return ("Continue avançando, mesmo que devagar.","Mensagem local")



def traduzir_frase(frase, idioma_destino):
    try:
        frase_traduzida = GoogleTranslator(source='auto', target=idioma_destino).translate(frase)
        return frase_traduzida
    except Exception:
        return frase  # Retorna a frase original se houver um erro na tradução


def exibir_frase():

    frase,autor = obter_frase()
    frase = traduzir_frase(frase, 'pt')  # Traduz para português
    agora = datetime.now()

    print("\n" + "-"*50)

    if agora.hour < 12:
        print("Bom dia! Aqui está sua frase do dia:")

    elif 12 <= agora.hour < 18:
        print("Boa tarde! Aqui está sua frase do dia:")

    else:
        print("Boa noite! Aqui está sua frase do dia:")

    print("\nFrase do Momento:")
    print(f"\n{frase}\n- {autor}")

    print("\n" + "-"*50)

if __name__ == "__main__":
    exibir_frase()
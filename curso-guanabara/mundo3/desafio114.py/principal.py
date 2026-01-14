import urllib.request

def verificar(url):
    try:
        resposta = urllib.request.urlopen(url, timeout=5)
        return resposta.status == 200
    except:
        return False


url = "https://www.google.com"
if verificar(url):
    print("Site está disponível!")
else:
    print("Site está fora do ar ou inacessível.")

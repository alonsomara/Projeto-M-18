#Primeira parte do lab
import requests
from bs4 import BeautifulSoup
import pandas as pd
requests.packages.urllib3.disable_warnings()

url = 'https://books.toscrape.com/'
requisicao = requests.get(url)

#Armazenar a requisição a variável requisição
requisicao = requests.get(url)

#Criar extencao
extracao = BeautifulSoup(requisicao.text, 'html.parser')

#Mosrtrar os primeiros 200 caracteres
print(extracao.prettify()[:2000])

#Segunda Parte do lab
import requests
from bs4 import BeautifulSoup
import pandas as pd

requests.packages.urllib3.disable_warnings()

url = 'https://books.toscrape.com/'
requisicao = requests.get(url)
requisicao.encoding = 'utf-8'

extracao = BeautifulSoup(requisicao.text, 'html.parser')

catalogo = []

for artigo in extracao.find_all('article'):
    catalogo = []

    for article in extracao.find_all('article'):
        livro = {}

        for h3 in article.find_all('h3'):
            titulo = h3.text.strip()
            livro['Título'] = titulo

        for p in article.find_all('p', class_='price_color'):
            preco = p.text.strip()
            livro['Preço'] = preco

        catalogo.append(livro)

    #Calcular a quantidade de livros
    quantidade_livros = len(extracao.find_all('article'))
    print(quantidade_livros)

    #Armazenar a quantidade de livros
    contar_livros = len(extracao.find_all('article'))
    print(contar_livros)

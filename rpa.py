
# passo 1 - criar navegador (recomendado .Chrome() ou .Firefox())

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
navegador = webdriver.Chrome()

# passo 2 - carregar lista de livros

import pandas as pd
df_produtos = pd.read_excel("projeto-automacao/Produtos.xlsx")
print(df_produtos)

# passo 3 - para cada livro da lista

# passo 4 - pesquisar no gutemberg (www.gutemberg.org)

def pesquisa_gutenberg(nome, autor):
#    nome = "Frankenstein"
#    autor = "Mary Shelley"
#    categoria = "Classics"
    lista_palavras_autor = autor.split(" ")

    navegador.get("https://www.gutenberg.org/")

    # selecionar elemento normalmente por:
    # id -> é único
    # class -> geralmente agrupa com a mesma formatação
    # texto -> pelo texto contido no elemento
    # xpath -> caminho do elemento na pagina, é muito específico
    #          ex: /html/body/div[1]/header/div[2]/form/input

    elemento = navegador.find_element("class name", "search-input")
    elemento.send_keys(nome)
    elemento.send_keys(Keys.ENTER)

    # a lista de resultados está na classe .booklink

    link = None
    preco = None
    lista_resultados = navegador.find_elements("class name", "booklink")
    for resultado in lista_resultados:
        texto = resultado.text
        if nome.lower() in texto.lower(): # valida livro
            if all(palavra in texto for palavra in lista_palavras_autor): # valida autor
                a = resultado.find_element("class name","link")
                link = a.get_attribute("href")
                preco = 0 # nao tem preco no site
                print(texto, link)
                break # achou o primeiro resultado
    
    return link, preco

for produto in df_produtos:
    print(produto)
    #print(pesquisa_gutenberg("Frankenstein", "Mary Shelley"))

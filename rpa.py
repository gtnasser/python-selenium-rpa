from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import pandas as pd

# passo 1 - criar navegador (recomendado .Chrome() ou .Firefox())
navegador = webdriver.Chrome()

# passo 2 - carregar lista de livros
df_produtos = pd.read_excel("projeto-automacao/Produtos.xlsx")
# garantindo tipo correto nas colunas de link e preco
df_produtos["link"] = df_produtos["link"].astype("object")
df_produtos["preco"] = df_produtos["preco"].astype("object")

print(df_produtos)
print('---')

def pesquisa_gutenberg(nome, autor, navegador):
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
                break # achou o primeiro resultado
    
    return link, preco

def pesquisa_toscrape(nome, autor, categoria, navegador):
    lista_palavras_autor = autor.split(" ")

    navegador.get("https://books.toscrape.com/")

    # tenta clicar na categoria
    try:
        # busca na categoria
        lista_categorias = navegador.find_element("class name", "nav.nav-list")
        lista_categorias = navegador.find_element("link text", categoria).click() 
    except:
        # busca em todas
        print("nenhuma categoria selecionada")

    link = None
    preco = None
    encontrado = False
    while not encontrado:
        # resultados da pagina
        lista_resultados = navegador.find_elements("class name", "product_pod")
        for resultado in lista_resultados:
            elemento = resultado.find_element("tag name", "h3")
            a = elemento.find_element("tag name", "a")
            titulo = a.get_attribute("title")
            if nome.lower() in titulo.lower():
                link = a.get_attribute("href")
                preco = resultado.find_element("class name", "price_color").text
                encontrado = True
                break
        # passar para a proxima pagina
        if not encontrado:
            try:
                navegador.find_element("link text","next").click()
            except:
                break
    return link, preco

 
# passo 3 - para cada livro da lista
for linha in df_produtos.index:
    nome = df_produtos.loc[linha, "nome"]
    autor = df_produtos.loc[linha, "autor"]
    categoria = df_produtos.loc[linha, "categoria"]
 
    # passo 4 - pesquisar no gutemberg (www.gutemberg.org)
    link, preco = pesquisa_gutenberg(nome, autor, navegador)
    if not link and not preco:
        # passo 5 - se nao achar, pequisar toscrape (books.toscrape.com)
        link, preco = pesquisa_toscrape(nome, autor, categoria, navegador)
        print("S", nome, link, str(preco))
    else:
        print("G", nome, link, str(preco))

    # passo 6 - registrar preco e link do livro
    df_produtos.at[linha, "link"] = str(link)
    df_produtos.at[linha, "preco"] = str(preco)

print('---')
print(df_produtos)
df_produtos.to_excel("ProdutosAtualizados.xlsx", index = False)


import pandas as pd
import requests
from bs4 import BeautifulSoup
import os
import json
import webbrowser

#propósito: definir string de busca para pesquisas
#recebe: nada
#retorna: string de busca definida
def keywords():
    print(" -- STRING DE BUSCA -- \n")
    while True:
        string_de_busca = input("Insira a string inteira:\n");
        if string_de_busca:
         return string_de_busca  
        print("digite a string de busca!")


#proposito: faz requisição para o europepmc, pesquisando a string de busca definida no banco de dados deles
#recebe: string de busca
#retorna: resultado de busca
def buscadepesquisas(string_de_busca):  

   busca = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
   
   if (os.path.exists("cursormark.json")):
      with open("cursormark.json", "r") as arquivo:
       cursormark = json.load(arquivo)

   parametros_query = {
      "query": string_de_busca,
      "format": "JSON",
      "resultType": "core",
      "pageSize": 50,
      "cursorMark": cursormark.get(string_de_busca,"*") if (os.path.exists("cursormark.json")) else "*"
    }
   
   resultado = requests.get(busca, parametros_query)

   if (resultado.status_code == 200):
      dictpy = resultado.json()
      return dictpy
   else:
      print("erro na requisicao, erro:", resultado.status_code)
      return None 


#propósito: extrai os metadadados openaccess, pmid, doi, title, journalinfo, authorstring, pubyear, link, abstracttext
#recebe: resultados da requisicao pra api do europepmc
#retorna: lista de artigos final
def extrair_metadados(resultados):  #extrai metadados de cada artigo, resultando em uma lista de metadados
   
   lista_artigos = []
   
   for item in resultados["resultList"]["result"]:
        artigo = {
           "isOpenAccess": item.get("isOpenAccess"), 
           "pmid" : item.get("pmid"),
           "doi" : item.get("doi"),
           "title": item.get("title"),
           "journalInfo" : item.get("journalInfo"),
           "authorString" : item.get("authorString"),
           "pubYear" : item.get("pubYear"),
           "link":"https://doi.org/" + item.get("doi", ""),
           "abstractText" : BeautifulSoup(item.get("abstractText"), "html.parser").get_text() if (item.get("abstractText") != None) else None
      }
   
        lista_artigos.append(artigo)
   
   return lista_artigos


#propósito: converte a lista em .csv para ser aberto no excel
#recebe: lista de artigos
#retorna: nada
def lista_csv(lista): 
   df = pd.DataFrame(lista)
   df.to_csv('resultados.csv', mode= 'a', index=False, encoding='utf-8') 
   print("arquivo csv salvo no seu computador!")


#propósito: avança o parâmetro "cursormark" da api conforme a palavra chave é pesquisada, assim a automação não mostra apenas as mesmas pesquisas.
#recebe: nextCursorMark dos resultados, e a string de palavras chave
#retorna nada
def cursormarkjson(resultados, keywords):  
  
   if os.path.exists("cursormark.json"):
      with open("cursormark.json", "r") as arquivo:
         cursormark = json.load(arquivo);
      
      cursormark[keywords] = resultados.get("nextCursorMark", "*")

      with open("cursormark.json", "w") as arquivo:
         json.dump(cursormark, arquivo)

   else:
      cursormark = {}
      cursormark[keywords] = resultados.get("nextCursorMark", "*")
      with open("cursormark.json", "w") as arquivo:
          json.dump(cursormark, arquivo)

#propósito: transformar o dataframe em html
#recebe: dataframe pandas
#retorna: arquivo html
def dataframe_to_html(lista):
   df = pd.DataFrame(lista)
   df.to_html('resultados.html', index=False, border=1) 
   return "resultados.html"

def abrirnobrowser():
   caminho = os.path.abspath("resultados.html")
   url = f"file://{caminho}"
   webbrowser.open_new(url)
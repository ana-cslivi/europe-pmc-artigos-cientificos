import PMCEUROPA_HEADER as h
import os

#main
palavra_chave = ""
escolha = -1

while (escolha != 0):
   print("\n -- MENU -- ")
   print("1 - Pesquisar nova palavra chave")
   print("2 - Pesquisar mesma palavra chave")
   print("3 - Deletar arquivo CSV")
   print("4 - Deletar cursormark")
   print("0 - Sair")
   entrada = input("Escolha uma opção: ")
   if (entrada.isdigit() and int(entrada) in (0, 1, 2, 3, 4)):
      escolha = int(entrada)
   else:
      print("Opção inválida! Digite um número entre 0 e 4.")
      escolha = -1

   if (escolha == 1):
      palavra_chave = h.keywords()
      resultados = h.buscadepesquisas(palavra_chave)
      h.lista_csv(h.extrair_metadados(resultados))
      h.dataframe_to_html(h.extrair_metadados(resultados))
      h.abrirnobrowser()
      h.cursormarkjson(resultados, palavra_chave)

   elif (escolha == 2):
      if (palavra_chave == ""):
         print("Nenhuma palavra chave disponível. Escolha a opção 1 primeiro.")
      else:
         resultados = h.buscadepesquisas(palavra_chave)
         h.lista_csv(h.extrair_metadados(resultados))
         h.dataframe_to_html(h.extrair_metadados(resultados))
         h.abrirnobrowser()
         h.cursormarkjson(resultados, palavra_chave)

   elif (escolha == 3):
      if (not os.path.exists("resultados.csv")):
         print("O arquivo resultados.csv não existe.")
      else:
         confirmacao = input("Tem certeza que deseja apagar o arquivo resultados.csv? 1 para sim, 0 para nao: ")
         if (confirmacao == "1"):
            os.remove("resultados.csv")
            print("Arquivo resultados.csv apagado com sucesso!")
         else:
            print("Operação cancelada.")

   elif (escolha == 4):
      if (not os.path.exists("cursormark.json")):
         print("O arquivo cursormark.json não existe.")
      else:
         confirmacao = input("Tem certeza que deseja apagar o cursormark? 1 para sim, 0 para nao: ")
         if (confirmacao == "1"):
            os.remove("cursormark.json")
            print("Cursormark apagado com sucesso!")
         else:
            print("Operação cancelada.")

   elif (escolha == 0):
      print("Programa encerrado.")
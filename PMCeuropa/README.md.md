- PMC Europa Search -

Programa simples em Python para pesquisar artigos científicos na base Europe PMC (https://europepmc.org/) usando a API pública deles. Os resultados são salvos automaticamente em CSV e exibidos em uma página HTML aberta no navegador.

*Funcionalidades

- Pesquisa de artigos científicos por palavra-chave na API do Europe PMC
- Extração dos principais metadados de cada artigo: título, autores, DOI, ano de publicação, link, resumo, entre outros
- Exportação dos resultados para um arquivo csv (compatível com Excel)
- Exibição dos resultados em uma página html, aberta automaticamente no navegador
- Controle de paginação via cursormark.json, permitindo continuar a busca de onde parou na próxima vez que pesquisar a mesma palavra-chave

*Pré-requisitos

- Python 3 instalado
- Bibliotecas: pandas, requests, beautifulsoup4

Para instalar as dependências:

pip install pandas requests beautifulsoup4

*Como usar

1. Certifique-se de que os arquivos PMCEUROPA.py e PMCEUROPA_HEADER.py estão na mesma pasta.
2. Execute o programa:

python PMCEUROPA.py

3. O menu será exibido:

-- MENU --
1 - Pesquisar nova palavra chave
2 - Pesquisar mesma palavra chave
3 - Deletar arquivo CSV
4 - Deletar cursormark
0 - Sair

# Opção 1, Pesquisar nova palavra chave

Pede para você digitar uma nova palavra-chave (ou string de busca), pesquisa na API do Europe PMC, salva os resultados em resultados.csv, gera o resultados.html e abre automaticamente no navegador.

# Opção 2, Pesquisar mesma palavra chave

Repete a busca usando a última palavra-chave pesquisada na opção 1, útil para buscar a próxima página de resultados (graças ao cursormark.json). Se ainda não tiver pesquisado nada nesta sessão, o programa avisa e pede para usar a opção 1 primeiro.

# Opção 3, Deletar arquivo CSV

Apaga o arquivo resultados.csv, útil para começar uma nova coleção de resultados do zero. O programa pede confirmação antes de apagar (digite 1 para confirmar ou 0 para cancelar). Se o arquivo não existir, avisa e não faz nada.

# Opção 4, Deletar cursormark

Apaga o arquivo cursormark.json, reiniciando a paginação de todas as palavras-chave pesquisadas anteriormente. O programa pede confirmação antes de apagar (digite 1 para confirmar ou 0 para cancelar). Se o arquivo não existir, avisa e não faz nada.

# Opção 0, Sair

Encerra o programa.

*Arquivos gerados

resultados.csv: lista de artigos encontrados, com metadados, em formato de planilha. Novos resultados são adicionados ao final do arquivo a cada pesquisa.

resultados.html: mesma lista de resultados, em formato de tabela HTML, aberta automaticamente no navegador. É sobrescrito a cada nova pesquisa.

cursormark.json: guarda o ponto de continuação (cursor) de cada palavra-chave pesquisada, para que pesquisas futuras com a mesma palavra-chave tragam resultados novos em vez de repetir os mesmos.

*Estrutura do projeto

PMCEUROPA.py: arquivo principal, contém o menu e o fluxo do programa.

PMCEUROPA_HEADER.py: contém as funções auxiliares usadas pelo programa principal:

keywords(): pede a palavra-chave ao usuário
buscadepesquisas(): faz a requisição à API do Europe PMC
extrair_metadados(): extrai os campos relevantes de cada artigo
lista_csv(): salva os resultados em CSV
dataframe_to_html(): gera a tabela HTML
abrirnobrowser(): abre o HTML no navegador padrão
cursormarkjson(): salva o cursor de paginação por palavra-chave

*Observações

O arquivo resultados.csv acumula resultados de todas as pesquisas feitas (modo de escrita "append"). Use a opção 3 do menu se quiser começar do zero.

O arquivo cursormark.json é criado automaticamente na primeira pesquisa e atualizado a cada nova busca. Use a opção 4 do menu se quiser reiniciar a paginação de todas as palavras-chave pesquisadas.
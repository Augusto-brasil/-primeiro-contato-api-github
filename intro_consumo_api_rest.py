# Iniciando estudos em Consumo de  API 
import requests
import pandas as pd

# 1 - Mapeando Informações da API do GitHub
base_api = 'https://api.github.com' # URL base da API
owner = 'OneBitCodeBlog'
url = f'{base_api}/users/{owner}/repos'

#Garantindo a versao do github no projeto
headers = {'X-GitHub-Api-Version': '2022-11-28'}
response = requests.get(url, headers=headers)

# 2 - Conferindo se a requisição deu certo
if response.status_code == 200:
    dados_repos = response.json() # Pega a lista de repositórios em JSON
    
    print(f"Status da requisição: {response.status_code}") 
    print(f"Total de repositórios encontrados: {len(dados_repos)}")
    print("-" * 40) 

      # 3 - Extraindo dados 
    lista_para_csv = [] 

    for repo in dados_repos:
        # Tratando campos que podem vir vazios
        descricao = repo['description'] if repo['description'] else "Sem descrição"
        linguagem = repo['language'] if repo['language'] else "Não informado"

        dados_repo = {
            'Nome_Repositorio': repo['name'],
            'Linguagem': linguagem,
            'Estrelas': repo['stargazers_count'],
            'Descricao': descricao,
            'URL': repo['html_url']
        }
        lista_para_csv.append(dados_repo)

        print(f"Repositório: {dados_repo['Nome_Repositorio']} | Linguagem: {dados_repo['Linguagem']}")

    # 4 - Exportando para CSV
    df = pd.DataFrame(lista_para_csv) 
    df.to_csv('repositorios_github.csv', index=False, encoding='utf-8-sig') 
    
    print("-" * 40)
    print("Arquivo 'repositorios_github.csv' criado com sucesso!")

else:
    print(f"Erro na requisição. Status code: {response.status_code}")
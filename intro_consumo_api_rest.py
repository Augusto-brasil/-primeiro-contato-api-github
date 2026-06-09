# Iniciando estudos em Consumo de  API 
import requests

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

    # 3 - Extraindo dados importantes de cada repositório
    for repo in dados_repos:
        nome = repo['name']
        linguagem = repo['language']
        estrelas = repo['stargazers_count']
        descricao = repo['description']
        
        # Tratando descrição vazia pra não dar erro
        if descricao is None:
            descricao = "Sem descrição"

        print(f"Repositório: {nome}")
        print(f"Linguagem principal: {linguagem}")
        print(f"Estrelas: {estrelas}")
        print(f"Descrição: {descricao}")
        print("-" * 40) 

else:
    print(f"Erro na requisição. Status code: {response.status_code}")
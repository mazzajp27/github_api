import requests
import json

class GitHub:
    def __init__(self, username):
        self.username = username
        self.url = f'https://api.github.com/users/{username}'
        self.resposta = 0

    
    def fetch_user_data(self):
        self.resposta = requests.get(self.url)
        print("Status code da requisição:", self.resposta)
        return self.resposta
    
    
    def avaliacao_resposta(self):
        if self.resposta and self.resposta.status_code == 200:
            return self.resposta.json()
        else:
            print(f"Falha ao obter dados do usuário: {self.username}")
            return None

    
    def save_to_file(self, data, filename='meu_arquivo.json'):
        if data:
            with open(filename, 'w') as f:
                json.dump(data, f)
            print("Arquivo criado com sucesso")
        else:
            print("Nenhum dado para salvar.")

if __name__ == '__main__':
    # Criando uma instância da classe GitHubUser
    user = GitHub('mojombo')

    # Obtendo os dados do usuário
    user.fetch_user_data()

    # Avaliando a resposta
    user_data = user.avaliacao_resposta()

    # Salvando os dados em um arquivo
    user.save_to_file(user_data)

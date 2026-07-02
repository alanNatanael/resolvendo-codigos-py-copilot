# Função que recebe uma URL e retorna o comando git clone

def gerar_comando_git_clone(url):
    """
    Recebe uma URL de repositório Git e retorna o comando git clone.
    
    Args:
        url (str): URL do repositório Git
        
    Returns:
        str: Comando git clone formatado
    """
    return f"git clone {url}"


# Exemplo de uso
if __name__ == "__main__":
    # Solicita a URL do usuário
    url = input("Digite a URL do repositório Git: ")
    
    # Gera o comando
    comando = gerar_comando_git_clone(url)
    
    # Exibe o comando
    print(f"Comando: {comando}")

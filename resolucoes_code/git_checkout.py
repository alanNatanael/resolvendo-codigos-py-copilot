# Função que recebe o nome de uma branch e retorna o comando git checkout

def gerar_comando_git_checkout(branch):
    """
    Recebe o nome de uma branch e retorna o comando git checkout.
    
    Args:
        branch (str): Nome da branch
        
    Returns:
        str: Comando git checkout formatado
    """
    return f"git checkout {branch}"


# Exemplo de uso
if __name__ == "__main__":
    # Solicita o nome da branch ao usuário
    branch = input("Digite o nome da branch: ")
    
    # Gera o comando
    comando = gerar_comando_git_checkout(branch)
    
    # Exibe o comando
    print(f"Comando: {comando}")

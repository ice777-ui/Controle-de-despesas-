# Programa para controle de despesas pessoais em Python

# Dicionário para armazenar as despesas acumuladas por categoria
despesas = {}

# Loop de interação para cadastro de despesas
resposta = 's'  # variável de controle: 's' para continuar, 'n' para sair
while resposta.lower() == 's':
    categoria = input("Informe a categoria da despesa (ex.: Alimentação): ")
    valor = float(input("Informe o valor da despesa (R$): "))
    
    # Atualiza o total da categoria no dicionário
    if categoria in despesas:
        despesas[categoria] += valor
    else:
        despesas[categoria] = valor
    
    # Pergunta se o usuário deseja adicionar outra despesa
    resposta = input("Deseja adicionar outra despesa? (s/n): ")

# Impressão do resumo consolidado das despesas
print("\n=== Resumo das Despesas por Categoria ===")
for cat, tot in despesas.items():
    print(f"Categoria: {cat} - Total: R$ {tot:.2f}")
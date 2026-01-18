"""
    Projeto: medidor de velocidade com cálculo de multas
    Autor: Cristiano Alves 
    Descrição:
        Este programa simula um radar eletrônico. Ele recebe a velicidade de um carro 
        e verifica se ele está acima do limite permitido. Caso esteja acima do limete, 
        será cobrado uma multa de R$ 7,00 por Km acima do limite que é 80km.
    
    """

limite_velocidade = 80 #km
valor_por_km = 7 #R$

def calcular_multa(velocidade):
    """
        Calcula a multa de acordo com a velocidade informada
        :param velocidade : velocidade do veiculo (float)
        :return : valor da multa (float)

    """
    
    if velocidade <= limite_velocidade:
        return 0.0 
    excesso = velocidade - limite_velocidade
    multa = excesso * valor_por_km
    return multa 

def exibir_resultado (velocidade,multa):
    """
        Exibe o resultado de forma organizada no terminal.

    """
    print('\n===== RESULTADO DA FISCALIZAÇÃO ====')
    print(f'Velocidade registrada: {velocidade:.1f}km/h!')
    print(f'Limite permitido na via: {limite_velocidade:.1f}km/h!')

    if multa == 0:
        print('Situação: Dentro do limite, nenhuma multa a ser aplicada')
    else:
        print('Situação: Acima do limite de velocidade!')
        print(f'Multa aplicada: R${multa:.2f}')

    print('==============================================================\n')

def main():
    print('================= MEDIDOR DE VELOCIDADE ========================')

    try:
        velocidade = float(input('Informe a velocidade do veiculo (km/h): '))

        if velocidade < 0 :
            print('Erro, a velocidade não pode ser negativa!')
            return
        
        multa = calcular_multa(velocidade)
        exibir_resultado(velocidade,multa)

    except ValueError:
        print('Erro! Você deve digitar um valor válido')

if __name__ == '__main__':   
    main()

    
import os
import time
import csv
import pandas as pd

def limpar():
    os.system('cls')
pessoas = []
print('\n----PESSOAS NA CASA----\n')
while True:
    try:
        quantidade_pessoas = int(input('digite quantas pessoas tem na casa: '))
        break
    except ValueError:
        print('digite um número')

mes = str(input('digite o més: '))

for i in range(quantidade_pessoas):
    nome = str(input(f'digite o nome da {i+1}° pessoa: '))
    pessoas.append(nome)
    
print('''\n----DESPESAS----''')
while True:
    try:
        energia = float(input('\ndigite o valor da energia elétrica: '))
        agua = float(input('digite o valor da água: '))
        gas = float(input('digite o valor do gás: '))
        internet = float(input('digite o valor da internet/tv a cabo/ streaming: '))
        condominio = float(input('digite o valor do aluguel/condominio: '))
        celular = float(input('digite o valor da telefonia/celular: '))
        compras = float(input('digite o valor das compras no supermercado: '))
        limpeza = float(input('digite o valor da limpeza/manutenção: '))
        outras = float(input('digite o valor de outras despesas: '))
        break
    except ValueError:
        print('\n----DIGITE UM VALOR VÁLIDO POR FAVOR----')

total = energia + agua + gas + internet + condominio + celular + compras + limpeza + outras

time.sleep(2)
print(f'\no total foi R${total:.2f}')

dividido = total/quantidade_pessoas

for i in pessoas:
    print(f'{i} irá pagar R${dividido:.2f}')


try:
    with open('arquivo.csv', 'x', newline='', encoding='utf-8') as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(['mes', 'valor_total', 'valor_dividido', 'pessoas'])
except FileExistsError:
    pass 

with open('arquivo.csv', 'a', newline = '', encoding = 'utf-8') as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow([mes, total, dividido, quantidade_pessoas])

tabela = pd.read_csv('arquivo.csv')
print(tabela)


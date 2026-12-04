'''
14) Solicite o valor de uma compra e informe se o cliente é VIP. O cliente receberá 10% 
de desconto quando a compra for superior a R$ 500 ou ele for VIP. 
'''
valor_compra = float(input("Digite o valor da compra (R$): "))
vip = input("O cliente é VIP? (s/n): ").strip().lower() == 's'

if valor_compra > 500 or vip:
    desconto = valor_compra * 0.10
    valor_final = valor_compra - desconto
    print(f"Desconto aplicado: R${desconto:.2f}")
    print(f"Valor final a pagar: R${valor_final:.2f}")
else:
    print("Nenhum desconto aplicado.")
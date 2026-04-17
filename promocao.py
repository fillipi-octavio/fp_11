print("========================================")
print("PROMOÇÃO - FRETE GRÁTIS")
print("========================================")

valor = float(input("Digite o valor da compra: R$ "))
vip = input("Você é cliente VIP? (s/n): ")

if valor > 100 or vip.lower() == 's':
    print("Parabéns! Você ganhou FRETE GRÁTIS!")
else:
    print("Que pena! Você não ganhou frete grátis.")

print("========================================")
print("FIM DO PROGRAMA")
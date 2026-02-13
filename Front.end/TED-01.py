
alturas = []
soma_altura_masculino = 0
cont_masculino = 0
cont_feminino = 0

print("Por favor, insira os dados das 15 pessoas:")

for i in range(1, 16):
    print(f"--- Pessoa {i} ---")


    altura = float(input(f"Digite a altura: "))
    alturas.append(altura)


    genero = input("Digite o gênero (M para Masculino / F para Feminino): ").strip().upper()


    if genero == 'M':
        soma_altura_masculino += altura
        cont_masculino += 1
    elif genero == 'F':
        cont_feminino += 1
    else:
        print("Gênero inválido. Os dados desta pessoa não entrarão nas médias de gênero.")


maior_altura = max(alturas)
media_altura_masculino = soma_altura_masculino / cont_masculino if cont_masculino > 0 else 0


print("\n" + "=" * 30)
print("      RESULTADOS FINAIS")
print("=" * 30)
print(f"A maior altura do grupo: {maior_altura:.2f}m")
print(f"A média de altura dos homens: {media_altura_masculino:.2f}m")
print(f"O número de mulheres no grupo: {cont_feminino}")
print("=" * 30)
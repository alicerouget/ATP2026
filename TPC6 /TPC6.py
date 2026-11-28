dados_meteorologicos = [
    ((2022, 1, 20), 2, 16, 0),
    ((2022, 1, 21), 1, 13, 0.2),
    ((2022, 1, 22), 7, 17, 0.01),
]


def medias(tabMeteo):
    resultado = []
    for registo in tabMeteo:
        temperatura_media = (registo[1] + registo[2]) / 2
        par_data_media = (registo[0], temperatura_media)
        resultado.append(par_data_media)
    return resultado


def guardaTabMeteo(tabela, nome_arquivo):
    ficheiro = open(nome_arquivo, "w")
    for data_atual, tminima, tmaxima, chuva in tabela:
        ano, mes, dia_val = data_atual
        ficheiro.write(
            f"{ano}-{mes}-{dia_val}|{tminima}|{tmaxima}|{chuva}\n"
        )  # meter sempre barra no final
    ficheiro.close()
    return


def carregaTabMeteo(nome_arquivo):
    resultado = []
    ficheiro = open(nome_arquivo, "r")
    for linha in ficheiro:
        data_str, tminima, tmaxima, chuva_str = linha.split("|")
        ano, mes, dia_val = data_str.split("-")
        tuplo_meteorologico = (
            (int(ano), int(mes), int(dia_val)),
            float(tminima),
            float(tmaxima),
            float(chuva_str[:-1]),
        )  # [:-1] só vai até ao penultimo carater
        resultado.append(tuplo_meteorologico)
    ficheiro.close()
    return resultado


def minMin(tabMeteo):
    menor_temperatura = tabMeteo[0][1]
    for registo in tabMeteo:
        if registo[1] < menor_temperatura:
            menor_temperatura = registo[1]
    return menor_temperatura


def amplTerm(tabMeteo):
    resultado = []
    for data_atual, tminima, tmaxima, chuva in tabMeteo:
        amplitude_termica = tmaxima - tminima
        resultado.append((data_atual, amplitude_termica))
    return resultado


def maxChuva(tabMeteo):
    maior_precipitacao = tabMeteo[0][3]
    data_maxima_precipitacao = tabMeteo[0][0]
    for data_atual, tminima, tmaxima, chuva in tabMeteo:
        if chuva > maior_precipitacao:
            maior_precipitacao = chuva
            data_maxima_precipitacao = data_atual
    return (data_maxima_precipitacao, maior_precipitacao)


def diasChuvosos(tabMeteo, limiar):
    dias_acima_limite = []
    for data_atual, tminima, tmaxima, chuva in tabMeteo:
        if chuva > limiar:
            dias_acima_limite.append((data_atual, chuva))
    return dias_acima_limite


def maxPeriodoCalor(tabMeteo, limiar):
    contador_consecutivos = 0
    maximo_dias_consecutivos = 0
    for data_atual, tminima, tmaxima, chuva in tabMeteo:
        if chuva < limiar:
            contador_consecutivos = contador_consecutivos + 1
            if contador_consecutivos > maximo_dias_consecutivos:
                maximo_dias_consecutivos = contador_consecutivos
        else:
            contador_consecutivos = 0
    return maximo_dias_consecutivos


from matplotlib import pyplot as plt  # biblioteca


def grafTabMeteo(tabela):
    eixo_min = [tminima for data_atual, tminima, tmaxima, chuva in tabela]
    eixo_max = [tmaxima for data_atual, tminima, tmaxima, chuva in tabela]
    eixo_precipitacao = [chuva for data_atual, tminima, tmaxima, chuva in tabela]
    eixo_x = [
        f"{data_atual[0]}-{data_atual[1]}-{data_atual[2]}"
        for data_atual, *_ in tabela
    ]  # *_ para representar os outros elementos que para aqui n importam

    plt.plot(
        eixo_x, eixo_min, color="violet", marker="o", label="Tmin ºC"
    )  # criar um gráfico
    plt.plot(eixo_x, eixo_max, color="pink", marker="o", label="Tmax ºC")
    plt.title("Temperatura Mínima e Máxima")
    plt.legend()
    plt.grid(color="black")
    plt.show()

    plt.bar(
        eixo_x, eixo_precipitacao, color="yellow", label="Precipitação (mm)"
    )
    plt.title("Precipitação")
    plt.legend()
    plt.grid()
    plt.show()
    return


def menu(tabMeteo):
    opcao = -1
    while opcao != 0:
        print("1: Calcular a temperatura média de cada dia; ")
        print("2: Guardar a tabela metereológica num ficheiro;")
        print("3: Carregar a tabela metereológica de um ficheiro;")
        print("4: Calcular a temperatura mínima mais baixa registada na tabela")
        print(
            "5: Calcular a amplitude térmica (diferença entre a temperatura máxima e a temperatura mínima)\n de cada dia, dando como resultado uma lista de pares: [(data, amplitude)];"
        )
        print(
            "6: Calcular o dia em que a precipitação registada teve o seu valor máximo e indica esse valor, \n dando como resultado o par (data, valor)"
        )
        print(
            "7: Definir uma função que recebe uma tabela meteorológica e um limite `p` e retorna uma lista \n de pares [(data, precipitação)] correspondente aos dias em que a precipitação foi superior a `p`.; "
        )
        print(
            "8: Definir uma função que recebe uma tabela meteorológica e um limite `p` e retorna o maior\n número consecutivo de dias com precipitação abaixo desse limite. "
        )
        print(
            "9: Definir uma função que recebe uma tabela meteorológica e desenha os gráficos da temperatura\n mínima, máxima e de pluviosidade. "
        )
        print("0: Sair da Aplicação ")

        opcao = int(input("Seleciona uma das opções anteriores:"))

        if opcao == 1:
            print(medias(tabMeteo))

        elif opcao == 2:
            guardaTabMeteo(tabMeteo, "meteorologia.txt")

        elif opcao == 3:
            tabMeteo = carregaTabMeteo("meteorologia.txt")
            print(tabMeteo)

        elif opcao == 4:
            print(minMin(tabMeteo))

        elif opcao == 5:
            print(amplTerm(tabMeteo))

        elif opcao == 6:
            print(maxChuva(tabMeteo))

        elif opcao == 7:
            limiar = float(input("Limite de precipitação: "))
            print(diasChuvosos(tabMeteo, limiar))

        elif opcao == 8:
            limiar = float(input("Limite de precipitação: "))
            print(maxPeriodoCalor(tabMeteo, limiar))

        elif opcao == 9:
            grafTabMeteo(tabMeteo)

        elif opcao == 0:
            print("Sair da aplicação.")

        else:
            print("A opção não é válida.")


menu(dados_meteorologicos)

def make_pizza(*ingredientes,tamano="mediano"):

    print(tamano)
    for ingre in ingredientes:
        print("-" + ingre)

make_pizza("carbonara","barbacoa","hawaiana")
make_pizza("barbacoa","carbonara",tamano="pequeno")


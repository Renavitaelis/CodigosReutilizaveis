#===========INÍCIO DOS DADOS INICIAIS===========================================================================
dados = [
    ['Alfa-romero','156 Sport','gas',2,'conversível',111,4850,8.8,11.4,132000],
    ['Alfa-romero','145 Elegant','gas',2,'hatch',154,4900,8,10.9,132000],
    ['Audi','A4 Avant','gas',4,'wagon',110,5430,8,10.5,151360],
    ['Audi','A3 Turbo','flex',4,'sedan',140,5450,7.2,8.4,191000],
    ['Bmw','118iA','flex',2,'sedan',118,5800,9.7,12.2,131440],
    ['Bmw','120iA','gas',4,'sedan',120,5850,9.7,12.2,135400],
    ['Dodge','Dakota','gas',2,'hatch',145,4950,8,10.1,103712],
    ['Honda','Fit','flex',4,'wagon',76,6000,12.6,14.3,58360],
    ['Honda','City','flex',2,'sedan',100,5500,10.5,13.1,82760],
    ['Jaguar','E-Pace','gas',2,'sedan',262,4960,5.5,7.2,288000],
    ['Mazda','626 GT','diesel',4,'sedan',72,4200,13.1,16.4,146752],
    ['Mercedes-benz','180-D Van','diesel',4,'wagon',123,4350,9.3,10.5,225984],
    ['Mercedes-benz','180-D','diesel',2,'conversível',122,4350,9.3,10.5,225408],
    ['Mercedes-benz','CLA-180','gas',2,'conversível',155,4750,6.7,7.6,280448],
    ['Mitsubishi','3000 GT','gas',2,'hatch',145,5000,8,10.1,118952],
    ['Mitsubishi','ASX','gas',4,'sedan',88,5200,10.5,13.5,65512],
    ['Mitsubishi','Eclipse','flex',4,'sedan',116,5550,9.7,12.6,74232],
    ['Porsche','718 Boxster','gas',2,'hatch',143,5600,8,11.4,176144],
    ['Porsche','911 Carrera','gas',2,'sedan',207,5900,7.2,10.5,272224],
    ['Porsche','911 Carrera Cabriolet','gas',2,'conversível',208,5950,7.2,10.5,296224],
    ['Volvo','850 GLT','gas',4,'sedan',114,5400,9.7,11.8,103520],
    ['Volvo','S40','diesel',4,'sedan',106,4800,10.9,11.4,179760]
]
#================Fim Dos Dados Iniciais==========================================================================
#=============INÍCIO DAS FUNÇÕES, SEGUINDO A SEQUÊCIA DAS ESCOLHAS NO PROGRAMA PRINCIPAL=========================
def media(lista):
    k=0
    e=0
    m=0
    o=[]
    #Pegando o dado escolhido(nesse caso o 8 representa consumo em km/L na estrada):
    while k<len(lista):
        o.append(lista[k][8])
        k+=1
    #Somando os dados recém colhidos:
    while m<len(o):
        e+=o[m]
        m+=1
    #Finalmente, a média:
    e/=len(o)
    return e
def varianc(lista):
    o=[]
    k=0
    v=k
    a=v
    #Pegando o dado escolhido(nesse caso o 8 representa consumo em km/L na estrada):
    while k<len(lista):
        o.append(lista[k][8])
        k+=1
    #Começando outro loop, já que a equação precisa de vários elementos presentes na lista:
    while a<len(o):
        #dentro do parenteses já está o desvio, sem ser o padrão
        v+=(o[a]-media(lista))**2
        a+=1
    #Aqui está a variância propriamente dita
    v/=len(o)
    return v
def desviop(lista):
    #Essa função vai ser mais fácil se já tiver a variância
    #Por isso a criamos logo acima
    o=[]
    k=0
    dp=0
    #Pegando o dado escolhido(nesse caso o 8 representa consumo em km/L na estrada):
    while k<len(lista):
        o.append(lista[k][8])
        k+=1
    #Desvio padrão é a raiz quadrada da variância
    #Se tentar multiplicar isso ao somatório, o resultado não fará sentido ao nome
    dp=varianc(lista)**(1/2)
    return round(dp, 4)
def ordemRPM(lista):
    aux=0
    k=aux
    r=k
    p=r
    o=[]
    rpm=[]
    #Ordenando o dado escolhido(nesse caso o 6 representa RPM):
    while k<len(lista):
        o.append(lista[k][6])
        #Condição para ordenar:
        if len(o)>=2:
            #Para iniciar um loop do 0 e encontrar alguma discrepância, se houver:
            c=0
            while c<len(o) and c+1<len(o):
                if o[c+1]<o[c]:
                    aux=o[c+1]
                    aux1=c+1
                    #o contador é reiniciado para agora checar a lista inteira, antes era a localização do erro:
                    c=0
                    while c<len(o) and c+1<len(o):
                        if o[c]<aux and o[c+1]>aux:
                            #assim o número mais recente ficará na localização correta
                            o.remove(o[aux1])
                            o.insert((c+1),aux)
                            break
                        elif aux<o[c]:
                            #se o número mais recente for menor que todos os atuais
                            o.remove(o[len(o)-1])
                            o.insert(c,aux)
                            break
                        elif o[c]==aux:
                            #O sistema não removeria ou adicionaria, se isso não fosse feito duas vezes em caso de igualdade
                            o.remove(o[len(o)-1])
                            o.remove(o[len(o)-1])
                            o.insert(c,aux)
                            o.insert(c,aux)
                            break
                        elif o[c+1]==aux:
                            #Há dois casos de igualdade, portanto, repete-se o processo acima
                            o.remove(o[len(o)-1])
                            o.remove(o[len(o)-1])
                            o.insert(c+1,aux)
                            o.insert(c+1,aux)
                            break
                        else:
                            c+=1
                c+=1
        k+=1
    #Ordenando a lista inteira a partir de um dado
    while r<len(lista) and p<len(lista):
        #dessa forma sempre estará dentro dos limites da lista
        if o[p]==lista[r][6]:
            rpm.append(lista[r])
            r=-1
            p+=1
        r+=1
    return rpm
def maiores(lista):
    #Diferente da lista acima e abaixo dessa, essa aqui tem muitas repetições de vários tipos
    #o que forçou o código a ter um tamanho maior que os seus "irmãos"
    aux=0
    k=aux
    p=k
    r=p
    i=r
    o=[]
    maioc=[]
    #Ordenando o dado escolhido(nesse caso o 7 representa consumo em km/L na cidade):
    while k<len(lista):
        o.append(lista[k][7])
        #Condição para ordenar:
        if len(o)>=2:
            #Para iniciar um loop do 0 e encontrar alguma discrepância, se houver:
            c=0
            while c<len(o) and c+1<len(o):
                if o[c+1]<o[c]:
                    aux=o[c+1]
                    aux1=c+1
                    #o contador é reiniciado para agora checar a lista inteira, antes era a localização do erro:
                    c=0
                    while c<len(o) and c+1<len(o):
                        if o[c]<aux and o[c+1]>aux:
                            #dessa forma o número mais recente ficará na localização correta
                            o.remove(o[aux1])
                            o.insert((c+1),aux)
                            break
                        elif aux<o[c]:
                            #se o número mais recente for menor que todos os atuais
                            o.remove(o[len(o)-1])
                            o.insert(c,aux)
                            break
                        elif o[c]==aux:
                            #O sistema não remove ou adiciona, se houver igualdade
                            o.remove(o[len(o)-1])
                            o.remove(o[len(o)-1])
                            o.insert(c,aux)
                            o.insert(c,aux)
                            break
                        elif o[c+1]==aux:
                            #Há dois casos de igualdade, portanto, repete-se o processo acima
                            #vamos precisar fazer uma sequência pra cada tipo de repetição
                            #Se não for feito isso, a lista nunca termina
                            if aux==8:
                                if len(o)==7:
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    break
                                elif len(o)==15:
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    break
                                elif len(o)==18:
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    break
                            elif aux==9.7:
                                if len(o)==17:
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    break
                                elif len(o)==21:
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    break
                            elif aux==7.2:
                                if len(o)==20:
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    break
                                else:
                                    o.remove(o[len(o)-1])
                                    o.remove(o[len(o)-1])
                                    o.insert(c+1,aux)
                                    o.insert(c+1,aux)
                                    break
                            else:
                                o.remove(o[len(o)-1])
                                o.remove(o[len(o)-1])
                                o.insert(c+1,aux)
                                o.insert(c+1,aux)
                                break
                        else:
                            #Se não acontecer nada, está tudo certo, só continuar
                            c+=1
                            #Esse c é para achar a posição correta de posicionamento
                c+=1
                #Esse c é para adicionar elementos e achar a posição deles
        k+=1
    #Ordenando a lista inteira a partir de um dado
    while r<22 and p<22:
        #22 é a quantidade de listas em "dados"
        if o[p]==lista[r][7]:
            maioc.append(lista[r])
            lista.remove(lista[r])
            r=-1
            p+=1
        r+=1
    #Pegando os 5 maiores:
    while len(maioc)!=5:
        maioc.remove(maioc[i])
    return maioc
def menores(lista):
    aux=0
    k=aux
    p=k
    r=p
    o=[]
    prec=[]
    #Ordenando o dado escolhido(nesse caso o 9 representa Preço):
    while k<len(lista):
        o.append(lista[k][9])
        #Condição para ordenar:
        if len(o)>=2:
            #Para iniciar um loop do 0 e encontrar alguma discrepância, se houver:
            c=0
            while c<len(o) and c+1<len(o):
                if o[c+1]<o[c]:
                    aux=o[c+1]
                    aux1=c+1
                    #o contador é reiniciado para agora checar a lista inteira, antes era a localização do erro:
                    c=0
                    while c<len(o) and c+1<len(o):
                        if o[c]<aux and o[c+1]>aux:
                            #assim o número mais recente ficará na localização correta
                            o.remove(o[aux1])
                            o.insert((c+1),aux)
                            break
                        elif aux<o[c]:
                            #se o número mais recente for menor que todos os atuais
                            o.remove(o[len(o)-1])
                            o.insert(c,aux)
                            break
                        elif o[c]==aux:
                            #O sistema não remove ou adiciona, se isso não for feito em caso de igualdade
                            #Por isso é necessário remover todos os iguais e então adicionar na ordem certa
                            o.remove(o[len(o)-1])
                            o.remove(o[len(o)-1])
                            o.insert(c,aux)
                            o.insert(c,aux)
                            break
                        elif o[c+1]==aux:
                            #Há dois casos de igualdade, portanto, repete-se o processo acima
                            o.remove(o[len(o)-1])
                            o.remove(o[len(o)-1])
                            o.insert(c+1,aux)
                            o.insert(c+1,aux)
                            break
                        else:
                            c+=1
                c+=1
        k+=1
    #Ordenando a lista inteira a partir de um dado
    while r<len(lista) and p<len(lista):
        #dessa forma sempre estará dentro dos limites da lista
        #(em casos de seleção, usamos 22, já que retiramos o elemento escolhido, para não repetir o mesmo)
        if o[p]==lista[r][9]:
            prec.append(lista[r])
            r=-1
            p+=1
        r+=1
        #Como são os 5 menores, paramos aqui
        if len(prec)==5:
            break
    return prec
def qtde(lista):
    c=0
    h=c
    w=h
    s=h
    k=s
    #Pegando o dado escolhido(nesse caso o 8 representa consumo em km/L na estrada):
    while k<22:
        if lista[k][4]=='conversível':
            c+=1
        elif lista[k][4]=='hatch':
            h+=1
        elif lista[k][4]=='wagon':
            w+=1
        else:
            s+=1
        k+=1
    r=[c,' conversíveis',h,' hatch',w,' wagon e ',s,' sedan']
    return r
def modelo(lista):
    k=0
    while True:
        try:
            #Isso vai te fazer entrar num loop que só para quando você quer
            print('\nVai ter que digitar o nome do modelo respeitando espaços, letras maiúsculas e minúsculas')
            print('Se uma letra ou número estiver errado(a) ou faltando, não seremos capazes de encontrar')
            print('Mas se quiser ir por tentativa e erro, fique a vontade\n')
            m=input('Qual modelo procura?(se quiser parar, digite "enter") ')
            while k<22:
                if m==lista[k][1]:
                    #Não tente atribuir um valor à uma variável e tentar sair do loop
                    #Ela deixará de existir antes de sair 
                    print('\n\n',lista[k],'\n\n')
                k+=1
            if m=='':
                m=('Okay')
                break
            #Para garantir que a busca aconteça, resetamos o contador
            k=0
        except:
            continue
def mostrar(lista):
    #Há casos específicos que vão precisar de uma boa aparência para bom entendimento
    k=0
    while k<len(lista):
        print(lista[k])
        k+=1
#=============FIM DAS FUNÇÕES, SEGUINDO A SEQUÊCIA DAS ESCOLHAS NO PROGRAMA PRINCIPAL=========================
#==============================PROGRAMA PRINCIPAL======================================================================
while True:
    try:
        #Menu de escolhas para o úsuario :)
        print('\n\n')
        print('1. Apresentação do desvio padrão de consumo(km/L) na estrada')
        print('2. Apresentação dos veículos ordenados segundo RPM')
        print('3. Apresentação dos 5 veículos com os maiores valores de consumo(km/L) na cidade')
        print('4. Apresentação dos 5 veículos com os menores valores de preço')
        print('5. Apresentação da quantidade de carros para cada tipo de estilo')
        print('6. Exibir os todos os dados de um veículo fornecendo o nome do modelo')
        print('0. Parar')
        e=int(input('Qual opção você deseja? '))
        while e<0 or e>6:
            print('Número inválido')
            e=int(input('Qual opção você deseja? '))
        if e==1:
            print('\n',desviop(dados))
        elif e==2:
            print('\n')
            mostrar(ordemRPM(dados))
        elif e==3:
            print('\n')
            mostrar(maiores(dados))
        elif e==4:
            print('\n')
            mostrar(menores(dados))
        elif e==5:
            print('\n')
            print(qtde(dados))
        elif e==6:
            modelo(dados)
        else:
            print('Foi um prazer servilo(a) :)')
            break    
    except(ValueError):
        print('Não é um número, tente de novo')
    except:
        #Basicamente qualquer erro que não venha do teclado, como "parada forçada", por exemplo
        break
#=================================Fim=============================================================
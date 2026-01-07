# O Véu sobre Montmartre
import time

def o_veu_sobre_montmartre():
    # Introdução
    print("\n*** O Véu sobre Montmartre ***")
    print("Paris, 1820. A cidade é um ossário de pedra e pecados, onde o nevoeiro mastiga a luz e os segredos apodrecem como carne esquecida. Sob arcos de pedra que exsuda sangue, a sociedade dança sobre túmulos, ignorando o cheiro de podridão que sobe das ruas. A razão é uma faca enferrujada contra sombras que riem com presas.")
    time.sleep(1)
    print("Você é um detetive particular, um cão expulso da luz, amaldiçoado por cavar verdades que Paris quer enterrar. Sua mente, outrora afiada por lógica, rejeitava contos de demônios e espectros. Mas seus métodos — profanos, quase obscenos — fizeram de você um leproso social. Nobres te chiam de charlatão, a polícia cospe seu nome, e mendigos te evitam como a peste. Você vive num sótão onde o vento uiva como almas torturadas, preso à sua obsessão, pois sabe que a verdade sangra.")
    print("Numa noite afogada em chuva que cheira a ferro, um mensageiro entrega uma carta selada com cera negra, suas mãos tremendo como se tocassem a morte. Monsieur Lafayette, um nobre de olhos cavados e voz partida, implora sua presença em sua mansão, onde lustres de ossos rangem e retratos choram sangue coagulado.")
    time.sleep(1)
    nome = input("Digite o nome do seu detetive: ").strip().capitalize() or "Detetive"
    print(f"'Por favor, {nome}, você é minha última esperança', Lafayette geme, caindo de joelhos. Ele fala de Claire Dubois, uma prostituta que se dizia atriz no Teatro des Ombres. Seu corpo foi achado num beco, pálido como osso, pescoço rasgado por marcas que riem da lógica. 'Não foi humano', ele sussurra, lágrimas cortando sua face como lâminas. A polícia debocha — 'outra rameira morta por um bêbado', dizem. A sociedade gargalha, jogando Claire no lixo, sua vida menos que uma moeda furada. Mas Lafayette, com desespero que fede a segredos, insiste: 'Há algo profano, {nome}. Algo que caça na escuridão.'")
    time.sleep(1)
    print(f"Você, {nome}, carrega o desprezo de Paris como uma chaga. Como Claire, é um descartado, um cão farejando verdades podres. Sua mente lógica resiste às palavras de Lafayette, mas uma dúvida rasteja como vermes: e se a razão for apenas um grito no vazio? Você aceita o caso, não por piedade, mas porque onde há sangue, há respostas — e elas sempre custam carne.")
    input("\nPressione Enter para descer ao abismo de Paris...")

    # Estado do jogador
    pistas = {"lenço": False, "diário": False, "símbolo": False, "visão": False, "tomo_proibido": False}
    aliados = []
    sanidade = 3  
    inventario = []
    sabe_da_ordem = False 
    sabe_motivo_ordem = False 

    # Função para gerenciar inventário
    def adicionar_item(item, inventario, sabe_da_ordem, nome):
        monologos = {
            "lenço": f"'A.V.'... Um nome, talvez o lobo que comanda esses carniceiros. Este lenço é um fio no escuro.'",
            "diário": f"Palavras de Claire, ensopadas de terror. Este diário pode rasgar o véu desse mal, se eu não apodrecer antes.'" if not sabe_da_ordem else f"Palavras de Claire, ensopadas de terror. Este diário pode cortar o véu da Ordem, se eu não apodrecer antes.'",
            "pingente": f"Este símbolo pulsa como um coração morto. Pode me salvar, ou me marcar como carniça.'",
            "amuleto": f"Um frio profano, como túmulos abertos. Este amuleto pode calar as vozes que rasgam minha mente.'",
            "tomo_proibido": f"Este tomo cheira a sangue seco e segredos que devoram almas. Pode ser minha arma, ou minha danação.'" if not sabe_da_ordem else f"Este tomo cheira a sangue seco e segredos que devoram almas. Pode ser minha arma contra a Ordem, ou minha danação.'",
            "faca": f"Uma lâmina amaldiçoada, sedenta. Pode me proteger, ou beber minha alma se eu a usar.'",
            "chave": f"Uma chave para portas que sangram. Pode abrir caminhos, ou me trancar com os mortos.'"
        }
        if len(inventario) < 3:
            inventario.append(item)
            print(f"\n{nome}, você guarda o {item}. **Monólogo**: {monologos[item]}")
            time.sleep(1)
        else:
            print(f"\n{nome}, seu inventário está cheio. Descarte um item para pegar o {item}.")
            print("Itens atuais:", inventario)
            descartar = input("Digite o item a descartar (ou 'nenhum' para não pegar): ").lower()
            if descartar in inventario:
                inventario.remove(descartar)
                inventario.append(item)
                print(f"Você descarta {descartar} e pega o {item}. **Monólogo**: {monologos[item]}")
                time.sleep(1)
            else:
                print("Você decide não pegar o item.")
        return inventario

    # Função para verificar sanidade baixa
    def verificar_sanidade(cena, sanidade):
        if sanidade <= 1:
            sanidade_baixa = {
                "rua_teatro": f"Seus olhos enxergam vermes rastejando nas sombras, onde só há pedra fria.",
                "beco": f"Sua mão treme, sentindo sangue quente onde só há ar fétido.",
                "mendigo": f"Você ouve sua própria voz rindo nas sombras, mas sua boca está fechada.",
                "entrada_teatro": f"Seus dentes rangem, como se mastigassem ossos que não estão lá.",
                "porta_selada": f"Seu reflexo na janela sangra, mas você não está ferido... ainda.",
                "camarim": f"Você sente vermes sob a pele, rindo enquanto rasgam sua carne.",
                "cemiterio": f"O chão sussurra seu nome, como se os mortos te chamassem para baixo.",
                "vulto": f"Seus pulmões inspiram cinzas, como se você já fosse um cadáver queimado.",
                "vidente": f"Seus dedos coçam para arrancar os olhos, para não ver o que não está lá.",
                "padre": f"Você cheira sua própria carne podre, como se já estivesse morto no altar.",
                "subsolo_entrada": f"Seus pés sentem o chão pulsar, como um coração que não é o seu.",
                "altar": f"Você vê seu rosto nos espelhos, mas ele ri com presas que não são suas.",
                "sala_ritual": f"Sua língua saboreia sangue, mas sua boca está seca como osso.",
                "margot": f"Você ouve Claire gritando seu nome, mas só há silêncio na viela.",
                "mansao": f"Seus ossos doem, como se a mansão quisesse esmagá-los em pó.",
                "arquivos": f"Suas mãos sentem papel pulsar, como se lesse carne viva.",
                "subsolo_final": f"Você vê suas próprias mãos rasgando sua carne, mas elas estão paradas.",
                "confronto": f"Sua voz ecoa dentro do crânio, gritando para fugir enquanto você avança."
            }
            print(sanidade_baixa.get(cena, "Sua mente sangra, vendo coisas que não podem ser reais."))
            time.sleep(1)
        return ""

    # Cena 1: Ruas escuras
    def cena_rua_teatro(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Lafayette apontou o Teatro des Ombres como o último lugar onde Claire foi vista viva. Você atravessa as ruas de Paris, o nevoeiro lambendo sua pele como uma língua faminta, guiado pela promessa de respostas no local onde ela caiu.")
        print(f"\n**Ambiente**: As ruas são um ossário fétido, onde gárgulas de pedra com olhos cavados parecem devorar o luar. Arcos de pedra, esculpidos com anjos de asas quebradas, exsuda um muco negro que cheira a podridão.")
        time.sleep(1)
        print(f"Você encontra o beco que Lafayette descreveu, o chão manchado de sangue seco que parece formar olhos te encarando. Uma mulher jaz num canto, pescoço rasgado até os ossos, carne murcha como couro seco, olhos abertos em um grito eterno — outra vítima do mal que caça Paris.")
        time.sleep(1)
        print(verificar_sanidade("rua_teatro", sanidade))
        print(f"\n{nome}, o Teatro des Ombres brilha como um altar de pecados. **Monólogo**: 'Este corpo é como o de Claire, marcado por algo que ri da lógica. Devo encontrar o rastro desse predador, começando onde ela morreu.'")
        print("1. Investigar o beco\n2. Falar com o mendigo\n3. Entrar no teatro")
        escolha = input("Digite sua escolha (1, 2 ou 3): ").strip()
        if escolha == "1":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "beco"
        elif escolha == "2":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "mendigo"
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "entrada_teatro"
        else:
            print("Escolha inválida. O nevoeiro corta sua voz...")
            time.sleep(1)
            return cena_rua_teatro(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 2: Beco
    def cena_beco(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Você segue o rastro de sangue seco que Lafayette mencionou, levando ao beco onde Claire foi encontrada. O ar fica mais pesado, como se Paris quisesse te engolir.")
        print(f"\n**Ambiente**: O beco é uma garganta de pedra, muros esculpidos com santos mutilados, suas faces chorando sangue coagulado. Gárgulas de pedra, presas pingando um líquido que fede a morte, parecem esperar sua fraqueza.")
        time.sleep(1)
        print(f"Você vê pegadas frescas na lama, levando a um corpo contra a parede — um homem, pescoço rasgado até o osso, carne seca como pergaminho, vermes rastejando em seus olhos abertos. O assassino esteve aqui, e recente.")
        time.sleep(1)
        print(verificar_sanidade("beco", sanidade))
        print(f"\n{nome}, você acha uma faca quebrada, um lenço com 'A.V.', e pegadas que levam a uma porta selada. **Monólogo**: 'Outro corpo, igual a Claire. Essas marcas não são de um homem, mas de algo que rasga gargantas por prazer. Esse lenço pode apontar o culpado.'")
        time.sleep(1)
        print("1. Examinar a faca\n2. Guardar o lenço\n3. Seguir as pegadas")
        escolha = input("Digite sua escolha (1, 2 ou 3): ").strip()
        if escolha == "1":
            print(f"\n{nome}, o sangue na faca forma rostos que gritam seu nome. Um vulto rasga as sombras, devorando sua carne até os ossos.")
            time.sleep(2)
            print("**Fim de jogo: Engolido pelo abismo.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "2":
            inventario = adicionar_item("lenço", inventario, sabe_da_ordem, nome)
            pistas["lenço"] = True
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "porta_selada"
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "porta_selada"
        else:
            print("Escolha inválida. O sangue no chão sussurra...")
            time.sleep(1)
            return cena_beco(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 3: Mendigo
    def cena_mendigo(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Um borrão de movimento no beco te alerta para um mendigo encolhido sob um arco, seus olhos arregalados como se tivesse visto o diabo. Ele pode saber algo sobre o que aconteceu com Claire.")
        print(f"\n**Ambiente**: Sob um arco de pedra esculpido com demônios de olhos vazios, o cenário é um altar de ossos profanados. Gárgulas de pedra, suas bocas pingando um líquido que cheira a sepulcro, parecem julgar sua alma.")
        time.sleep(1)
        print(f"Perto do mendigo, você vê uma jovem morta, pescoço rasgado até a espinha, carne murcha com vermes se mexendo. Ela foi deixada aqui, como um aviso para quem se aproxima demais da verdade.")
        time.sleep(1)
        print(verificar_sanidade("mendigo", sanidade))
        print(f"\n{nome}, Pierre, o mendigo, treme como um cão. 'Eles caçam, {nome}. Nobres que devoram os descartados.' **Monólogo**: 'Pierre viu algo, talvez quem matou Claire. Devo arrancar respostas dele, ou esse rastro esfria.'")
        print("1. Oferecer dinheiro\n2. Perguntar sobre o teatro\n3. Examinar o símbolo")
        escolha = input("Digite sua escolha (1, 2 ou 3): ").strip()
        if escolha == "1":
            print(f"\n{nome}, Pierre agarra a moeda. 'Eles bebem a vida, deixam cascas.' Ele foge, mas é achado morto, pescoço rasgado, olhos comidos por vermes.")
            time.sleep(1)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "cemiterio"
        elif escolha == "2":
            print(f"\n{nome}, Pierre aponta o teatro. 'Porta secreta nos fundos. Eles farejam quem não pertence.'")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "porta_selada"
        elif escolha == "3":
            print(f"\n{nome}, o símbolo é uma cruz retorcida, sangrando um líquido que cheira a carne podre. Sua alma se contorce.")
            time.sleep(1)
            pistas["símbolo"] = True
            if "amuleto" in inventario:
                print("O amuleto brilha, calando as vozes que rasgam sua mente.")
                inventario.remove("amuleto")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "cemiterio"
            else:
                sanidade -= 1
                if sanidade <= 0:
                    print("**Fim de jogo: Mente despedaçada.**")
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                else:
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "cemiterio"
        else:
            print("Escolha inválida. As pedras gargalham...")
            time.sleep(1)
            return cena_mendigo(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 4: Entrada no teatro
    def cena_entrada_teatro(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: O teatro é o último lugar onde Claire se apresentou, segundo Lafayette. Você se veste como um nobre, o capuz escondendo seu rosto, e cruza as portas, o cheiro de cera e sangue te guiando.")
        print(f"\n**Ambiente**: O Teatro des Ombres é um santuário corrompido, com arcos de pedra esculpidos com demônios devorando anjos, suas faces chorando sangue seco. Vitrais mostram gargantas rasgadas, o vidro pingando um líquido que fede a morte.")
        time.sleep(1)
        print(f"Num canto, você vê um nobre morto, pescoço rasgado, carne seca como cinzas, vermes rastejando em seus olhos abertos. Alguém o matou aqui, talvez por saber demais.")
        time.sleep(1)
        print(verificar_sanidade("entrada_teatro", sanidade))
        print(f"\n{nome}, você entra disfarçado. Nobres dançam, olhos brilhando como lobos famintos. **Monólogo**: 'Este lugar fede a segredos. Claire esteve aqui, e esse corpo prova que o assassino também.'")
        print("1. Ouvir a conversa\n2. Procurar o camarim\n3. Descer a escadaria")
        escolha = input("Digite sua escolha (1, 2 ou 3): ").strip()
        if escolha == "1":
            print(f"\n{nome}, um nobre fala de 'colheita'. Ele te vê, olhos de predador, e sua carne é rasgada até os ossos.")
            time.sleep(2)
            print("**Fim de jogo: Presa do banquete.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "2":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "camarim"
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        else:
            print("Escolha inválida. Os vitrais gritam seu nome...")
            time.sleep(1)
            return cena_entrada_teatro(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 5: Porta selada
    def cena_porta_selada(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Pierre mencionou uma porta secreta nos fundos do teatro, usada por aqueles que 'não pertencem'. Você segue um beco lateral, o chão molhado de um líquido que cheira a podridão, até encontrar a entrada selada.")
        print(f"\n**Ambiente**: A porta é um portal de pedra, esculpida com anjos caídos, suas faces gritando, mãos arrancadas pingando sangue seco. Símbolos pulsantes brilham, sangrando um líquido que forma rostos rindo no chão.")
        time.sleep(1)
        print(f"Você nota um jovem morto contra a parede, pescoço rasgado, carne murcha como couro, olhos abertos com vermes rastejando. Ele tentou entrar, e pagou com a vida.")
        time.sleep(1)
        print(verificar_sanidade("porta_selada", sanidade))
        print(f"\n{nome}, o ar corta como uma lâmina enferrujada. **Monólogo**: 'Mais um corpo, marcado como Claire. Esta porta guarda respostas, mas também morte.'")
        time.sleep(1)
        print("1. Arrombar a porta\n2. Entrar pela janela\n3. Buscar outra entrada\n4. Examinar os símbolos")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            if "chave" in inventario:
                print(f"\n{nome}, você usa a chave. A porta range, revelando o subsolo fétido.")
                inventario.remove("chave")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
            else:
                print(f"\n{nome}, você força a porta. Sombras com presas te rasgam, sua carne virando cinzas.")
                time.sleep(2)
                print("**Fim de jogo: Devorado.**")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "2":
            print(f"\n{nome}, você escala a janela, cortando-se. Seu sangue dança no ar, rindo.")
            time.sleep(1)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        elif escolha == "3":
            print(f"\n{nome}, guardas com olhos mortos te expulsam como carniça.")
            print(f"**Monólogo**: 'Fui idiota. Caminhei direto para as garras deles, e agora estou fora. Mas o nevoeiro pulsa, como se o tempo pudesse voltar e rir da minha carne...'")
            time.sleep(1)
            print("**Fim de jogo: Caçada terminada.**")
            print("1. Tentar novamente (o tempo recua)\n2. Aceitar o destino")
            retry = input("Digite sua escolha (1 ou 2): ").strip()
            if retry == "1":
                print("O nevoeiro pulsa com risos profanos, e o tempo recua, como se Paris cuspisse sua alma de volta.")
                time.sleep(1)
                return cena_porta_selada(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)
            else:
                print("Você aceita seu destino, apodrecendo nas sombras de Paris.")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "4":
            print(f"\n{nome}, os símbolos mostram Claire rasgada, rindo com sangue. Sua mente se parte.")
            time.sleep(1)
            if "amuleto" in inventario:
                print("O amuleto brilha, calando as vozes que rasgam sua alma.")
                inventario.remove("amuleto")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
            else:
                sanidade -= 1
                if sanidade <= 0:
                    print("**Fim de jogo: Mente dissolvida.**")
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                else:
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        else:
            print("Escolha inválida. O sangue no chão rosna...")
            time.sleep(1)
            return cena_porta_selada(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 6: Camarim
    def cena_camarim(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: No teatro, um bilhete rasgado com o nome de Claire aponta para seu camarim, escondido nos corredores dos fundos. Você segue, o eco de risos distantes te perseguindo.")
        print(f"\n**Ambiente**: O camarim de Claire é um túmulo de pedra, com espelhos moldados por demônios de olhos cavados, suas bocas pingando sangue seco. Velas derretidas formam rostos gritando, o ar cheirando a carne queimada e podridão.")
        time.sleep(1)
        print(f"Um baú quebrado revela uma garota, pescoço rasgado até os ossos, carne murcha com vermes rastejando. Ela foi escondida aqui, talvez por saber algo sobre Claire.")
        time.sleep(1)
        print(verificar_sanidade("camarim", sanidade))
        print(f"\n{nome}, você acha um diário e um pingente. **Monólogo**: 'Outra vítima, tão próxima de Claire. Este diário pode revelar o que ela sabia.'")
        print("1. Ler o diário\n2. Tocar o espelho\n3. Descer ao subsolo\n4. Pegar o pingente")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            inventario = adicionar_item("diário", inventario, sabe_da_ordem, nome)
            pistas["diário"] = True
            sabe_da_ordem = True
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        elif escolha == "2":
            print(f"\n{nome}, o espelho mostra Claire: 'Eles me beberam!' Sua mente se dissolve em risos profanos.")
            time.sleep(2)
            print("**Fim de jogo: Loucura.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        elif escolha == "4":
            inventario = adicionar_item("pingente", inventario, sabe_da_ordem, nome)
            pistas["símbolo"] = True
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        else:
            print("Escolha inválida. O espelho sussurra seu nome...")
            time.sleep(1)
            return cena_camarim(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 7: Cemitério
    def cena_cemiterio(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Pierre mencionou um cemitério onde 'os mortos falam', um lugar onde ele viu vultos após o assassinato de Claire. Você segue, o vento carregando um fedor de podridão.")
        print(f"\n**Ambiente**: O cemitério é um labirinto de túmulos de pedra, com gárgulas de presas pingando um líquido que fede a morte, suas faces de pedra parecendo rir. Lápides esculpidas com santos torturados sangram um líquido viscoso.")
        time.sleep(1)
        print(f"Entre as lápides, você encontra três corpos — um velho, uma criança, uma mulher, pescoços rasgados até os ossos, carne murcha com vermes. Eles foram deixados aqui, como oferendas a algo profano.")
        time.sleep(1)
        print(verificar_sanidade("cemiterio", sanidade))
        print(f"\n{nome}, um vulto dança nas sombras. **Monólogo**: 'Mais mortos, todos marcados. Este cemitério é um altar para esse mal. Devo encontrar quem fez isso.'")
        time.sleep(1)
        print("1. Entrar na cripta\n2. Perseguir o vulto\n3. Visitar Madame Isabelle\n4. Examinar a lápide")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            print(f"\n{nome}, a cripta é um matadouro. Encapuzados te sacrificam, seu sangue bebido pelo chão.")
            time.sleep(2)
            print("**Fim de jogo: Colhido.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "2":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "vulto"
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "vidente"
        elif escolha == "4":
            print(f"\n{nome}, a lápide sangra 'Claire'. Uma mão de pedra te agarra, ossos rangendo.")
            time.sleep(1)
            if "pingente" in inventario:
                print("O pingente brilha, calando as vozes que rasgam sua mente.")
                inventario.remove("pingente")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "vidente"
            else:
                sanidade -= 1
                if sanidade <= 0:
                    print("**Fim de jogo: Mente reclamada.**")
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                else:
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "vidente"
        else:
            print("Escolha inválida. As lápides riem...")
            time.sleep(1)
            return cena_cemiterio(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 8: Vulto
    def cena_vulto(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: O vulto no cemitério some entre as lápides, mas deixa pegadas de sangue seco. Você o segue, o coração batendo como se a própria terra te caçasse.")
        print(f"\n**Ambiente**: Entre túmulos de pedra onde anjos esculpidos choram sangue seco, o nevoeiro forma presas que mordem sua alma. Gárgulas de pedra, suas presas pingando um líquido fétido, parecem esperar sua queda.")
        time.sleep(1)
        print(f"Você encontra um comerciante morto contra uma lápide, pescoço rasgado, carne seca como cinzas, olhos abertos com vermes rastejando. O vulto esteve aqui, marcando sua presa.")
        time.sleep(1)
        print(verificar_sanidade("vulto", sanidade))
        print(f"\n{nome}, o vulto é Victor Renault. 'Eles ceifa como trigo', ele diz, olhos desviando. **Monólogo**: 'Victor sabe algo, mas mente. Ele pode me levar ao assassino, ou à minha cova.'")
        print("1. Confiar em Victor\n2. Confrontar Victor\n3. Visitar Madame Isabelle\n4. Procurar marcas")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            print(f"\n{nome}, Victor promete ajudar. Depois, é achado morto, pescoço rasgado, carne comida por vermes.")
            time.sleep(1)
            aliados.append("Victor")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "vidente"
        elif escolha == "2":
            print(f"\n{nome}, você confronta Victor. Ele sorri, sua lâmina corta sua carne até os ossos.")
            time.sleep(2)
            print("**Fim de jogo: Traído.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "vidente"
        elif escolha == "4":
            print(f"\n{nome}, pegadas de sangue seco levam à cripta, cheirando a podridão.")
            time.sleep(1)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "cemiterio"
        else:
            print("Escolha inválida. As sombras gargalham...")
            time.sleep(1)
            return cena_vulto(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 9: Vidente
    def cena_vidente(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Victor mencionou Madame Isabelle, uma vidente que 'vê além do véu'. Você segue rumores até sua casa, o ar carregado de um fedor que não explica.")
        print(f"\n**Ambiente**: A casa de Madame Isabelle é uma ruína de pedra, com vitrais quebrados mostrando santos devorados por sombras, o vidro pingando sangue seco. Velas derretem em rostos gritando, e ossos adornam as paredes como altares de carne podre.")
        time.sleep(1)
        print(f"Num canto, uma idosa morta jaz, pescoço rasgado, carne murcha com vermes rastejando. Ela foi silenciada, talvez por saber demais.")
        time.sleep(1)
        print(verificar_sanidade("vidente", sanidade))
        print(f"\n{nome}, Isabelle murmura: 'Claire sangra na escuridão, {nome}.' Ela revela a Ordem, um culto que ceifa vidas para a eternidade.")
        sabe_da_ordem = True
        print(f"**Monólogo**: 'A Ordem... Então é isso que devora Paris. Isabelle pode ser minha chave, ou minha sentença.'")
        time.sleep(1)
        print("1. Pedir uma visão\n2. Perguntar sobre a Ordem\n3. Visitar o Padre Étienne\n4. Pegar o amuleto")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            print(f"\n{nome}, Isabelle invoca Claire, mutilada, rindo com sangue jorrando. Sua mente se dissolve em gritos.")
            time.sleep(2)
            print("**Fim de jogo: Visão consome.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "2":
            print(f"\n{nome}, Isabelle: 'A Ordem ceifa para a eternidade. Armand é o pastor.'")
            time.sleep(1)
            pistas["visão"] = True
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "padre"
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "padre"
        elif escolha == "4":
            inventario = adicionar_item("amuleto", inventario, sabe_da_ordem, nome)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "padre"
        else:
            print("Escolha inválida. As velas se apagam, rindo...")
            time.sleep(1)
            return cena_vidente(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 10: Padre Étienne
    def cena_padre(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Isabelle mencionou o Padre Étienne, que sabe de 'predadores que roubam almas'. Você segue até sua igreja, o sino ecoando como um lamento.")
        print(f"\n**Ambiente**: A igreja de Étienne é um santuário profanado, com arcos esculpidos com demônios rastejantes, suas faces pingando sangue seco. Gárgulas de pedra, bocas congeladas em blasfêmias, parecem sugar o ar.")
        time.sleep(1)
        print(f"No altar, um monge morto jaz, pescoço rasgado, carne seca como cinzas, olhos abertos com vermes. A Ordem o matou para calar seus segredos.")
        time.sleep(1)
        print(verificar_sanidade("padre", sanidade))
        print(f"\n{nome}, Étienne fala de 'predadores que roubam almas' e um tomo proibido. **Monólogo**: 'A Ordem matou aqui. Étienne pode me armar contra eles, ou me entregar.'")
        print("1. Pedir o tomo\n2. Questionar Étienne\n3. Retornar ao teatro\n4. Examinar o altar")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            print(f"\n{nome}, Étienne entrega o tomo proibido, seus olhos cheios de pavor. **Monólogo**: 'Este tomo é uma arma, mas também uma maldição. Devo usá-lo com cuidado.'")
            inventario = adicionar_item("tomo_proibido", inventario, sabe_da_ordem, nome)
            pistas["tomo_proibido"] = True
            print("1. Ler o tomo agora\n2. Guardar e continuar")
            tomo_escolha = input("Digite sua escolha (1 ou 2): ").strip()
            if tomo_escolha == "1":
                print(f"\n{nome}, você abre o tomo. Palavras em sangue seco revelam que a Ordem consome o sangue de suas vítimas para cumprir uma promessa de jovialidade eterna, roubando a vitalidade dos mortais em rituais profanos para seus membros. Visões de rostos jovens e imortais rindo em meio a pilhas de corpos drenados rasgam sua mente. **Monólogo**: 'Então é isso que os move... uma busca vil por juventude eterna, paga com o sangue dos inocentes. Minha alma treme com esse conhecimento.'")
                time.sleep(1)
                sabe_motivo_ordem = True
                if "amuleto" in inventario:
                    print("O amuleto brilha, calando as vozes que devoram sua alma.")
                    inventario.remove("amuleto")
                else:
                    sanidade -= 1
                    if sanidade <= 0:
                        print("**Fim de jogo: Tomo devora.**")
                        return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
            else:
                print(f"\n{nome}, você guarda o tomo sem abri-lo. **Monólogo**: 'Ainda não estou pronto para enfrentar o que ele esconde.'")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        elif escolha == "2":
            print(f"\n{nome}, Étienne te acusa de herege. Fanáticos te arrastam, seus ossos triturados.")
            time.sleep(2)
            print("**Fim de jogo: Julgado.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        elif escolha == "4":
            print(f"\n{nome}, no altar, você acha uma faca ritual, pingando sangue seco.")
            time.sleep(1)
            inventario = adicionar_item("faca", inventario, sabe_da_ordem, nome)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_entrada"
        else:
            print("Escolha inválida. Os vitrais gritam sua danação...")
            time.sleep(1)
            return cena_padre(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 11: Subsolo entrada
    def cena_subsolo_entrada(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: O diário de Claire mencionava um subsolo sob o teatro, onde 'sombras banqueteiam'. Você desce uma escada oculta, o ar gelado como um túmulo aberto.")
        print(f"\n**Ambiente**: O subsolo é uma catacumba de pedra, com arcos esculpidos com esqueletos dançando, suas faces rindo com sangue seco. Gárgulas de pedra, presas pingando um líquido que corroi o chão, parecem esperar sua carne.")
        time.sleep(1)
        print(f"Um guarda morto pende de correntes, pescoço rasgado, carne murcha como couro, olhos abertos com vermes rastejando. A Ordem o sacrificou aqui, marcando seu território.")
        time.sleep(1)
        print(verificar_sanidade("subsolo_entrada", sanidade))
        print(f"\n{nome}, o ar é um veneno que queima. **Monólogo**: 'Este é o covil da Ordem. Cada passo é uma aposta com a morte, mas devo encontrar o coração disso.'")
        time.sleep(1)
        print("1. Explorar o corredor\n2. Procurar saída\n3. Esconder-se\n4. Tocar a gárgula")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "altar"
        elif escolha == "2":
            print(f"\n{nome}, o labirinto te engole. Sombras rasgam sua carne até os ossos.")
            time.sleep(2)
            print("**Fim de jogo: Colhido.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            print(f"\n{nome}, você se esconde. As gárgulas parecem farejar sua alma, mas você escapa.")
            time.sleep(1)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "altar"
        elif escolha == "4":
            print(f"\n{nome}, a gárgula exsuda sangue, e Claire, sangrando, te engolfa com risos.")
            time.sleep(1)
            if "pingente" in inventario:
                print("O pingente brilha, calando as vozes que devoram sua mente.")
                inventario.remove("pingente")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "altar"
            else:
                sanidade -= 1
                if sanidade <= 0:
                    print("**Fim de jogo: Mente devorada.**")
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                else:
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "altar"
        else:
            print("Escolha inválida. O rugido se aproxima, faminto...")
            time.sleep(1)
            return cena_subsolo_entrada(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 12: Altar
    def cena_altar(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Um corredor no subsolo leva a um altar, o ar pulsando com um fedor de sangue fresco. Você segue, sabendo que a Ordem realiza seus rituais aqui.")
        print(f"\n**Ambiente**: O altar é um pesadelo de pedra, esculpido com demônios devorando corações, suas bocas pingando sangue que forma rostos no chão. Velas pulsam como corações arrancados.")
        time.sleep(1)
        print(f"Uma dançarina morta jaz no chão, pescoço rasgado, carne seca com vermes rastejando. Ela foi sacrificada aqui, parte do ritual da Ordem.")
        time.sleep(1)
        print(verificar_sanidade("altar", sanidade))
        print(f"\n{nome}, documentos falam da Ordem. **Monólogo**: 'Este altar é onde eles ceifam. Devo descobrir mais, antes que me tornem a próxima oferenda.'")
        print("1. Ler os documentos\n2. Tocar o espelho\n3. Preparar uma armadilha\n4. Pegar a faca")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            print(f"\n{nome}, os documentos dizem que a Ordem rouba a vida. Claire foi oferenda para seu ritual.")
            time.sleep(1)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "sala_ritual"
        elif escolha == "2":
            print(f"\n{nome}, o espelho mostra você com olhos mortos, rindo. Sua alma é arrancada.")
            time.sleep(2)
            print("**Fim de jogo: Reflexo consome.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            print(f"\n{nome}, a armadilha falha. A Ordem te pega, o altar bebe seu sangue até secar.")
            time.sleep(2)
            print("**Fim de jogo: Sacrificado.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "4":
            inventario = adicionar_item("faca", inventario, sabe_da_ordem, nome)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "sala_ritual"
        else:
            print("Escolha inválida. O sangue pulsa, faminto...")
            time.sleep(1)
            return cena_altar(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 13: Sala de ritual
    def cena_sala_ritual(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Os documentos mencionam uma sala de rituais, o coração dos sacrifícios da Ordem. Você segue um corredor úmido, o som de gotas ecoando como risos.")
        print(f"\n**Ambiente**: A sala é um abismo de pedra, com vitrais mostrando sacrifícios, suas cores sangrando como feridas abertas. Corpos pendurados balançam, drenados como cascas, suas peles murchas pingando um líquido fétido.")
        time.sleep(1)
        print(f"Um menino morto jaz no centro, pescoço rasgado até os ossos, carne seca com vermes rastejando. Ele foi o último sacrifício da Ordem.")
        time.sleep(1)
        print(verificar_sanidade("sala_ritual", sanidade))
        print(f"\n{nome}, você encara o horror. **Monólogo**: 'Este é o matadouro da Ordem. Cada corpo é uma peça do ritual deles.'")
        print("1. Procurar pistas\n2. Destruir o círculo\n3. Fugir\n4. Tocar um corpo")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            print(f"\n{nome}, um pergaminho nomeia Armand 'ceifador eterno', escrito em sangue seco.")
            time.sleep(1)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "margot"
        elif escolha == "2":
            if "amuleto" in inventario:
                print(f"\n{nome}, você usa o amuleto. O círculo se apaga, mas sombras te caçam, rindo.")
                inventario.remove("amuleto")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "margot"
            else:
                print(f"\n{nome}, você apaga as velas. As pedras te esmagam, seu sangue bebido pelo chão.")
                time.sleep(2)
                print("**Fim de jogo: Profanou.**")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            print(f"\n{nome}, você corre, mas a Ordem te fareja. Garras rasgam sua carne até os ossos.")
            time.sleep(2)
            print("**Fim de jogo: Caçado.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "4":
            print(f"\n{nome}, o corpo se move, olhos vazios: 'Junte-se a nós.' Sua mente treme.")
            time.sleep(1)
            if "amuleto" in inventario:
                print("O amuleto brilha, calando as vozes que devoram sua alma.")
                inventario.remove("amuleto")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "margot"
            else:
                sanidade -= 1
                if sanidade <= 0:
                    print("**Fim de jogo: Horror devora.**")
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                else:
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "margot"
        else:
            print("Escolha inválida. Os corpos gargalham...")
            time.sleep(1)
            return cena_sala_ritual(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 14: Margot
    def cena_margot(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: O pergaminho mencionava Margot, uma amiga de Claire que sabia de seus encontros com nobres. Você segue até uma viela onde ela se esconde, o ar carregado de medo.")
        print(f"\n**Ambiente**: A viela é um corredor de pedra, com gárgulas de pedra vomitando sangue que forma rostos gritando no chão. Arcos de pedra sustentam muros que gemem, exsudando um muco negro que fede a podridão.")
        time.sleep(1)
        print(f"Uma prostituta morta jaz contra a parede, pescoço rasgado, carne murcha com vermes rastejando. A Ordem a matou, talvez por estar perto de Margot.")
        time.sleep(1)
        print(verificar_sanidade("margot", sanidade))
        print(f"\n{nome}, Margot chora: 'Eles a escolheram porque ninguém liga.' **Monólogo**: 'Margot sabe quem levou Claire à morte. Devo arrancar a verdade, sem matá-la.'")
        time.sleep(1)
        print("1. Confortar Margot\n2. Pressionar Margot\n3. Ir à mansão\n4. Examinar cicatrizes")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            print(f"\n{nome}, Margot te abraça. 'Fuja.' Ela é achada morta, pescoço rasgado, carne comida por vermes.")
            time.sleep(1)
            aliados.append("Margot")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "mansao"
        elif escolha == "2":
            print(f"\n{nome}, Margot entra em pânico e foge. Guardas te capturam, seus olhos mortos rindo.")
            print(f"**Monólogo**: 'Pressionei demais, e agora estou preso, carne para suas celas. Mas o nevoeiro ri, como se o tempo pudesse voltar e cuspir minha alma...'")
            time.sleep(1)
            print("**Fim de jogo: Preso.**")
            print("1. Tentar novamente (o tempo recua)\n2. Aceitar o destino")
            retry = input("Digite sua escolha (1 ou 2): ").strip()
            if retry == "1":
                print("O nevoeiro pulsa com risos profanos, e o tempo recua, como se Paris cuspisse sua alma de volta.")
                time.sleep(1)
                return cena_margot(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)
            else:
                print("Você aceita seu destino, apodrecendo numa cela enquanto Paris banqueteia.")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "mansao"
        elif escolha == "4":
            print(f"\n{nome}, as cicatrizes formam o símbolo da Ordem, sangrando. Sua mente vacila.")
            time.sleep(1)
            if "pingente" in inventario:
                print("O pingente brilha, calando as vozes que devoram sua alma.")
                inventario.remove("pingente")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "mansao"
            else:
                sanidade -= 1
                if sanidade <= 0:
                    print("**Fim de jogo: Alma marcada.**")
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                else:
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "mansao"
        else:
            print("Escolha inválida. As pedras rosnam como feras...")
            time.sleep(1)
            return cena_margot(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 15: Mansão de Lafayette
    def cena_mansao(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: Margot mencionou que Lafayette sabia mais do que revelou. Você retorna à sua mansão, o peso de seus segredos te puxando como correntes.")
        print(f"\n**Ambiente**: A mansão é um mausoléu de pedra, com arcos esculpidos com anjos devorados por demônios, suas faces pingando sangue seco. Lustres de ossos humanos rangem.")
        time.sleep(1)
        print(f"Um servo morto jaz nas escadas, pescoço rasgado, carne murcha com vermes rastejando. A Ordem o matou para silenciar testemunhas.")
        time.sleep(1)
        print(verificar_sanidade("mansao", sanidade))
        print(f"\n{nome}, Lafayette está louco, olhos cavados. 'Você viu o que são?' **Monólogo**: 'Lafayette esconde algo. A Ordem esteve aqui, e ele pode ser o próximo.'")
        print("1. Confrontar Lafayette\n2. Procurar pistas\n3. Voltar ao teatro\n4. Tocar o vitral")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            print(f"\n{nome}, Lafayette confessa: 'Eles drenam como vinho.' Ele é achado morto, pescoço rasgado, carne comida por vermes.")
            time.sleep(1)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "arquivos"
        elif escolha == "2":
            print(f"\n{nome}, uma carta de Armand promete 'colheitas'. Você acha uma chave pingando sangue seco.")
            time.sleep(1)
            inventario = adicionar_item("chave", inventario, sabe_da_ordem, nome)
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "arquivos"
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_final"
        elif escolha == "4":
            print(f"\n{nome}, o vitral sangra, mostrando você devorado. Sua mente se parte.")
            time.sleep(1)
            if "amuleto" in inventario:
                print("O amuleto brilha, calando as vozes que devoram sua alma.")
                inventario.remove("amuleto")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "arquivos"
            else:
                sanidade -= 1
                if sanidade <= 0:
                    print("**Fim de jogo: Vitral devora.**")
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                else:
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "arquivos"
        else:
            print("Escolha inválida. Os lustres rangem como ossos...")
            time.sleep(1)
            return cena_mansao(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 16: Arquivos
    def cena_arquivos(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: A carta de Armand aponta para arquivos escondidos na mansão, onde a Ordem guarda seus segredos. Você invade um quarto trancado, o ar denso com o cheiro de carne podre.")
        print(f"\n**Ambiente**: Os arquivos são uma cripta de pedra, com estantes esculpidas com demônios rindo, suas presas pingando sangue seco. Papéis cheiram a carne podre.")
        time.sleep(1)
        print(f"Um escriba morto jaz sobre uma mesa, pescoço rasgado, carne murcha com vermes rastejando. A Ordem o matou para proteger seus registros.")
        time.sleep(1)
        print(verificar_sanidade("arquivos", sanidade))
        print(f"\n{nome}, a Ordem ceifa há séculos. Claire foi escolhida por sua 'pureza corrompida'. **Monólogo**: 'Estes arquivos são o coração da Ordem. Devo usá-los, ou destruí-los.'")
        print("1. Queimar os arquivos\n2. Levar o tomo proibido\n3. Seguir ao teatro")
        escolha = input("Digite sua escolha (1, 2 ou 3): ").strip()
        if escolha == "1":
            print(f"\n{nome}, o fogo ganha vida, e a gárgula exsuda cinzas que te queimam até os ossos.")
            time.sleep(2)
            print("**Fim de jogo: Cinzas.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "2":
            print(f"\n{nome}, você pega o tomo proibido, seus olhos cheios de pavor. **Monólogo**: 'Este tomo é uma arma, mas também uma maldição. Devo usá-lo com cuidado.'")
            inventario = adicionar_item("tomo_proibido", inventario, sabe_da_ordem, nome)
            pistas["tomo_proibido"] = True
            print("1. Ler o tomo agora\n2. Guardar e continuar")
            tomo_escolha = input("Digite sua escolha (1 ou 2): ").strip()
            if tomo_escolha == "1":
                print(f"\n{nome}, você abre o tomo. Palavras em sangue seco revelam que a Ordem consome o sangue de suas vítimas para cumprir uma promessa de jovialidade eterna, roubando a vitalidade dos mortais em rituais profanos para seus membros. Visões de rostos jovens e imortais rindo em meio a pilhas de corpos drenados rasgam sua mente. **Monólogo**: 'Então é isso que os move... uma busca vil por juventude eterna, paga com o sangue dos inocentes. Minha alma treme com esse conhecimento.'")
                time.sleep(1)
                sabe_motivo_ordem = True
                if "amuleto" in inventario:
                    print("O amuleto brilha, calando as vozes que devoram sua alma.")
                    inventario.remove("amuleto")
                else:
                    sanidade -= 1
                    if sanidade <= 0:
                        print("**Fim de jogo: Tomo devora.**")
                        return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_final"
            else:
                print(f"\n{nome}, você guarda o tomo sem abri-lo. **Monólogo**: 'Ainda não estou pronto para enfrentar o que ele esconde.'")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_final"
        elif escolha == "3":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "subsolo_final"
        else:
            print("Escolha inválida. A gárgula fareja sua carne...")
            time.sleep(1)
            return cena_arquivos(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 17: Subsolo final
    def cena_subsolo_final(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: O tomo menciona um santuário no subsolo do teatro, onde a Ordem realiza sua 'colheita final'. Você retorna, descendo mais fundo, o chão pulsando sob seus pés.")
        print(f"\n**Ambiente**: O subsolo é um inferno de pedra, com arcos esculpidos com demônios banqueteando-se em carne viva. Corpos pendurados sangram rios fétidos.")
        time.sleep(1)
        print(f"Uma freira morta jaz num canto, pescoço rasgado, carne murcha com vermes. A Ordem a matou, profanando até o sagrado.")
        time.sleep(1)
        print(verificar_sanidade("subsolo_final", sanidade))
        print(f"\n{nome}, você está no coração da Ordem. **Monólogo**: 'Este é o fim da trilha. A Ordem ceifa aqui, e eu sou a próxima presa, ou o caçador.'")
        time.sleep(1)
        print("1. Procurar o líder\n2. Destruir o altar\n3. Tentar escapar\n4. Invocar o símbolo")
        escolha = input("Digite sua escolha (1, 2, 3 ou 4): ").strip()
        if escolha == "1":
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "confronto"
        elif escolha == "2":
            print(f"\n{nome}, você profana o altar. As pedras te esmagam, seu sangue bebido pelo chão.")
            time.sleep(2)
            print("**Fim de jogo: Desafiou predadores.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            print(f"\n{nome}, você corre, mas o subsolo é uma armadilha. Garras rasgam sua carne até os ossos.")
            time.sleep(2)
            print("**Fim de jogo: Sem fuga.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "4":
            print(f"\n{nome}, o símbolo brilha, e Claire ri com sangue jorrando. Sua mente se parte.")
            time.sleep(1)
            if "pingente" in inventario:
                print("O pingente brilha, calando as vozes que devoram sua alma.")
                inventario.remove("pingente")
                time.sleep(1)
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "confronto"
            else:
                sanidade -= 1
                if sanidade <= 0:
                    print("**Fim de jogo: Símbolo devora.**")
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
                else:
                    return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, "confronto"
        else:
            print("Escolha inválida. O sangue te chama, faminto...")
            time.sleep(1)
            return cena_subsolo_final(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    # Cena 18: Confronto final
    def cena_confronto(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        print(f"\n**Transição**: O nome de Armand ecoa nos arquivos, o líder da Ordem. Você segue um corredor final, o ar gelado como se a própria morte te esperasse.")
        print(f"\n**Ambiente**: O salão é um altar de horror, com arcos esculpidos com demônios devorando carne viva, suas faces pingando sangue seco. Gárgulas de pedra, presas pingando um líquido fétido, parecem farejar sua alma. O chão pulsa como um coração vivo, e sombras rastejam nos cantos, sussurrando nomes que não são seus.")
        time.sleep(1)
        print(f"Um nobre menor jaz no chão, pescoço rasgado, carne murcha com vermes, seus olhos abertos refletindo um terror que ainda vive. A Ordem o matou, limpando traidores antes do confronto.")
        time.sleep(1)
        print(verificar_sanidade("confronto", sanidade))
        print(f"\n{nome}, Armand de Villette emerge das sombras, sua figura alta e esguia envolta em seda negra que parece engolir a luz. Seus olhos brilham como brasas sob um véu de escuridão, presas reluzindo com um líquido negro que pinga e queima o chão. Sua presença é um peso que esmaga sua alma, como se o próprio ar se tornasse garras invisíveis.")
        time.sleep(2)
        
        if "tomo_proibido" in inventario:
            print(f"\nArmand inclina a cabeça, um sorriso cruel cortando seu rosto pálido como mármore profanado. Sua voz é um sussurro que rasteja dentro do seu crânio, cada palavra pingando veneno: 'Você, {nome}, um verme que cavou até o coração do abismo. O Tomo Proibido em suas mãos... ele sussurra, não é? Segredos que fizeram reis arrancarem os olhos, que partiram almas ao meio.")
            if sabe_motivo_ordem:
                print(f"Você sabe, não é? Que bebemos o sangue dos mortais para roubar sua jovialidade, para manter nossos corpos eternamente jovens, enquanto suas carcaças apodrecem. A Ordem é mais antiga que as pedras de Paris, mais faminta que o tempo. Ceifamos vidas para alimentar o que dorme sob a cidade, um deus de presas e vazio.'")
            else:
                print(f"A Ordem é mais antiga que as pedras de Paris, mais faminta que o tempo. Ceifamos vidas para alimentar o que dorme sob a cidade, um deus de presas e vazio.'")
            time.sleep(1)
            print("Ele avança, o ar tremendo ao seu redor, e o chão parece gemer sob seus pés. 'Fale uma palavra, e aqueles que você ama — sua família, seus amigos, até o cão que lambe suas mãos — serão desfeitos. Suas carnes serão rasgadas por presas que cantam, seus ossos moídos enquanto gritam seu nome em vão. Eu os farejarei, um por um, e o último suspiro deles será uma maldição contra você.'")
            time.sleep(1)
            print("'Por que te deixo viver?', ele ri, um som que faz o sangue gelar. 'Porque o tomo te marcou, detetive. Ele te torna... útil. Um cão acorrentado, carregando nossos segredos, sabendo que cada passo é vigiado. Você é um aviso vivo, uma prova de que ninguém rasga o véu sem pagar. Jure silêncio, e viva com o peso. Ou lute, e veja tudo que ama apodrecer antes de você.'")
        else:
            print(f"\nArmand rosna, sua voz cortando como uma lâmina: 'Você cavou fundo, {nome}, mas é apenas carne. A Ordem ceifa há séculos, e humanos são gado. Fale, e sua vida acaba aqui, com ossos triturados e carne rasgada por presas que riem.'")
        
        time.sleep(1)
        if "Victor" in aliados:
            print("Victor aparece, mas Armand o encara. 'Traidor.' Victor é achado morto, pescoço rasgado, carne comida por vermes.")
            time.sleep(1)
        if "Margot" in aliados:
            print("Margot treme. 'Salve-se!', ela implora, mas as sombras a farejam.")
            time.sleep(1)
        print("1. Atacar Armand\n2. Negociar\n3. Jurar silêncio")
        escolha = input("Digite sua escolha (1, 2 ou 3): ").strip()
        if escolha == "1":
            if "faca" in inventario:
                print(f"\n{nome}, você crava a faca em Armand. Ele ri, o sangue negro jorrando como veneno. Suas presas rasgam sua carne até os ossos, enquanto ele sussurra: 'Você nunca foi o caçador.'")
                time.sleep(2)
                print("**Fim de jogo: Presa do ceifador.**")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
            else:
                print(f"\n{nome}, você avança, mas Armand é rápido. Suas presas rasgam sua carne até os ossos, e o chão bebe seu sangue enquanto ele ri.")
                time.sleep(2)
                print("**Fim de jogo: Carniça.**")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "2":
            print(f"\n{nome}, você tenta negociar. Armand sorri, suas presas brilhando. 'Gado não barganha.' Ele rasga sua carne, seus ossos triturados enquanto as gárgulas riem.")
            time.sleep(2)
            print("**Fim de jogo: Ilusão quebrada.**")
            return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        elif escolha == "3":
            if "tomo_proibido" in inventario:
                print(f"\n{nome}, você jura silêncio, o peso do tomo queimando suas mãos. Armand ri, seus olhos como brasas perfurando sua alma. 'Bom cão', ele sussurra, e as sombras recuam, mas você sabe que nunca estará livre. Cada noite, o tomo sussurra, e Paris te observa, suas gárgulas farejando cada passo seu.")
                time.sleep(2)
                if sabe_motivo_ordem:
                    print(f"**Monólogo final**: 'Eu sei por que a Ordem ceifa — para roubar a jovialidade dos mortais, para alimentar sua eternidade faminta. Claire foi apenas uma gota no rio de sangue que sustenta esses monstros. Sobrevivi, mas a que custo? Vivo com o tomo, um cão acorrentado, carregando segredos que corroem minha alma. Paris me engoliu, e suas presas nunca soltam.'")
                else:
                    print(f"**Monólogo final**: 'Claire morreu para alimentar algo que não compreendo, um mal que ri da lógica. Sobrevivi, mas a que custo? Vivo com o tomo, um cão acorrentado, carregando segredos que corroem minha alma. Paris me engoliu, e suas presas nunca soltam.'")
                time.sleep(2)
                print("**Fim de jogo: Vivo, mas em silêncio.**")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
            else:
                print(f"\n{nome}, você jura silêncio, mas Armand ri. 'Sem o tomo, você é nada.' Suas presas rasgam sua carne, e o chão bebe seu sangue enquanto as gárgulas cantam.")
                time.sleep(2)
                print("**Fim de jogo: Juramento vazio.**")
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, True, None
        else:
            print("Escolha inválida. As sombras te engolem, rindo...")
            time.sleep(1)
            return cena_confronto(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)

    def jogar_cena(cena, nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem):
        transicoes = {
            "rua_teatro": cena_rua_teatro,
            "beco": cena_beco,
            "mendigo": cena_mendigo,
            "entrada_teatro": cena_entrada_teatro,
            "porta_selada": cena_porta_selada,
            "camarim": cena_camarim,
            "cemiterio": cena_cemiterio,
            "vulto": cena_vulto,
            "vidente": cena_vidente,
            "padre": cena_padre,
            "subsolo_entrada": cena_subsolo_entrada,
            "altar": cena_altar,
            "sala_ritual": cena_sala_ritual,
            "margot": cena_margot,
            "mansao": cena_mansao,
            "arquivos": cena_arquivos,
            "subsolo_final": cena_subsolo_final,
            "confronto": cena_confronto
        }
        cena_func = transicoes.get(cena)
        if cena_func:
            result = cena_func(nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem)
            if result:
                sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, fim_de_jogo, proxima_cena = result
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, fim_de_jogo, proxima_cena
            else:
                return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, None
        return sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, False, None

    sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, fim_de_jogo, proxima_cena = jogar_cena(
        "rua_teatro", nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem
    )

# Loop principal do jogo
    while not fim_de_jogo and proxima_cena:
        sanidade, sabe_da_ordem, sabe_motivo_ordem, inventario, pistas, aliados, fim_de_jogo, proxima_cena = jogar_cena(
            proxima_cena, nome, sanidade, inventario, pistas, aliados, sabe_da_ordem, sabe_motivo_ordem
        )

if __name__ == "__main__":
    o_veu_sobre_montmartre()
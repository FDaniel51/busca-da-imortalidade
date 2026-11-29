import pygame
from funcoes import CoisoFade, criar_borda
from cultivo import Cultivo
from botao import Botao
from tecnicas import TECNICAS
from talentos import RoletaTalentos
from inventario import Inventario
from inventario import carregar_itens_de_exemplo
from mercado import Mercado
from seitas import AbaSeitas
from missoes import AbaMissoes

pygame.init()
tela = pygame.display.set_mode((1920, 1080), pygame.SCALED | pygame.FULLSCREEN)
LARGURA, ALTURA = 1920, 1080  # variaveis da resolucao
pygame.display.set_caption('Busca da Imortalidade')  # titulo q aparece em cima
relogio = pygame.time.Clock()  # fps do jogo
# fontes
fonte_titulo = pygame.font.Font(None, 90)
fonte = pygame.font.Font(None, 40)
fonte_chines = pygame.font.Font("fontes/NotoSansSC-Bold.ttf", 60)
fonte_chique = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 40)
fonte_chique_botao = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 25)  # fonte menor pra caber no botao
fonte_nome_tecnica = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 20)
fonte_barra_titulo = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 28)
fonte_barra_subtitulo = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 20)
# -------------

# botão da tela pré-cutscene
botao_iniciar = Botao(LARGURA // 2 - 100, ALTURA // 2 - 30, 200, 60, "Iniciar", fonte, )
# botões da barra lateral
botao_templo = Botao(40, 257, 227, 64, "Templo", fonte_chique_botao)
botao_escrituras = Botao(40, 331, 227, 64, "Escrituras", fonte_chique_botao)
botao_missoes = Botao(40, 404, 227, 64, "Missões", fonte_chique_botao)
botao_seitas = Botao(40, 477, 227, 64, "Seitas", fonte_chique_botao)
botao_talento = Botao(40, 551, 227, 64, "Talento", fonte_chique_botao)
botao_mercado = Botao(40, 624, 227, 64, "Mercado", fonte_chique_botao)
botao_inventario = Botao(40, 697, 227, 64, "Inventário", fonte_chique_botao)
botao_renascimento = Botao(40, 771, 227, 64, "Renascimento", fonte_chique_botao)
# Área onde acontece o cultivo
area_cultivo = pygame.Rect(600, 700, 800, 200)

# Criação do botão de cultivo(ele está inicialmente no canto superior esquerdo)
botao_cultivo = Botao(0, 0, 350, 100, "Cultivar 氣", fonte_chines)

# Centraliza o retângulo interno do botão na área de cultivo
botao_cultivo.rect.center = area_cultivo.center

# Botão do refino
botao_refinar = Botao(0, 0, 185, 100, 'Refinar', fonte_chique_botao)
botao_refinar.rect.midleft = (area_cultivo.left + 5, area_cultivo.centery)

# Botões das técnicas
# formula pra onde fica botão compra qi ambiente em x: 430 + 560 - 150 - 5
# formula pra onde fica botão compra qi ambiente em y:88-60 = 28 ->172+ (28/2)
# genaralizar essa formula
# xbotao = 835
# ybotao = distancia_topo_ate_topo_da_borda + 14
botao_qi_ambiente = Botao(835, 186, 150, 60, 'Comprar', fonte_chique_botao, 'qi_ambiente')
botao_fundacao = Botao(835, 294, 150, 60, 'Comprar', fonte_chique_botao, 'fundacao')
botao_concentrar_respiracao = Botao(835, 402, 150, 60, 'Comprar', fonte_chique_botao, 'concentrar_respiracao')
botao_absorcao_de_qi = Botao(835, 510, 150, 60, 'Comprar', fonte_chique_botao, 'absorcao_de_qi')
botao_circulacao_de_qi = Botao(835, 618, 150, 60, 'Comprar', fonte_chique_botao, 'circulacao_de_qi')
botao_expandir_meridianos = Botao(835, 726, 150, 60, 'Comprar', fonte_chique_botao, 'expandir_meridianos')
botao_cultivar_odantian = Botao(835, 834, 150, 60, 'Comprar', fonte_chique_botao, 'cultivar_odantian')

# -------------
# textos
texto_iniciar = fonte.render("Iniciar", True, (255, 255, 255))
titulo = fonte_titulo.render("Caminho da Imortalidade", True, (255, 255, 255))
x_titulo = botao_iniciar.rect.centerx - titulo.get_width() // 2
y_titulo = botao_iniciar.rect.top - 100
# -------------
# imagens de fundo
fundomenu = pygame.image.load("imagens/fundomenu.png")
fundomenu = pygame.transform.scale(fundomenu, (LARGURA, ALTURA))
brilho = pygame.image.load("imagens/brilho_dourado.png").convert_alpha()  # é a estrelinha da cutscene
brilho = pygame.transform.smoothscale(brilho, (300, 300))

centro_nucleo = (1000, 425)

area_nivel = pygame.Rect(400, 25, 1200, 145)
area_cultivo = pygame.Rect(500, 660, 1000, 260)

botao_cultivo = Botao(0, 0, 350, 100, "Cultivar 氣", fonte_chines)
botao_cultivo.rect.center = (area_cultivo.centerx, area_cultivo.y + 150)

botao_refinar = Botao(0, 0, 200, 80, "Refinar", fonte_chique_botao)
botao_refinar.rect.center = (area_cultivo.x + 155, area_cultivo.y + 145)

nucleo1 = pygame.image.load("imagens/nucleo_1_azul.png").convert_alpha()
nucleo1 = pygame.transform.smoothscale(nucleo1, (400, 400))
nucleo2 = pygame.image.load("imagens/nucleo_2_jade.png").convert_alpha()
nucleo2 = pygame.transform.smoothscale(nucleo2, (400, 400))
nucleo3 = pygame.image.load("imagens/nucleo_3_dourado.png").convert_alpha()
nucleo3 = pygame.transform.smoothscale(nucleo3, (400, 400))
nucleo4 = pygame.image.load("imagens/nucleo_4_roxo.png").convert_alpha()
nucleo4 = pygame.transform.smoothscale(nucleo4, (400, 400))
nucleo5 = pygame.image.load("imagens/nucleo_5_carmesim.png").convert_alpha()
nucleo5 = pygame.transform.smoothscale(nucleo5, (400, 400))
nucleo6 = pygame.image.load("imagens/nucleo_6_prata.png").convert_alpha()
nucleo6 = pygame.transform.smoothscale(nucleo6, (400, 400))
nucleos = [nucleo1, nucleo2, nucleo3, nucleo4, nucleo5, nucleo6]
# imagens de fundo da tela de jogo principal
fundotemplo = pygame.image.load('imagens/fundotemplo.png')
fundotemplo = pygame.transform.scale(fundotemplo, (LARGURA, ALTURA))
livraria = pygame.image.load('imagens/livraria.jpg')
livraria = pygame.transform.scale(livraria, (LARGURA, ALTURA))
seita = pygame.image.load('imagens/seita.jpg')
seita = pygame.transform.scale(seita, (LARGURA, ALTURA))
fundo_mercado = pygame.image.load('imagens/mercado.jpg')
fundo_mercado = pygame.transform.scale(fundo_mercado, (LARGURA, ALTURA))
treino = pygame.image.load('imagens/treino.jpg')
treino = pygame.transform.scale(treino, (LARGURA, ALTURA))
barra_lateral = pygame.image.load("imagens/barra_lateral.png").convert_alpha()
# imagens da aba de escrituras
qi_ambiente = pygame.image.load('imagens/QiAmbiente.png')
qi_ambiente = pygame.transform.scale(qi_ambiente, (60, 60))
fundacao = pygame.image.load('imagens/Fundação.png')
fundacao = pygame.transform.scale(fundacao, (60, 60))
concentrar_respiracao = pygame.image.load('imagens/ConcentracaoDaRespiração.png')
concentrar_respiracao = pygame.transform.scale(concentrar_respiracao, (60, 60))
absorcao_de_qi = pygame.image.load('imagens/AbsorcaoDeQi.png')
absorcao_de_qi = pygame.transform.scale(absorcao_de_qi, (60, 60))
circulacao_de_qi = pygame.image.load('imagens/CirculacaoDeQi.png')
circulacao_de_qi = pygame.transform.scale(circulacao_de_qi, (60, 60))
expandir_meridianos = pygame.image.load('imagens/ExpansaoDeMeridianos.png')
expandir_meridianos = pygame.transform.scale(expandir_meridianos, (60, 60))
cultivar_odantian = pygame.image.load('imagens/CultivarOdantian.png')
cultivar_odantian = pygame.transform.scale(cultivar_odantian, (60, 60))
# musica de fundo
pygame.mixer.music.load("musicas/menu.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)
# variaveis
rodando = True
estado_de_jogo = 'menu'
tab_jogo = 'templo'
centro = (LARGURA // 2, ALTURA // 2)
inicio = 0
# cores
MARROM = pygame.Color("#4B261C")
DOURADO = pygame.Color("#BC9148")
PRETO = pygame.Color("#201A14")
CLARINHO = pygame.Color('#DECC9A')
CINZA = pygame.Color('#8C8577')

# objetos      as variaveis sao elemento, pos, atraso, entrada, ficar, saida
texto1 = CoisoFade(fonte_chique.render("Então essa é a morte...", True, (255, 255, 255)), centro, 0, 500, 2000, 500)
texto2 = CoisoFade(fonte_chique.render("Finalmente poderei descansar em paz...", True, (255, 255, 255)), centro, 3000,
                   500, 2500, 500)
estrela = CoisoFade(brilho, centro, 8000, 2000, 500, 2000)
texto3 = CoisoFade(fonte_chique.render('"-tre!"', True, (255, 255, 255)), centro, 14000, 250, 700, 500)
texto4 = CoisoFade(fonte_chique.render("Porque estou ouvindo vozes?", True, (255, 255, 255)), centro, 16000, 500, 2000,
                   500)
texto5 = CoisoFade(fonte_chique.render('"Jovem Mestre!!"', True, (255, 255, 255)), centro, 20000, 500, 1000, 500)
texto6 = CoisoFade(fonte_chique.render("...", True, (255, 255, 255)), centro, 22000, 500, 2000, 500)
texto7 = CoisoFade(fonte_chique.render("É sério isso?", True, (255, 255, 255)), centro, 26000, 500, 2000, 500)
texto8 = CoisoFade(fonte_chines.render("VOCÊ FOI REENCARNADO EM UM MUNDO 仙侠", True, (255, 255, 255)), centro, 30000,
                   500, 3000, 500)

# parametros do cultivo:
# cultivo recebe os atributos da classe Cultivo
cultivo = Cultivo()
mensagem_nivel = ""
fim_mensagem_nivel = 0

# roletinha
botao_girar = Botao(850, 800, 300, 80, "Girar", fonte_chique_botao)
roleta = RoletaTalentos(pygame.Rect(430, 270, 1140, 220),  # onde as cartas passam
                        pygame.Rect(500, 520, 1000, 250))  # onde aparece o resultado
texto_titulo_talentos = fonte_chique.render("Talentos", True, MARROM)
#cosias
carregar_itens_de_exemplo()


def usar_consumivel(id_item, item):
    global fim_cooldown_pilula, fim_bonus_pilula
    if id_item == "pilula_qi":
        agora = pygame.time.get_ticks()
        if agora < fim_cooldown_pilula:
            restante = (fim_cooldown_pilula - agora + 999) // 1000
            inventario.avisar(f"Aguarde {restante}s para usar outra pílula.")
            return False
        cultivo.qi += 50
        fim_bonus_pilula = agora + 10000
        fim_cooldown_pilula = agora + 30000
        return True
    return False


fim_cooldown_pilula = 0
fim_bonus_pilula = 0
inventario = Inventario(pygame.Rect(400, 140, 1200, 800), ao_usar=usar_consumivel)
aba_seitas = AbaSeitas(pygame.Rect(400, 140, 1200, 800))

def obter_seita():
    return aba_seitas.seitas.get(aba_seitas.seita_atual)


def multiplicador_qi_total():
    bonus_pct = inventario.bonus("qi_pct") + aba_seitas.bonus("qi_pct")
    return 1 + bonus_pct / 100


def multiplicador_qi_segundo():
    bonus_pct = inventario.bonus("qi_segundo_pct") + aba_seitas.bonus("qi_segundo_pct")
    if pygame.time.get_ticks() < fim_bonus_pilula:
        bonus_pct += 10
    return multiplicador_qi_total() * (1 + bonus_pct / 100)


def bonus_custo_refino():
    return inventario.bonus("custo_refino_pct") + aba_seitas.bonus("custo_refino_pct")


def bonus_contribuicao_missao():
    seita = aba_missoes.seita()
    if seita is None:
        return 0
    lado = seita["lado"]
    chaves = {
        "ortodoxo": ("contribuicao_ortodoxa_pct",),
        "nao_ortodoxo": ("contribuicao_nao_ortodoxa_pct",),
        "demoniaco": ("contribuicao_demoniaca_pct",),
    }
    return inventario.bonus("contribuicao_missao_pct") + sum(
        inventario.bonus(chave) for chave in chaves.get(lado, ())
    )


def qi_por_segundo():
    return (
        cultivo.calcula_ganho_automatico_por_segundo()
        + inventario.bonus("qi_segundo")
        + aba_seitas.bonus("qi_segundo")
    ) * cultivo.multiplicador_talento() * multiplicador_qi_segundo()


aba_missoes = AbaMissoes(
    pygame.Rect(400, 140, 1200, 800),
    obter_seita,
    bonus_contribuicao=bonus_contribuicao_missao,
    bonus_custo_rocha=lambda: aba_seitas.bonus("custo_rocha_pct"),
)
aba_mercado = Mercado(pygame.Rect(400, 140, 1200, 800), inventario, cultivo, aba_missoes, aba_seitas)
while rodando:
    aba_missoes.atualizar()
    delta_segundos = relogio.tick(60) / 1000
    cultivo.ganhar_automaticamente(
        delta_segundos,
        inventario.bonus("qi_segundo") + aba_seitas.bonus("qi_segundo"),
        multiplicador_qi_segundo(),
    )
    roleta.atualizar()
    resultado = roleta.coletar_resultado()
    if resultado:
        cultivo.definir_talento(resultado["talento"], resultado["percentual"])
    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            # verifica se apertou com o botao esquerdo do mouse
            if estado_de_jogo == 'menu' and botao_iniciar.foi_clicado(evento):
                # verifica se ta no menu e o clique ta no botao
                estado_de_jogo = 'cutscene'
                inicio = pygame.time.get_ticks()  # é o inicio desde a contagem pra cutscene acabar
            elif estado_de_jogo == 'jogo':
                if botao_templo.foi_clicado(evento):
                    tab_jogo = 'templo'
                elif botao_escrituras.foi_clicado(evento):
                    tab_jogo = 'escrituras'
                elif botao_missoes.foi_clicado(evento):
                    tab_jogo = 'missoes'
                elif botao_seitas.foi_clicado(evento):
                    tab_jogo = 'seitas'
                elif botao_talento.foi_clicado(evento):
                    tab_jogo = 'talento'
                elif botao_mercado.foi_clicado(evento):
                    tab_jogo = 'mercado'
                elif botao_inventario.foi_clicado(evento):
                    tab_jogo = 'inventario'
                elif botao_renascimento.foi_clicado(evento):
                    tab_jogo = 'renascimento'
                # verifica o apertar do botão de Qi e Refinar
                elif tab_jogo == 'templo':
                    if botao_cultivo.foi_clicado(evento):
                        bonus_clique = inventario.bonus("qi_clique") + aba_seitas.bonus("qi_clique")
                        cultivo.cultivar(bonus_clique, multiplicador_qi_total())
                    elif botao_refinar.foi_clicado(evento):
                        if cultivo.refinar(bonus_custo_refino()):
                            mensagem_nivel = (f'Novo nível: {cultivo.nome_nivel()}')
                            fim_mensagem_nivel = pygame.time.get_ticks() + 2500

                elif tab_jogo == 'talento':
                    if botao_girar.foi_clicado(evento) and not roleta.girando:
                        desconto_giro = aba_seitas.bonus("custo_giro_talento_pct")
                        if cultivo.pagar_giro_talento(desconto_giro):
                            bonus_sorte = inventario.bonus("sorte_pct") + aba_seitas.bonus("sorte_pct")
                            roleta.girar(bonus_sorte)

                elif tab_jogo == 'escrituras':
                    for botao in (botao_qi_ambiente,
                                  botao_fundacao,
                                  botao_concentrar_respiracao,
                                  botao_absorcao_de_qi,
                                  botao_circulacao_de_qi,
                                  botao_expandir_meridianos,
                                  botao_cultivar_odantian):
                        if botao.foi_clicado(evento):
                            cultivo.comprar_tecnica(botao.id_botao)

                elif tab_jogo == 'inventario':
                    inventario.tratar_evento(evento)

                elif tab_jogo == 'mercado':
                    aba_mercado.tratar_evento(evento)

                elif tab_jogo == 'seitas':
                    aba_seitas.tratar_evento(evento)

                elif tab_jogo =='missoes':
                    aba_missoes.tratar_evento(evento)


        elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE and estado_de_jogo == 'cutscene':
            estado_de_jogo = 'jogo'
    # Desenho
    tela.blit(fundomenu, (0, 0))
    if estado_de_jogo == 'menu':
        # mostra o menu
        botao_iniciar.desenhar(tela)
        tela.blit(titulo, (x_titulo, y_titulo))
    # essa é a parte da cutscene
    elif estado_de_jogo == 'cutscene':
        tela.fill((0, 0, 0))
        passou = pygame.time.get_ticks() - inicio
        # logica da cutscene
        texto1.colocar(tela, passou)
        estrela.colocar(tela, passou)
        texto2.colocar(tela, passou)
        texto3.colocar(tela, passou)
        texto4.colocar(tela, passou)
        texto5.colocar(tela, passou)
        texto6.colocar(tela, passou)
        texto7.colocar(tela, passou)
        texto8.colocar(tela, passou)
        if pygame.time.get_ticks() - inicio >= 35000:
            estado_de_jogo = 'jogo'
    # esse é o começo do jogo
    elif estado_de_jogo == 'jogo':
        if tab_jogo == 'escrituras':
            tela.blit(livraria, (0, 0))
        elif tab_jogo == 'templo':
            tela.blit(fundotemplo, (0, 0))
        elif tab_jogo == 'seitas':
            tela.blit(seita, (0, 0))
            criar_borda(tela, 400, 140, 1200, 800)
            aba_seitas.desenhar(tela)
        elif tab_jogo == 'mercado':
            tela.blit(fundo_mercado, (0, 0))
        elif tab_jogo == 'missoes':
            tela.blit(treino, (0, 0))
            criar_borda(tela, 400, 140, 1200, 800)  # <- faltava
            aba_missoes.desenhar(tela)
        elif tab_jogo == 'talento':
            tela.blit(fundotemplo, (0, 0))
        elif tab_jogo == 'inventario':
            tela.blit(fundotemplo, (0, 0))
        tela.blit(barra_lateral, (20, 140))
        for botao in (
                botao_templo,
                botao_escrituras,
                botao_missoes,
                botao_seitas,
                botao_talento,
                botao_mercado,
                botao_inventario,
                botao_renascimento,
        ):
            botao.desenhar(tela)

        # Seção do Templo

        if tab_jogo == 'templo':
            # 1. Painel superior: nível atual + barra de progresso
            criar_borda(tela, area_nivel.x, area_nivel.y, area_nivel.width, area_nivel.height)

            texto_nivel = fonte_chique.render(f"Nível atual: {cultivo.nome_nivel()}", True, MARROM)
            tela.blit(texto_nivel, texto_nivel.get_rect(midtop=(area_nivel.centerx, area_nivel.y + 16)))

            custo_proximo = cultivo.custo_proximo_nivel(bonus_custo_refino())
            barra_rect = pygame.Rect(area_nivel.x + 160, area_nivel.y + 76, area_nivel.width - 320, 22)
            pygame.draw.rect(tela, MARROM, barra_rect, border_radius=11)

            if custo_proximo is None:
                proporcao = 1.0
                texto_barra = "Nível máximo alcançado"
            else:
                proporcao = min(1.0, cultivo.qi / custo_proximo) if custo_proximo > 0 else 1.0
                texto_barra = f"Próximo: {cultivo.nome_proximo_nivel()} ({cultivo.qi} / {custo_proximo} Qi)"

            if proporcao > 0:
                preenchimento = pygame.Rect(
                    barra_rect.x + 3,
                    barra_rect.y + 3,
                    int((barra_rect.width - 6) * proporcao),
                    barra_rect.height - 6,
                )
                pygame.draw.rect(tela, DOURADO, preenchimento, border_radius=8)

            texto_progresso = fonte_barra_subtitulo.render(texto_barra, True, MARROM)
            tela.blit(texto_progresso, texto_progresso.get_rect(midtop=(area_nivel.centerx, barra_rect.bottom + 8)))

            # 2. Núcleo central
            fase = min(cultivo.nivel_atual, len(nucleos) - 1)
            nucleo = nucleos[fase]
            tela.blit(nucleo, nucleo.get_rect(center=centro_nucleo))

            # Mensagem temporária ao subir de nível
            if pygame.time.get_ticks() < fim_mensagem_nivel:
                texto_mensagem = fonte_chique.render(mensagem_nivel, True, DOURADO)
                tela.blit(texto_mensagem, texto_mensagem.get_rect(center=(area_nivel.centerx, 200)))

            # 3. Painel inferior: status de Qi + botões de cultivo e refino
            criar_borda(tela, area_cultivo.x, area_cultivo.y, area_cultivo.width, area_cultivo.height)

            qi_por_seg = qi_por_segundo()
            texto_qi = fonte_chique.render(f"Qi: {cultivo.qi}", True, MARROM)
            tela.blit(texto_qi, texto_qi.get_rect(midleft=(area_cultivo.x + 40, area_cultivo.y + 42)))

            texto_qis = fonte_chique_botao.render(f"+{qi_por_seg:.1f} Qi/s".replace(".", ","), True, MARROM)
            tela.blit(texto_qis, texto_qis.get_rect(midright=(area_cultivo.right - 40, area_cultivo.y + 42)))

            pygame.draw.line(
                tela,
                DOURADO,
                (area_cultivo.x + 30, area_cultivo.y + 74),
                (area_cultivo.right - 30, area_cultivo.y + 74),
                2,
            )

            botao_cultivo.desenhar(tela)

            botao_refinar.texto = "Nível máx." if custo_proximo is None else "Refinar"
            botao_refinar.desenhar(tela)

            if custo_proximo is None:
                info_refino = "Máximo"
            else:
                info_refino = f"Custo: {custo_proximo} Qi"
            texto_custo_refino = fonte_barra_subtitulo.render(info_refino, True, MARROM)
            tela.blit(texto_custo_refino,
                      texto_custo_refino.get_rect(midtop=(botao_refinar.rect.centerx, botao_refinar.rect.bottom + 10)))

        if tab_jogo == 'talento':
            criar_borda(tela, 400, 140, 1200, 800)
            tela.blit(texto_titulo_talentos, texto_titulo_talentos.get_rect(midtop=(LARGURA // 2, 165)))

            if cultivo.talento_atual is None:
                linha = "Talento atual: nenhum"
            else:
                pct = f"{cultivo.bonus_talento:.1f}".replace(".", ",")
                linha = f"Talento atual: {cultivo.talento_atual['nome']} (+{pct}% de Qi)"
            texto_atual = fonte_chique_botao.render(linha, True, MARROM)
            tela.blit(texto_atual, texto_atual.get_rect(midtop=(LARGURA // 2, 225)))

            roleta.desenhar(tela)

            texto_qi_talento = fonte_chique_botao.render(f"Qi: {cultivo.qi}", True, MARROM)
            tela.blit(texto_qi_talento, texto_qi_talento.get_rect(midbottom=(botao_girar.rect.centerx, 794)))

            custo_giro = cultivo.custo_giro_talento_com_bonus(
                aba_seitas.bonus("custo_giro_talento_pct")
            )
            botao_girar.texto = "Girando..." if roleta.girando else f"Girar ({custo_giro} Qi)"
            botao_girar.desenhar(tela)

        # SEÇÃO DAS ESCRITURAS -----------------------------------------
        if tab_jogo == 'escrituras':
            criar_borda(tela, 400, 140, 1200, 800)

            qi_por_seg = qi_por_segundo()
            titulo_escrituras = fonte_chique.render("Escrituras", True, MARROM)
            tela.blit(titulo_escrituras, titulo_escrituras.get_rect(midleft=(435, 176)))

            resumo_qi = fonte_chique_botao.render(
                f"Qi: {cultivo.qi}   |   +{qi_por_seg:.1f} Qi/s".replace(".", ","),
                True,
                MARROM,
            )
            tela.blit(resumo_qi, resumo_qi.get_rect(midright=(1565, 176)))
            pygame.draw.line(tela, DOURADO, (430, 206), (1570, 206), 2)

            lista_tecnicas = [
                ('qi_ambiente', qi_ambiente, botao_qi_ambiente),
                ('fundacao', fundacao, botao_fundacao),
                ('concentrar_respiracao', concentrar_respiracao, botao_concentrar_respiracao),
                ('absorcao_de_qi', absorcao_de_qi, botao_absorcao_de_qi),
                ('circulacao_de_qi', circulacao_de_qi, botao_circulacao_de_qi),
                ('expandir_meridianos', expandir_meridianos, botao_expandir_meridianos),
                ('cultivar_odantian', cultivar_odantian, botao_cultivar_odantian),
            ]

            for i, (id_tecnica, imagem, botao) in enumerate(lista_tecnicas):
                y = 220 + i * 98
                centro_y = y + 42

                pygame.draw.rect(tela, DOURADO, (430, y, 560, 84), 2, border_radius=6)
                pygame.draw.rect(tela, DOURADO, (1010, y, 560, 84), 2, border_radius=6)

                tela.blit(imagem, imagem.get_rect(midleft=(442, centro_y)))

                nivel = cultivo.niveis_tecnicas[id_tecnica]
                custo = cultivo.custo_tecnica(id_tecnica)
                ganho_por_nivel = TECNICAS[id_tecnica]["ganho_por_nivel"]
                ganho_total = nivel * ganho_por_nivel
                nome = TECNICAS[id_tecnica]["nome"]

                texto_nome = fonte_nome_tecnica.render(nome, True, MARROM)
                texto_nivel = fonte_barra_subtitulo.render(f"Nível: {nivel}", True, MARROM)
                tela.blit(texto_nome, (508, y + 14))
                tela.blit(texto_nivel, (508, y + 48))

                botao.rect.midright = (978, centro_y)
                botao.desenhar(tela)

                cor_custo = MARROM if cultivo.qi >= custo else CINZA
                texto_custo = fonte_chique_botao.render(f"Custo: {custo} Qi", True, cor_custo)
                texto_detalhes = fonte_barra_subtitulo.render(
                    f"+{ganho_por_nivel} Qi/s por nível   •   Total: +{ganho_total} Qi/s",
                    True,
                    MARROM,
                )
                tela.blit(texto_custo, (1028, y + 12))
                tela.blit(texto_detalhes, (1028, y + 48))

        if tab_jogo == 'inventario':
            criar_borda(tela, 400, 140, 1200, 800)
            inventario.desenhar(tela)

        if tab_jogo == 'mercado':
            criar_borda(tela, 400, 140, 1200, 800)
            aba_mercado.desenhar(tela)

    pygame.display.flip()  # fica recarregando o frame
pygame.quit()
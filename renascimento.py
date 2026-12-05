import pygame
from funcoes import CoisoFade

# =====================================================================
#  ABA DE RENASCIMENTO + CUTSCENE FINAL
#
#  Como usar no jogo:
#      from renascimento import AbaRenascimento, criar_cutscene_final
#      aba_renascimento = AbaRenascimento(pygame.Rect(400, 140, 1200, 800))
#      cutscene_final, duracao_final = criar_cutscene_final(centro)
#
#      aba_renascimento.tratar_evento(evento)   # devolve True quando clicam em "Renascer"
#      aba_renascimento.desenhar(tela)          # no desenho da aba
#      item.colocar(tela, passou)               # para cada item de cutscene_final
# =====================================================================

# ---------------------------------------------------------------------
# CONFIGURAÇÃO
# ---------------------------------------------------------------------
FONTE_CHINES = "fontes/NotoSansSC-Bold.ttf"
FONTE_TEXTO = "fontes/Cinzel-VariableFont_wght.ttf"

MARROM = pygame.Color("#4B261C")
DOURADO = pygame.Color("#BC9148")
CLARINHO = pygame.Color("#DECC9A")
FUNDO_CARTA = (70, 64, 58)
FUNDO_HOVER = (92, 85, 78)
OURO_VIVO = (240, 200, 100)

BRANCO = (255, 255, 255)
COR_IDEOGRAMA = (230, 190, 80)      # cor dos ideogramas 天 e 地 na cutscene

PAUSA_FINAL = 1000                  # ms de tela preta depois do "FIM", antes de voltar ao menu


# ---------------------------------------------------------------------
# TEXTO COM DUAS FONTES (português + ideogramas na mesma linha)
# ---------------------------------------------------------------------
def renderizar_misto(partes):
    """Junta pedaços de texto de fontes diferentes numa única imagem, alinhados pela linha de base.
    partes: lista de (texto, fonte, cor). A fonte Cinzel não tem ideogramas, por isso a mistura."""
    imagens = [(fonte.render(texto, True, cor), fonte) for texto, fonte, cor in partes]
    ascent_max = max(fonte.get_ascent() for _, fonte in imagens)
    largura = sum(img.get_width() for img, _ in imagens)
    altura = max(ascent_max - fonte.get_ascent() + img.get_height() for img, fonte in imagens)

    sup = pygame.Surface((largura, altura), pygame.SRCALPHA)
    x = 0
    for img, fonte in imagens:
        sup.blit(img, (x, ascent_max - fonte.get_ascent()))
        x += img.get_width()
    return sup


# ---------------------------------------------------------------------
# CUTSCENE FINAL (mesmo estilo da primeira: texto branco com fade em fundo preto)
# ---------------------------------------------------------------------
def criar_cutscene_final(centro):
    """Devolve (lista de CoisoFade, duração total em ms).
    Os tempos de cada frase estão nas chamadas abaixo: CoisoFade(imagem, pos, atraso, entrada, ficar, saida)."""
    f_texto = pygame.font.Font(FONTE_TEXTO, 40)
    f_chines = pygame.font.Font(FONTE_CHINES, 44)
    f_fim = pygame.font.Font(FONTE_TEXTO, 96)

    frase1 = f_texto.render("E então você finalmente alcança o DAO...", True, BRANCO)

    frase2 = renderizar_misto([
        ("se tornando o mais honrado entre o céu ", f_texto, BRANCO),
        ("天", f_chines, COR_IDEOGRAMA),                 # 天 = céu
        (" e a terra ", f_texto, BRANCO),
        ("地", f_chines, COR_IDEOGRAMA),                 # 地 = terra
    ])

    fim = f_fim.render("FIM", True, BRANCO)

    itens = [
        CoisoFade(frase1, centro, 0, 500, 3000, 500),
        CoisoFade(frase2, centro, 5000, 500, 4500, 500),
        CoisoFade(fim, centro, 12000, 1000, 2500, 1000),
    ]
    duracao = max(item.tempo for item in itens) + PAUSA_FINAL
    return itens, duracao


# ---------------------------------------------------------------------
# ABA DE RENASCIMENTO
# ---------------------------------------------------------------------
class AbaRenascimento:
    def __init__(self, area):
        """area: Rect do painel onde a aba é desenhada."""
        self.area = area

        self.f_titulo = pygame.font.Font(FONTE_TEXTO, 40)
        self.f_texto = pygame.font.Font(FONTE_TEXTO, 26)
        self.f_botao = pygame.font.Font(FONTE_TEXTO, 36)
        self.f_dao = pygame.font.Font(FONTE_CHINES, 140)

        a = area
        self.centro_mandala = (a.centerx, a.y + 270)
        self.rect_botao = pygame.Rect(0, 0, 380, 80)
        self.rect_botao.center = (a.centerx, a.y + 620)
        self.dao = self.f_dao.render("道", True, OURO_VIVO)

    def tratar_evento(self, evento):
        """Devolve True quando o botão Renascer é clicado (clique esquerdo)."""
        return (evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1
                and self.rect_botao.collidepoint(evento.pos))

    def desenhar(self, tela):
        a = self.area
        mouse = pygame.mouse.get_pos()

        titulo = self.f_titulo.render("Renascimento", True, MARROM)
        tela.blit(titulo, titulo.get_rect(midtop=(a.centerx, a.y + 22)))

        # mandala: anéis dourados, marcas de bússola e o ideograma do Dao no centro
        cx, cy = self.centro_mandala
        pygame.draw.circle(tela, DOURADO, (cx, cy), 150, 3)
        pygame.draw.circle(tela, DOURADO, (cx, cy), 138, 1)
        for i in range(8):
            direcao = pygame.math.Vector2(1, 0).rotate(i * 45)
            pygame.draw.line(tela, DOURADO, (cx, cy) + direcao * 150, (cx, cy) + direcao * 168, 3)
        pygame.draw.circle(tela, FUNDO_CARTA, (cx, cy), 120)
        pygame.draw.circle(tela, DOURADO, (cx, cy), 120, 2)
        tela.blit(self.dao, self.dao.get_rect(center=(cx, cy)))

        # texto
        y = a.y + 470
        for linha in ("Ao renascer, você deixa esta vida para trás", "e alcança o Dao."):
            img = self.f_texto.render(linha, True, MARROM)
            tela.blit(img, img.get_rect(midtop=(a.centerx, y)))
            y += 36

        # botão
        em_cima = self.rect_botao.collidepoint(mouse)
        pygame.draw.rect(tela, FUNDO_HOVER if em_cima else FUNDO_CARTA, self.rect_botao, border_radius=12)
        pygame.draw.rect(tela, DOURADO, self.rect_botao, 3, border_radius=12)
        img = self.f_botao.render("Renascer", True, CLARINHO)
        tela.blit(img, img.get_rect(center=self.rect_botao.center))
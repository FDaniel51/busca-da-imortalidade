import random
import pygame

# =====================================================================
#  MENU PRINCIPAL  -  módulo independente (precisa só do pygame)
#
#  Como usar no jogo:
#      from menu import MenuPrincipal
#      menu = MenuPrincipal((LARGURA, ALTURA))
#
#      acao = menu.tratar_evento(evento)    # devolve "iniciar", "sair" ou None
#      menu.desenhar(tela)                  # desenhe o fundo antes, o menu vai por cima
# =====================================================================

# ---------------------------------------------------------------------
# CONFIGURAÇÃO
# ---------------------------------------------------------------------
FONTE_CHINES = "fontes/NotoSansSC-Bold.ttf"
FONTE_TEXTO = "fontes/Cinzel-VariableFont_wght.ttf"

# Opções do menu: (ação devolvida, texto do botão). Para criar um botão novo, adicione uma linha.
OPCOES = [
    ("iniciar", "Iniciar"),
    ("sair", "Sair"),
]

TITULO_LINHA1 = "CAMINHO"
TITULO_LINHA2 = "DA IMORTALIDADE"
IDEOGRAMAS = "长生之道"            # "o caminho da longevidade / imortalidade"

DOURADO = pygame.Color("#BC9148")
OURO_VIVO = (240, 200, 100)
CREME_TITULO = (240, 218, 160)
CREME_TEXTO = pygame.Color("#DECC9A")
FUNDO_BOTAO = (62, 56, 50)
FUNDO_BOTAO_SEL = (98, 90, 82)

LARG_PAINEL = 860
ALT_PAINEL = 590
QTD_PARTICULAS = 45


# ---------------------------------------------------------------------
# FUNÇÕES DE APOIO
# ---------------------------------------------------------------------
def texto_com_sombra(texto, fonte, cor, espaco=0, sombra=4):
    """Texto com sombra, e com espaço extra entre as letras (se 'espaco' > 0)."""
    def espacado(cor_texto):
        imgs = [fonte.render(c, True, cor_texto) for c in texto]
        largura = sum(i.get_width() for i in imgs) + espaco * (len(imgs) - 1)
        sup = pygame.Surface((largura, max(i.get_height() for i in imgs)), pygame.SRCALPHA)
        x = 0
        for i in imgs:
            sup.blit(i, (x, 0))
            x += i.get_width() + espaco
        return sup

    principal = espacado(cor)
    escura = espacado((0, 0, 0))
    escura.set_alpha(150)
    sup = pygame.Surface((principal.get_width() + sombra, principal.get_height() + sombra), pygame.SRCALPHA)
    sup.blit(escura, (sombra, sombra))
    sup.blit(principal, (0, 0))
    return sup


def losango(sup, cor, centro, tam):
    x, y = centro
    pygame.draw.polygon(sup, cor, [(x, y - tam), (x + tam, y), (x, y + tam), (x - tam, y)])


def criar_ponto(raio):
    """Bolinha de luz: forte no centro, transparente nas bordas."""
    sup = pygame.Surface((raio * 2, raio * 2), pygame.SRCALPHA)
    for r in range(raio, 0, -1):
        alpha = int(255 * (1 - r / raio) ** 2)
        pygame.draw.circle(sup, (255, 220, 130, alpha), (raio, raio), r)
    return sup


# ---------------------------------------------------------------------
# CLASSE PRINCIPAL
# ---------------------------------------------------------------------
class MenuPrincipal:
    def __init__(self, tamanho_tela=(1920, 1080), opcoes=OPCOES):
        self.largura, self.altura = tamanho_tela
        self.opcoes = opcoes
        self.selecionado = 0
        self._t_anterior = None

        # fontes (criadas uma vez)
        self.f_ideogramas = pygame.font.Font(FONTE_CHINES, 60)
        self.f_titulo = pygame.font.Font(FONTE_TEXTO, 120)
        self.f_subtitulo = pygame.font.Font(FONTE_TEXTO, 40)
        self.f_botao = pygame.font.Font(FONTE_TEXTO, 40)
        self.f_dica = pygame.font.Font(FONTE_TEXTO, 20)

        self.rect_painel = pygame.Rect(0, 0, LARG_PAINEL, ALT_PAINEL)
        self.rect_painel.center = (self.largura // 2, self.altura // 2)

        self._criar_superficies()
        self._criar_botoes()
        self.pontos = [criar_ponto(r) for r in (4, 7, 11)]
        self.particulas = [self._nova_particula(espalhar=True) for _ in range(QTD_PARTICULAS)]

    # ------------------------------------------------------------------
    # EVENTOS
    # ------------------------------------------------------------------
    def tratar_evento(self, evento):
        """Teclado (setas/W/S, Enter, Espaço) e mouse. Devolve a ação escolhida ("iniciar", "sair"...) ou None."""
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_UP, pygame.K_w):
                self.selecionado = (self.selecionado - 1) % len(self.opcoes)
            elif evento.key in (pygame.K_DOWN, pygame.K_s):
                self.selecionado = (self.selecionado + 1) % len(self.opcoes)
            elif evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                return self.opcoes[self.selecionado][0]

        elif evento.type == pygame.MOUSEMOTION:
            for i, rect in enumerate(self.rects_botoes):
                if rect.collidepoint(evento.pos):
                    self.selecionado = i

        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for i, rect in enumerate(self.rects_botoes):
                if rect.collidepoint(evento.pos):
                    self.selecionado = i
                    return self.opcoes[i][0]
        return None

    # ------------------------------------------------------------------
    # PREPARAÇÃO (feita uma vez)
    # ------------------------------------------------------------------
    def _criar_superficies(self):
        # escurecimento do fundo, mais forte em cima e embaixo
        self.vinheta = pygame.Surface((self.largura, self.altura), pygame.SRCALPHA)
        for y in range(self.altura):
            distancia = abs(y - self.altura / 2) / (self.altura / 2)
            pygame.draw.line(self.vinheta, (8, 6, 10, 55 + int(130 * distancia ** 2)), (0, y), (self.largura, y))

        # painel central translúcido com moldura dupla e losangos nos cantos
        w, h = self.rect_painel.size
        self.painel = pygame.Surface((w, h), pygame.SRCALPHA)
        pygame.draw.rect(self.painel, (24, 19, 15, 175), (0, 0, w, h), border_radius=18)
        pygame.draw.rect(self.painel, DOURADO, (0, 0, w, h), 3, border_radius=18)
        pygame.draw.rect(self.painel, DOURADO, (12, 12, w - 24, h - 24), 1, border_radius=12)
        for canto in ((12, 12), (w - 12, 12), (12, h - 12), (w - 12, h - 12)):
            losango(self.painel, DOURADO, canto, 7)

        # divisória com losango no meio
        y_div, meio = 315, w // 2
        pygame.draw.line(self.painel, DOURADO, (meio - 260, y_div), (meio - 22, y_div), 2)
        pygame.draw.line(self.painel, DOURADO, (meio + 22, y_div), (meio + 260, y_div), 2)
        losango(self.painel, OURO_VIVO, (meio, y_div), 9)

        # títulos (posições em relação ao painel)
        self.t_ideogramas = texto_com_sombra(IDEOGRAMAS, self.f_ideogramas, OURO_VIVO, espaco=30, sombra=3)
        self.t_linha1 = texto_com_sombra(TITULO_LINHA1, self.f_titulo, CREME_TITULO, espaco=6, sombra=5)
        self.t_linha2 = texto_com_sombra(TITULO_LINHA2, self.f_subtitulo, CREME_TEXTO, espaco=10, sombra=3)
        self.dica = self.f_dica.render("Setas para escolher   |   Enter para confirmar", True, (205, 195, 165))
        self.dica.set_alpha(170)

    def _criar_botoes(self):
        cx, topo = self.rect_painel.centerx, self.rect_painel.y
        self.pos_ideogramas = (cx, topo + 70)
        self.pos_linha1 = (cx, topo + 175)
        self.pos_linha2 = (cx, topo + 262)

        self.rects_botoes = []
        y = topo + 395
        for i, _ in enumerate(self.opcoes):
            rect = pygame.Rect(0, 0, 380, 76)
            rect.center = (cx, y)
            self.rects_botoes.append(rect)
            y += 100
        self.textos_botoes = [self.f_botao.render(texto, True, CREME_TEXTO) for _, texto in self.opcoes]

    # ------------------------------------------------------------------
    # PARTÍCULAS DE QI (luzes douradas subindo devagar)
    # ------------------------------------------------------------------
    def _nova_particula(self, espalhar=False):
        return {
            "x": random.uniform(0, self.largura),
            "y": random.uniform(0, self.altura) if espalhar else self.altura + 20,
            "vx": random.uniform(-12, 12),
            "vy": random.uniform(-55, -18),
            "tam": random.choice((0, 0, 1, 2)),          # mais bolinhas pequenas que grandes
            "forca": random.uniform(0.4, 1.0),
        }

    def _atualizar_particulas(self, dt):
        for p in self.particulas:
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            if p["y"] < -20:
                p.update(self._nova_particula())

    # ------------------------------------------------------------------
    # DESENHO
    # ------------------------------------------------------------------
    def desenhar(self, tela):
        agora = pygame.time.get_ticks()
        dt = 0 if self._t_anterior is None else min(0.1, (agora - self._t_anterior) / 1000)
        self._t_anterior = agora
        self._atualizar_particulas(dt)

        tela.blit(self.vinheta, (0, 0))

        for p in self.particulas:                      # luzes: somem perto do topo e do chão
            margem = min(p["y"], self.altura - p["y"]) / 150
            alpha = int(230 * p["forca"] * max(0, min(1, margem)))
            ponto = self.pontos[p["tam"]]
            ponto.set_alpha(alpha)
            tela.blit(ponto, ponto.get_rect(center=(int(p["x"]), int(p["y"]))))

        tela.blit(self.painel, self.rect_painel.topleft)
        tela.blit(self.t_ideogramas, self.t_ideogramas.get_rect(center=self.pos_ideogramas))
        tela.blit(self.t_linha1, self.t_linha1.get_rect(center=self.pos_linha1))
        tela.blit(self.t_linha2, self.t_linha2.get_rect(center=self.pos_linha2))

        for i, rect in enumerate(self.rects_botoes):
            escolhido = i == self.selecionado
            pygame.draw.rect(tela, FUNDO_BOTAO_SEL if escolhido else FUNDO_BOTAO, rect, border_radius=12)
            pygame.draw.rect(tela, OURO_VIVO if escolhido else DOURADO, rect, 3 if escolhido else 2, border_radius=12)
            texto = self.textos_botoes[i]
            tela.blit(texto, texto.get_rect(center=rect.center))
            if escolhido:                              # losangos marcam o botão escolhido
                losango(tela, OURO_VIVO, (rect.left - 26, rect.centery), 8)
                losango(tela, OURO_VIVO, (rect.right + 26, rect.centery), 8)

        tela.blit(self.dica, self.dica.get_rect(midbottom=(self.largura // 2, self.altura - 28)))
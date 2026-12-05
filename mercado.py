import random

import pygame

from inventario import (
    ITENS,
    RARIDADES,
    formatar_bonus,
    formatar_efeito_condicional,
    quebrar_texto,
)


OFERTAS_INICIAIS = [
    "espada_ferro",
    "tunica_taoista",
    "pingente_jade",
    "bota_nuvem",
    "pilula_qi",
    "erva_espiritual",
]

PRECOS_QI = {
    "espada_ferro": 500,
    "bota_nuvem": 2500,
    "talisma_reuniao_espiritual": 1000,
    "coroa_nuvem_azul": 12000,
    "pilula_qi": 100,
    "erva_espiritual": 20,
}

PRECOS_ROCHAS = {
    "pingente_jade": 10,
    "anel_reuniao_qi": 4,
    "tesouro_jade": 15,
}

PRECOS_ESPECIAIS = {
    "tunica_taoista": (20000, 8),
    "fangtian_huaji": (150000, 10),
    "espelho_bagua": (120, 0),
    "sino_captura_almas": (10000, 2),
    "armadura_cem_batalhas": (125000, 1),
    "caldeirao_velho": (3000, 0),
}

EQUIPAMENTOS_MERCADO = (
    "espada_ferro",
    "tunica_taoista",
    "pingente_jade",
    "bota_nuvem",
    "anel_reuniao_qi",
    "talisma_reuniao_espiritual",
    "coroa_nuvem_azul",
    "tesouro_jade",
    "fangtian_huaji",
    "espelho_bagua",
    "sino_captura_almas",
    "armadura_cem_batalhas",
    "caldeirao_velho",
)

MARROM = pygame.Color("#4B261C")
DOURADO = pygame.Color("#BC9148")
CLARINHO = pygame.Color("#DECC9A")
CINZA = pygame.Color("#8C8577")


class Mercado:
    def __init__(self, area, inventario, cultivo, missoes, seitas=None):
        self.area = area
        self.inventario = inventario
        self.cultivo = cultivo
        self.missoes = missoes
        self.seitas = seitas
        self.ofertas = [self._criar_oferta(id_item) for id_item in OFERTAS_INICIAIS]
        self.f_titulo = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 40)
        self.f_nome = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 23)
        self.f_texto = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 17)
        self.f_preco = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 14)
        self.f_chines = pygame.font.Font("fontes/NotoSansSC-Bold.ttf", 23)
        self.f_aviso = pygame.font.Font("fontes/Cinzel-VariableFont_wght.ttf", 20)
        self.botoes = []
        self.mensagem = ""
        self.mensagem_ate = 0

    def tratar_evento(self, evento):
        if evento.type != pygame.MOUSEBUTTONDOWN or evento.button != 1:
            return False
        for indice, botao in enumerate(self.botoes):
            if botao is not None and botao.collidepoint(evento.pos):
                self.comprar(indice)
                return True
        return False

    def comprar(self, indice):
        oferta = self.ofertas[indice]
        if oferta is None:
            return False
        id_item = oferta["id"]
        item = ITENS[id_item]

        if item["tipo"] == "equipamento" and (
            self.inventario.tem(id_item) or id_item in self.inventario.equipado.values()
        ):
            self._avisar("Você já possui esse equipamento.")
            return False
        if self.cultivo.qi < oferta["preco_qi"]:
            self._avisar("Qi insuficiente.")
            return False
        if self.missoes.rochas_espirituais < oferta["preco_rochas"]:
            self._avisar("Rochas espirituais insuficientes.")
            return False
        if self.inventario.adicionar(id_item) > 0:
            self._avisar("Mochila cheia!")
            return False

        self.cultivo.pagar(oferta["preco_qi"])
        if oferta["preco_rochas"]:
            self.missoes.gastar_rochas(oferta["preco_rochas"])
        if id_item == "sino_captura_almas" and self.seitas is not None:
            self.seitas.bloquear_lado("ortodoxo")
        if item["tipo"] == "equipamento":
            candidatos = [
                candidato for candidato in EQUIPAMENTOS_MERCADO
                if candidato != id_item
                and candidato not in {
                    oferta_atual["id"] for oferta_atual in self.ofertas
                    if oferta_atual is not None
                }
                and not self.inventario.tem(candidato)
                and candidato not in self.inventario.equipado.values()
            ]
            if candidatos:
                novo_item = random.choice(candidatos)
                self.ofertas[indice] = self._criar_oferta(novo_item)
            else:
                self.ofertas[indice] = None

        self._avisar(f"{item['nome']} adicionado ao inventário.")
        return True

    @staticmethod
    def _preco(id_item):
        return PRECOS_QI.get(id_item, 160)

    def _criar_oferta(self, id_item):
        if id_item in PRECOS_ESPECIAIS:
            preco_qi, preco_rochas = PRECOS_ESPECIAIS[id_item]
        elif id_item in PRECOS_ROCHAS:
            preco_qi, preco_rochas = 0, PRECOS_ROCHAS[id_item]
        else:
            preco_qi = self._preco(id_item)
            preco_rochas = 0
        return {"id": id_item, "preco_qi": preco_qi, "preco_rochas": preco_rochas}

    def _avisar(self, texto):
        self.mensagem = texto
        self.mensagem_ate = pygame.time.get_ticks() + 2200

    def desenhar(self, tela):
        area = self.area
        titulo = self.f_titulo.render("Mercado", True, MARROM)
        tela.blit(titulo, titulo.get_rect(midtop=(area.centerx, area.y + 18)))
        saldos = self.f_texto.render(
            f"Qi: {self.cultivo.qi}  |  Rochas espirituais: {self.missoes.rochas_espirituais}",
            True,
            MARROM,
        )
        tela.blit(saldos, saldos.get_rect(midtop=(area.centerx, area.y + 70)))

        largura = 350
        altura = 285
        espaco_x = 25
        espaco_y = 25
        x_inicial = area.centerx - (largura * 3 + espaco_x * 2) // 2
        y_inicial = area.y + 115
        self.botoes = []

        for indice, oferta in enumerate(self.ofertas):
            coluna, linha = indice % 3, indice // 3
            x = x_inicial + coluna * (largura + espaco_x)
            y = y_inicial + linha * (altura + espaco_y)
            cartao = pygame.Rect(x, y, largura, altura)
            if oferta is None:
                pygame.draw.rect(tela, (38, 31, 24), cartao, border_radius=10)
                pygame.draw.rect(tela, DOURADO, cartao, 2, border_radius=10)
                fechado = self.f_nome.render("Loja fechada no momento", True, CLARINHO)
                tela.blit(fechado, fechado.get_rect(center=cartao.center))
                self.botoes.append(None)
                continue

            item = ITENS[oferta["id"]]
            cor = RARIDADES[item["raridade"]]
            pygame.draw.rect(tela, (38, 31, 24), cartao, border_radius=10)
            pygame.draw.rect(tela, cor, cartao, 2, border_radius=10)

            nome = self.f_nome.render(item["nome"], True, CLARINHO)
            tela.blit(nome, nome.get_rect(midtop=(cartao.centerx, y + 14)))
            nome_chines = item["nome_chines"]
            chines = self.f_chines.render(nome_chines, True, DOURADO)
            tela.blit(chines, chines.get_rect(midtop=(cartao.centerx, y + 47)))

            tipo = item["tipo"].capitalize()
            raridade = self.f_texto.render(f"{item['raridade']} · {tipo}", True, cor)
            tela.blit(raridade, raridade.get_rect(midtop=(cartao.centerx, y + 82)))

            texto_y = y + 112
            for linha_texto in quebrar_texto(item["descricao"], self.f_texto, largura - 32)[:3]:
                imagem = self.f_texto.render(linha_texto, True, CLARINHO)
                tela.blit(imagem, (x + 16, texto_y))
                texto_y += 22

            for chave, valor in item["bonus"].items():
                descricao_bonus = formatar_bonus(chave, valor)
                for linha_bonus in quebrar_texto(descricao_bonus, self.f_texto, largura - 32):
                    bonus = self.f_texto.render(linha_bonus, True, (120, 220, 150))
                    tela.blit(bonus, (x + 16, texto_y + 3))
                    texto_y += 21
            for efeito in item["efeitos_condicionais"]:
                descricao_efeito = formatar_efeito_condicional(efeito)
                for linha_efeito in quebrar_texto(descricao_efeito, self.f_texto, largura - 32):
                    bonus = self.f_texto.render(linha_efeito, True, (120, 220, 150))
                    tela.blit(bonus, (x + 16, texto_y + 3))
                    texto_y += 21

            preco_qi = oferta["preco_qi"]
            preco_rochas = oferta["preco_rochas"]
            tem_qi = self.cultivo.qi >= preco_qi
            tem_rochas = self.missoes.rochas_espirituais >= preco_rochas
            cor_preco = CLARINHO if tem_qi and tem_rochas else CINZA
            custos = []
            if preco_qi:
                custos.append(f"{preco_qi} Qi")
            if preco_rochas:
                custos.append(f"{preco_rochas} Rochas espirituais")
            for linha, custo in enumerate(custos):
                texto_preco = self.f_preco.render(custo, True, cor_preco)
                tela.blit(texto_preco, (x + 16, y + altura - 39 + linha * 16))

            botao = pygame.Rect(x + largura - 132, y + altura - 47, 112, 38)
            self.botoes.append(botao)
            cor_botao = (107, 56, 40) if botao.collidepoint(pygame.mouse.get_pos()) else (75, 38, 28)
            pygame.draw.rect(tela, cor_botao, botao, border_radius=7)
            pygame.draw.rect(tela, DOURADO, botao, 2, border_radius=7)
            texto_botao = self.f_texto.render("Comprar", True, CLARINHO)
            tela.blit(texto_botao, texto_botao.get_rect(center=botao.center))

        if pygame.time.get_ticks() < self.mensagem_ate:
            aviso = self.f_aviso.render(self.mensagem, True, DOURADO)
            tela.blit(aviso, aviso.get_rect(midbottom=(area.centerx, area.bottom - 8)))

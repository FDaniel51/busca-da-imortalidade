from math import ceil, log10

from tecnicas import TECNICAS
class Cultivo:
    '''Classe que rege todos os aspectos da cultivação'''

    def __init__(self):
        self.qi = 0
        self.acumulador_clique = 0.0
        self.talento_atual = None  # o talento sorteado (ou None)
        self.bonus_talento = 0.0  # % de Qi a mais (12.4 = +12,4%)
        self.giros_talento = 0
        self.qi_por_clique = 1
        self.nivel_atual = 0
        self.niveis_tecnicas = {
    id_tecnica: 0
    for id_tecnica in TECNICAS
}

        self.niveis = [
    ("Refino de Qi", 0),
    ("Estabelecimento de Fundação", 20),
    ("Núcleo Dourado", 1000),
    ("Alma Nascente", 50000),
    ("Transformação Espiritual", 2500000),
]
        self.acumulador_tempo = 0.0

    def cultivar(self, bonus_clique=0, multiplicador_extra=1.0):
        self.acumulador_clique += (self.qi_por_clique + bonus_clique) * self.multiplicador_talento() * multiplicador_extra
        ganho = int(self.acumulador_clique)
        self.qi += ganho
        self.acumulador_clique -= ganho

    def custo_proximo_nivel(self, custo_refino_pct=0):
        if self.nivel_atual >= len(self.niveis) - 1:
            return None
        custo_base = self.niveis[self.nivel_atual + 1][1]
        return max(0, int(custo_base * (1 + custo_refino_pct / 100)))

    def pode_refinar(self, custo_refino_pct=0):
        """Essa função é auxiliar"""
        custo = self.custo_proximo_nivel(custo_refino_pct)
        return custo is not None and self.qi >= custo

    def refinar(self, custo_refino_pct=0):
        if not self.pode_refinar(custo_refino_pct):
            return False
        self.qi -= self.custo_proximo_nivel(custo_refino_pct)
        self.nivel_atual += 1
        return True


    def nome_nivel(self):
        return self.niveis[self.nivel_atual][0]


    def nome_proximo_nivel(self):
        if self.nivel_atual >= len(self.niveis) - 1:
            return None
        return self.niveis[self.nivel_atual + 1][0]

    def custo_tecnica(self, id_tecnica):
        nivel = self.niveis_tecnicas[id_tecnica]
        return ceil(TECNICAS[id_tecnica]["custo"] * 1.5 ** nivel)

    def comprar_tecnica(self, id_tecnica):
        custo = self.custo_tecnica(id_tecnica)
        if self.qi < custo:
            return False
        self.qi -= custo
        self.niveis_tecnicas[id_tecnica] += 1
        return True

    def calcula_ganho_automatico_por_segundo(self):
        ganho_total = 0
        for id_tecnica, nivel in self.niveis_tecnicas.items():
            tecnica = TECNICAS[id_tecnica]
            ganho_total += nivel * tecnica["ganho_por_nivel"]

        return ganho_total

    def ganhar_automaticamente(self, segundos, bonus_por_segundo=0, multiplicador_extra=1.0):
        if segundos <= 0:
            return
        ganho_por_segundo = self.calcula_ganho_automatico_por_segundo() + bonus_por_segundo
        self.acumulador_tempo += segundos * ganho_por_segundo * self.multiplicador_talento() * multiplicador_extra
        qi_ganho = int(self.acumulador_tempo)
        if qi_ganho > 0:
            self.qi += qi_ganho
            self.acumulador_tempo -= qi_ganho

    def multiplicador_talento(self):
        return 1 + self.bonus_talento / 100

    def pagar(self, custo):
        """Tira Qi se tiver o suficiente. Devolve True se pagou."""
        if self.qi < custo:
            return False
        self.qi -= custo
        return True

    @property
    def custo_giro_talento(self):
        return ceil(500 * (1 + 20 * log10(self.giros_talento + 1)))

    def custo_giro_talento_com_bonus(self, desconto_pct=0):
        return max(1, ceil(self.custo_giro_talento * (1 + desconto_pct / 100)))

    def pagar_giro_talento(self, desconto_pct=0):
        if not self.pagar(self.custo_giro_talento_com_bonus(desconto_pct)):
            return False
        self.giros_talento += 1
        return True

    def definir_talento(self, talento, percentual):
        self.talento_atual = talento
        self.bonus_talento = percentual
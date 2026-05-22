# -*- coding: utf-8 -*-
"""
Base Legislativa do Agente ICMS-ST — versao CORRIGIDA
Fonte principal: Planilha SEFAZ-SP v0085 (vigencia 01/01/2026) — Convenio ICMS 52/17
Fonte complementar: CONFAZ / legislacoes estaduais

Estrutura da planilha oficial:
  - Cada aba = um segmento (ANEXO do Convenio 52/17)
  - MVA armazenado como decimal: 0.7215 = 72,15%
  - Aliquota interna como decimal: 0.18 = 18%
  - Op. Interna S/N = se SP adota ST internamente no segmento
"""

# ────────────────────────────────────────────────────────────────────
# ALIQUOTAS INTERESTADUAIS (Resolucao SF 22/1989)
# ────────────────────────────────────────────────────────────────────

UF_SUL_SUDESTE = {"SP", "RJ", "MG", "PR", "RS", "SC"}

def get_aliquota_interestadual(uf_origem: str, uf_destino: str, crt: str = "3") -> float:
    if uf_origem == uf_destino:
        return 0.0
    if uf_origem in UF_SUL_SUDESTE:
        if uf_destino in UF_SUL_SUDESTE:
            return 12.0
        return 7.0
    return 12.0


# ────────────────────────────────────────────────────────────────────
# ALIQUOTAS INTERNAS POR ESTADO — padrao geral
# Fonte: legislacoes estaduais vigentes 2024/2025
# ────────────────────────────────────────────────────────────────────

ALIQUOTAS_INTERNAS_GERAL = {
    "AC": 17.0, "AL": 17.0, "AM": 20.0, "AP": 18.0, "BA": 19.0,
    "CE": 20.0, "DF": 20.0, "ES": 17.0, "GO": 17.0, "MA": 20.0,
    "MG": 18.0, "MS": 17.0, "MT": 17.0, "PA": 19.0, "PB": 18.0,
    "PE": 20.5, "PI": 21.0, "PR": 19.0, "RJ": 20.0, "RN": 18.0,
    "RO": 19.5, "RR": 20.0, "RS": 17.0, "SC": 17.0, "SE": 18.0,
    "SP": 18.0, "TO": 18.0,
}

def get_aliquota_interna(uf: str, segmento: str = "geral") -> float:
    return float(ALIQUOTAS_INTERNAS_GERAL.get(uf.upper(), 18.0))


# ────────────────────────────────────────────────────────────────────
# FCP — FUNDO DE COMBATE A POBREZA
# ────────────────────────────────────────────────────────────────────

FCP_ESTADOS = {
    "AL": 2.0, "AM": 2.0, "AP": 2.0, "BA": 2.0, "CE": 2.0,
    "MA": 2.0, "PA": 2.0, "PB": 2.0, "PE": 2.0, "PI": 2.0,
    "RN": 2.0, "RO": 2.0, "RR": 2.0, "SE": 2.0, "TO": 2.0,
    "RJ": 2.0, "ES": 2.0, "MT": 2.0, "GO": 2.0, "AC": 2.0,
    "MG": 0.0, "SP": 0.0, "PR": 0.0, "RS": 0.0, "SC": 0.0,
    "MS": 0.0, "DF": 0.0,
}

def get_fcp(uf: str) -> float:
    return float(FCP_ESTADOS.get(uf.upper(), 0.0))


# ────────────────────────────────────────────────────────────────────
# PROTOCOLOS E CONVENIOS POR SEGMENTO CEST
#
# Estrutura: cest_prefixo (2 dig) → uf_par → dados do acordo
# Representa o acordo bilateral entre SP e a UF listada.
# Fonte: planilha SEFAZ-SP v0085 + CONFAZ
# ────────────────────────────────────────────────────────────────────

PROTOCOLOS_POR_SEGMENTO = {
    # ── CEST 01 — Autopecas ── (Protocolo ICMS 41/2008)
    "01": {
        "AC": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "AL": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "AM": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "AP": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "BA": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "CE": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "DF": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "GO": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "MA": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "MG": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "MS": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "MT": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "PA": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "PB": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "PE": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "PI": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "PR": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "RJ": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "RN": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "RO": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "RR": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "RS": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "SC": {"numero": "PT 106/2012", "lei": "Protocolo ICMS 106/2012"},
        "SE": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
        "TO": {"numero": "PT 41/2008", "lei": "Protocolo ICMS 41/2008"},
    },
    # ── CEST 03 — Bebidas Frias (cervejas, refrigerantes, aguas) ──
    "03": {
        "AC": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "AL": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "AM": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "AP": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "BA": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "CE": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "DF": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "ES": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "GO": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "MA": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "MG": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "MS": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "MT": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "PA": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "PB": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "PE": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "PI": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "PR": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "RJ": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "RN": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "RO": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "RR": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "RS": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "SC": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "SE": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
        "TO": {"numero": "PT 11/1991", "lei": "Protocolo ICMS 11/1991"},
    },
    # ── CEST 04 — Cigarros ── (Convenio ICMS 111/2017)
    "04": {
        "_TODOS": {"numero": "CV 111/2017", "lei": "Convenio ICMS 111/2017 — todas as UFs"},
    },
    # ── CEST 05 — Cimentos ── (Protocolo ICMS 11/1985)
    "05": {
        "AC": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "AL": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "AM": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "BA": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "CE": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "ES": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "GO": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "MG": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "MS": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "MT": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "PA": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "PB": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "PE": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "PI": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "PR": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "RJ": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "RN": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "RS": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "SC": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
        "SE": {"numero": "PT 11/1985", "lei": "Protocolo ICMS 11/1985"},
    },
    # ── CEST 08 — Ferramentas ── (Protocolo ICMS 27/2009 — MG; PT 159/09)
    "08": {
        "MG": {"numero": "PT 27/2009", "lei": "Protocolo ICMS 27/2009"},
        "PR": {"numero": "PT 159/2009", "lei": "Protocolo ICMS 159/2009"},
        "RJ": {"numero": "PT 159/2009", "lei": "Protocolo ICMS 159/2009"},
        "RS": {"numero": "PT 27/2009",  "lei": "Protocolo ICMS 27/2009"},
    },
    # ── CEST 10 — Material de Construcao ── PT 32/09 inclui SP, MG, PR, RS, BA e outros
    "10": {
        "BA": {"numero": "PT 104/2009", "lei": "Protocolo ICMS 104/2009"},
        "ES": {"numero": "PT 32/2009",  "lei": "Protocolo ICMS 32/2009"},
        "GO": {"numero": "PT 32/2009",  "lei": "Protocolo ICMS 32/2009"},
        "MG": {"numero": "PT 32/2009",  "lei": "Protocolo ICMS 32/2009"},
        "MS": {"numero": "PT 32/2009",  "lei": "Protocolo ICMS 32/2009"},
        "MT": {"numero": "PT 32/2009",  "lei": "Protocolo ICMS 32/2009"},
        "PR": {"numero": "PT 32/2009",  "lei": "Protocolo ICMS 32/2009"},
        "RJ": {"numero": "PT 32/2014",  "lei": "Protocolo ICMS 32/2014"},
        "RN": {"numero": "PT 32/2009",  "lei": "Protocolo ICMS 32/2009"},
        "RS": {"numero": "PT 92/2009",  "lei": "Protocolo ICMS 92/2009"},
        "SC": {"numero": "PT 32/2009",  "lei": "Protocolo ICMS 32/2009"},
    },
    # ── CEST 11 — Materiais de Limpeza ── PT 33/09 inclui SP, MG, PR e outros
    "11": {
        "MG": {"numero": "PT 33/2009", "lei": "Protocolo ICMS 33/2009"},
        "PE": {"numero": "PT 23/2014", "lei": "Protocolo ICMS 23/2014"},
        "PR": {"numero": "PT 33/2009", "lei": "Protocolo ICMS 33/2009"},
        "RJ": {"numero": "PT 34/2014", "lei": "Protocolo ICMS 34/2014"},
        "RS": {"numero": "PT 33/2009", "lei": "Protocolo ICMS 33/2009"},
        "SC": {"numero": "PT 33/2009", "lei": "Protocolo ICMS 33/2009"},
    },
    # ── CEST 12 — Materiais Eletricos ── PT 39/09 inclui SP, MG, PR e outros
    "12": {
        "ES": {"numero": "PT 39/2009", "lei": "Protocolo ICMS 39/2009"},
        "MG": {"numero": "PT 39/2009", "lei": "Protocolo ICMS 39/2009"},
        "MS": {"numero": "PT 39/2009", "lei": "Protocolo ICMS 39/2009"},
        "PR": {"numero": "PT 39/2009", "lei": "Protocolo ICMS 39/2009"},
        "RJ": {"numero": "PT 39/2009", "lei": "Protocolo ICMS 39/2009"},
        "RS": {"numero": "PT 39/2009", "lei": "Protocolo ICMS 39/2009"},
        "SC": {"numero": "PT 39/2009", "lei": "Protocolo ICMS 39/2009"},
    },
    # ── CEST 16 — Pneus ── CV 85/93 (maioria) / CV 102/17 (MG, BA, RJ, RS)
    "16": {
        "AC":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "AL":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "AM":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "AP":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "BA":  {"numero": "CV 102/2017", "lei": "Convenio ICMS 102/2017"},
        "CE":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "DF":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "ES":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "GO":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "MA":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "MG":  {"numero": "CV 102/2017", "lei": "Convenio ICMS 102/2017"},
        "MS":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "MT":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "PA":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "PB":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "PE":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "PI":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "PR":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "RJ":  {"numero": "CV 102/2017", "lei": "Convenio ICMS 102/2017"},
        "RN":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "RO":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "RR":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "RS":  {"numero": "CV 102/2017", "lei": "Convenio ICMS 102/2017"},
        "SC":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "SE":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
        "TO":  {"numero": "CV 85/1993",  "lei": "Convenio ICMS 85/1993"},
    },
    # ── CEST 17 — Produtos Alimenticios ──
    "17": {
        "MG": {"numero": "PT 28/2009",  "lei": "Protocolo ICMS 28/2009"},
        "PR": {"numero": "PT 108/2013", "lei": "Protocolo ICMS 108/2013"},
        "RJ": {"numero": "PT 45/2013",  "lei": "Protocolo ICMS 45/2013"},
        "SC": {"numero": "PT 119/2012", "lei": "Protocolo ICMS 119/2012"},
    },
    # ── CEST 19 — Papelaria ── PT 40/09 inclui SP, MG, PR e outros
    "19": {
        "AL": {"numero": "PT 12/2017",  "lei": "Protocolo ICMS 12/2017"},
        "BA": {"numero": "PT 109/2009", "lei": "Protocolo ICMS 109/2009"},
        "ES": {"numero": "PT 40/2009",  "lei": "Protocolo ICMS 40/2009"},
        "MG": {"numero": "PT 40/2009",  "lei": "Protocolo ICMS 40/2009"},
        "MS": {"numero": "PT 40/2009",  "lei": "Protocolo ICMS 40/2009"},
        "PR": {"numero": "PT 40/2009",  "lei": "Protocolo ICMS 40/2009"},
        "RJ": {"numero": "PT 135/2013", "lei": "Protocolo ICMS 135/2013"},
        "RS": {"numero": "PT 40/2009",  "lei": "Protocolo ICMS 40/2009"},
        "SC": {"numero": "PT 40/2009",  "lei": "Protocolo ICMS 40/2009"},
    },
    # ── CEST 20 — HPPC (Higiene Pessoal, Perfumaria e Cosmeticos) ──
    "20": {
        "MG": {"numero": "PT 36/2009",  "lei": "Protocolo ICMS 36/2009"},
        "PR": {"numero": "PT 164/2010", "lei": "Protocolo ICMS 164/2010"},
        "RJ": {"numero": "PT 104/2012", "lei": "Protocolo ICMS 104/2012"},
        "RS": {"numero": "PT 98/2009",  "lei": "Protocolo ICMS 98/2009"},
    },
    # ── CEST 21 — Eletronicos e Eletrodomesticos ── PT 31/09 inclui SP, MG, PR e outros
    "21": {
        "BA": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
        "ES": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
        "GO": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
        "MG": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
        "MS": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
        "MT": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
        "PR": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
        "RJ": {"numero": "PT 136/2013", "lei": "Protocolo ICMS 136/2013"},
        "RS": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
        "SC": {"numero": "PT 31/2009",  "lei": "Protocolo ICMS 31/2009"},
    },
    # ── CEST 22 — Racoes para Animais Domesticos ── PT 26/04 (amplo)
    "22": {
        "AC": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "AL": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "AM": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "AP": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "CE": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "DF": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "ES": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "MA": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "MG": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "MS": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "MT": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "PA": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "PB": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "PE": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "PI": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "PR": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "RJ": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "RN": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "RO": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "RR": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "RS": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "SC": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "SE": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
        "TO": {"numero": "PT 26/2004", "lei": "Protocolo ICMS 26/2004"},
    },
    # ── CEST 23 — Sorvetes ── PT 20/05 (amplo)
    "23": {
        "AC": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "AL": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "AM": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "AP": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "BA": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "CE": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "DF": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "ES": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "GO": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "MA": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "MG": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "MS": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "MT": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "PA": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "PB": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "PE": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "PI": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "PR": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "RJ": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "RN": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "RO": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "RR": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "RS": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "SC": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "SE": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
        "TO": {"numero": "PT 20/2005", "lei": "Protocolo ICMS 20/2005"},
    },
    # ── CEST 24 — Tintas e Vernizes ── CV 118/17 (todas as UFs)
    "24": {
        "_TODOS": {"numero": "CV 118/2017", "lei": "Convenio ICMS 118/2017 — todas as UFs"},
    },
    # ── CEST 25 — Automoveis ── CV 199/17 (todas as UFs)
    "25": {
        "_TODOS": {"numero": "CV 199/2017", "lei": "Convenio ICMS 199/2017 — todas as UFs"},
    },
    # ── CEST 26 — Motos ── CV 200/17 (todas as UFs)
    "26": {
        "_TODOS": {"numero": "CV 200/2017", "lei": "Convenio ICMS 200/2017 — todas as UFs"},
    },
}

def buscar_protocolo(uf_origem: str, uf_destino: str, cest: str) -> dict | None:
    """
    Busca protocolo/convenio ST para o par de UFs e segmento CEST.
    Logica: identifica a UF que NAO e SP (ou a UF destino) e busca no dicionario.
    Retorna dict com 'numero' e 'lei' ou None se nao encontrado.
    """
    if not cest:
        return None

    cest_limpo = cest.replace(".", "").strip()
    prefixo = cest_limpo[:2] if len(cest_limpo) >= 2 else ""
    if not prefixo:
        return None

    segmento = PROTOCOLOS_POR_SEGMENTO.get(prefixo, {})
    if not segmento:
        return None

    # Verifica se e um convenio nacional (_TODOS)
    if "_TODOS" in segmento:
        return segmento["_TODOS"]

    # UF "par" = a outra UF (nao SP). Em operacoes interestaduais, pode ser origem ou destino.
    for uf_par in [uf_destino, uf_origem]:
        dados = segmento.get(uf_par.upper())
        if dados:
            return dados

    return None


# ────────────────────────────────────────────────────────────────────
# TABELA MVA POR CEST
# Fonte: Planilha SEFAZ-SP v0085 — Convenio ICMS 52/17
# ATENCAO: MVA da planilha e decimal (0.7215 = 72,15%)
#          Aqui armazenamos ja em percentual (72.15) para uso direto.
#
# Estrutura:
#   cest_prefixo → {
#     descricao, mva_original (%), mva_interdependentes (%),
#     aliq_interna_sp (%), op_interna_sp (bool),
#     monofasico (bool), pmpf (bool),
#     notas
#   }
# ────────────────────────────────────────────────────────────────────

MVA_POR_CEST = {
    # CEST 01 — Autopecas
    # MVA Regra Geral: 0.7215 → 72.15%  |  Indice Fidelizacao: 0.4719 → 47.19%
    # Aliquota interna SP: 18%  |  Op. Interna: S
    "01": {
        "descricao": "Autopecas e acessorios para veiculos",
        "mva_original": 72.15,
        "mva_fidelizacao": 47.19,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "notas": "Baterias automotivas tem MVA especial (209,34%) e PFC por marca/Ah. CEST 01.053.xx",
        # Excecoes por CEST especifico
        "excecoes": {
            "01.053.00": {"descricao": "Baterias automotivas (carros)", "mva_original": 209.34},
            "01.053.01": {"descricao": "Baterias automotivas (motos)", "mva_original": 222.83},
            "01.054.00": {"descricao": "Baterias estacionarias", "mva_original": 209.34},
        }
    },
    # CEST 02 — Bebidas Quentes (alcoolicas exceto cerveja) — SP NAO adota ST interna
    "02": {
        "descricao": "Bebidas alcoolicas (exceto cerveja e chope)",
        "mva_original": 0.0,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": False,
        "notas": "SP nao adota ST internamente para este segmento (Op. Interna = N)",
    },
    # CEST 03 — Bebidas Frias (cervejas, refrigerantes, aguas, isotonicos)
    # MVA Regra Geral: 1.40 → 140%  |  Acima 300ml ate 500ml: 2.50 → 250%
    # Antecipacao varejista: 32% (>500ml-2L), 58% (ate 500ml), 92% (ate 300ml)
    "03": {
        "descricao": "Bebidas frias: cervejas, chopes, refrigerantes, aguas e outras",
        "mva_original": 140.0,
        "mva_acima_300_ate_500ml": 250.0,
        "mva_antecipacao_varejista_ate500ml": 58.0,
        "mva_antecipacao_varejista_acima500ml_2L": 32.0,
        "mva_antecipacao_varejista_ate300ml": 92.0,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "notas": "Usa PMPF quando disponivel. MVA varia por volume e condicao do varejista.",
        "pmpf": True,
    },
    # CEST 04 — Cigarros e derivados do fumo
    "04": {
        "descricao": "Cigarros, charutos, cigarrilhas e outros derivados do fumo",
        "mva_original": 50.0,
        "aliq_interna_sp": 32.0,  # 30% ICMS + 2% FECOEP
        "op_interna_sp": True,
        "notas": "Aliquota 32% = 30% ICMS + 2% FECOEP. Usa preco sugerido do fabricante.",
    },
    # CEST 05 — Cimentos
    # MVA: 0.5669 → 56,69%  |  Aliquota interna SP: 18%
    "05": {
        "descricao": "Cimentos de qualquer tipo",
        "mva_original": 56.69,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "notas": "PFC por tipo e peso: CP II 50kg R$32,89; CP II 25kg R$21,52; CP III 50kg R$29,21; CP V 40kg R$26,14",
        "pfc": {
            "CP II Saco 50 Kg": 32.89,
            "CP II Saco 25 Kg": 21.52,
            "CP III Saco 50 Kg": 29.21,
            "CP V Saco 40 Kg": 26.14,
        },
    },
    # CEST 08 — Ferramentas
    # MVA varia por item: 43% a 107%
    "08": {
        "descricao": "Ferramentas",
        "mva_original": 58.0,  # media representativa
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "notas": "MVA varia por CEST especifico. Alguns itens com aliquota reduzida (5,6% ou 8,8% ou 12%)",
        "excecoes": {
            "08.001.00": {"mva_original": 77.0, "aliq_interna": 18.0},
            "08.002.00": {"mva_original": 61.0, "aliq_interna": 18.0},
            "08.003.00": {"mva_original": 55.0, "aliq_interna": 18.0},
            "08.004.00": {"mva_original": 43.0, "aliq_interna": 5.6},  # reducao BC
            "08.005.00": {"mva_original": 52.0, "aliq_interna": 18.0},
            "08.006.00": {"mva_original": 58.0, "aliq_interna": 18.0},
            "08.007.00": {"mva_original": 47.0, "aliq_interna": 18.0},
            "08.008.00": {"mva_original": 62.0, "aliq_interna": 18.0},
            "08.009.00": {"mva_original": 57.0, "aliq_interna": 18.0},
            "08.010.00": {"mva_original": 107.0,"aliq_interna": 18.0},
            "08.011.00": {"mva_original": 54.0, "aliq_interna": 18.0},
            "08.012.00": {"mva_original": 58.0, "aliq_interna": 18.0},
            "08.013.00": {"mva_original": 50.0, "aliq_interna": 8.8},  # reducao BC
            "08.014.00": {"mva_original": 61.0, "aliq_interna": 18.0},
            "08.015.00": {"mva_original": 59.0, "aliq_interna": 18.0},
            "08.016.00": {"mva_original": 68.0, "aliq_interna": 18.0},
            "08.017.00": {"mva_original": 71.0, "aliq_interna": 18.0},
            "08.019.00": {"mva_original": 54.0, "aliq_interna": 8.8},  # reducao BC
            "08.022.00": {"mva_original": 58.0, "aliq_interna": 12.0},
            "08.023.00": {"mva_original": 58.0, "aliq_interna": 12.0},
        },
    },
    # CEST 09 — Lampadas — SP NAO adota ST interna
    "09": {
        "descricao": "Lampadas, reatores e starters",
        "mva_original": 0.0,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": False,
        "notas": "SP nao adota ST internamente para lampadas (Op. Interna = N)",
    },
    # CEST 10 — Material de Construcao
    # MVA varia muito: 35% a 179%  |  Aliquota: 12% ou 18% dependendo do item
    "10": {
        "descricao": "Material de construcao e congeneres",
        "mva_original": 58.0,  # media representativa
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "notas": "MVA e aliquota variam por CEST e NCM. Muitos itens com 12%.",
        "excecoes": {
            "10.001.00": {"mva_original": 35.0, "aliq_interna": 18.0},  # Tintas/vernizes (tintas aqui; CEST 24 tb)
            "10.002.00": {"mva_original": 40.0, "aliq_interna": 18.0},
            "10.003.00": {"mva_original": 45.0, "aliq_interna": 12.0},
            "10.004.00": {"mva_original": 65.0, "aliq_interna": 18.0},
            "10.005.00": {"mva_original": 45.0, "aliq_interna": 18.0},
            "10.006.00": {"mva_original": 80.0, "aliq_interna": 18.0},
            "10.007.00": {"mva_original": 56.0, "aliq_interna": 18.0},
            "10.008.00": {"mva_original": 99.0, "aliq_interna": 18.0},
            "10.009.00": {"mva_original": 72.0, "aliq_interna": 18.0},
            "10.010.00": {"mva_original": 85.0, "aliq_interna": 18.0},
            "10.011.00": {"mva_original": 85.0, "aliq_interna": 18.0},
            "10.012.00": {"mva_original": 91.0, "aliq_interna": 12.0},
            "10.013.00": {"mva_original": 47.0, "aliq_interna": 18.0},
            "10.014.00": {"mva_original": 52.0, "aliq_interna": 18.0},
            "10.015.00": {"mva_original": 84.0, "aliq_interna": 18.0},
            "10.016.00": {"mva_original": 84.0, "aliq_interna": 18.0},
            "10.018.00": {"mva_original": 77.0, "aliq_interna": 18.0},
            "10.020.00": {"mva_original": 94.0, "aliq_interna": 18.0},
            "10.021.00": {"mva_original": 66.0, "aliq_interna": 18.0},
            "10.022.00": {"mva_original": 67.0, "aliq_interna": 12.0},
            "10.023.00": {"mva_original": 51.0, "aliq_interna": 18.0},
            "10.024.00": {"mva_original": 52.0, "aliq_interna": 18.0},
            "10.028.00": {"mva_original": 35.0, "aliq_interna": 18.0},
            "10.040.00": {"mva_original": 102.0,"aliq_interna": 12.0},
            "10.041.00": {"mva_original": 102.0,"aliq_interna": 18.0},
            "10.042.00": {"mva_original": 112.0,"aliq_interna": 12.0},
            "10.044.00": {"mva_original": 46.0, "aliq_interna": 18.0},
            "10.045.00": {"mva_original": 53.0, "aliq_interna": 18.0},
            "10.046.00": {"mva_original": 101.0,"aliq_interna": 18.0},
            "10.048.00": {"mva_original": 49.0, "aliq_interna": 18.0},
            "10.049.00": {"mva_original": 81.0, "aliq_interna": 18.0},
            "10.051.00": {"mva_original": 63.0, "aliq_interna": 18.0},
            "10.052.00": {"mva_original": 120.0,"aliq_interna": 12.0},
            "10.053.00": {"mva_original": 79.0, "aliq_interna": 18.0},
            "10.054.00": {"mva_original": 59.0, "aliq_interna": 18.0},
            "10.055.00": {"mva_original": 100.0,"aliq_interna": 18.0},
            "10.056.00": {"mva_original": 80.0, "aliq_interna": 18.0},
            "10.057.00": {"mva_original": 134.0,"aliq_interna": 18.0},
            "10.059.00": {"mva_original": 55.0, "aliq_interna": 12.0},
            "10.060.00": {"mva_original": 1.00, "aliq_interna": 18.0},
            "10.061.00": {"mva_original": 139.0,"aliq_interna": 18.0},
            "10.062.00": {"mva_original": 145.0,"aliq_interna": 18.0},
            "10.064.00": {"mva_original": 179.0,"aliq_interna": 18.0},
            "10.065.00": {"mva_original": 55.0, "aliq_interna": 18.0},
            "10.066.00": {"mva_original": 63.0, "aliq_interna": 18.0},
            "10.067.00": {"mva_original": 40.0, "aliq_interna": 18.0},
            "10.068.00": {"mva_original": 65.0, "aliq_interna": 18.0},
            "10.069.00": {"mva_original": 50.0, "aliq_interna": 18.0},
            "10.070.00": {"mva_original": 46.0, "aliq_interna": 18.0},
            "10.071.00": {"mva_original": 53.0, "aliq_interna": 18.0},
            "10.072.00": {"mva_original": 63.0, "aliq_interna": 18.0},
            "10.074.00": {"mva_original": 58.0, "aliq_interna": 18.0},
            "10.075.00": {"mva_original": 85.0, "aliq_interna": 18.0},
            "10.076.00": {"mva_original": 85.0, "aliq_interna": 18.0},
            "10.077.00": {"mva_original": 85.0, "aliq_interna": 18.0},
            "10.078.00": {"mva_original": 85.0, "aliq_interna": 18.0},
            "10.079.00": {"mva_original": 85.0, "aliq_interna": 8.8},
        },
    },
    # CEST 11 — Materiais de Limpeza
    "11": {
        "descricao": "Materiais de limpeza e conservacao domiciliar",
        "mva_original": 48.67,  # media
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "excecoes": {
            "11.001.00": {"mva_original": 52.68},
            "11.002.00": {"mva_original": 45.83},
            "11.003.00": {"mva_original": 48.67},
            "11.004.00": {"mva_original": 40.74},
            "11.005.00": {"mva_original": 41.85},
            "11.006.00": {"mva_original": 39.63},
            "11.007.00": {"mva_original": 48.63},
            "11.008.00": {"mva_original": 46.78},
            "11.009.00": {"mva_original": 60.91},
            "11.010.00": {"mva_original": 61.56},
            "11.011.00": {"mva_original": 51.11},
            "11.012.00": {"mva_original": 67.06},
        },
    },
    # CEST 12 — Materiais Eletricos
    "12": {
        "descricao": "Materiais eletricos",
        "mva_original": 58.0,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "excecoes": {
            "12.001.00": {"mva_original": 58.0},
            "12.002.00": {"mva_original": 46.0},
            "12.003.00": {"mva_original": 48.0},
            "12.004.00": {"mva_original": 50.0},
            "12.005.00": {"mva_original": 57.0},
            "12.006.00": {"mva_original": 87.0},
            "12.007.00": {"mva_original": 42.0},
            "12.008.00": {"mva_original": 87.0},
            "12.009.00": {"mva_original": 65.0},
        },
    },
    # CEST 13 — Medicamentos — SP NAO adota ST interna
    "13": {
        "descricao": "Medicamentos e produtos farmaceuticos",
        "mva_original": 0.0,
        "aliq_interna_sp": 12.0,
        "op_interna_sp": False,
        "notas": "SP nao adota ST internamente para medicamentos (Op. Interna = N)",
    },
    # CEST 14 — Papel, plastico, ceramico e vidros — SP NAO adota ST interna
    "14": {
        "descricao": "Papel, plastico, ceramica e vidros",
        "mva_original": 0.0,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": False,
        "notas": "SP nao adota ST internamente para este segmento (Op. Interna = N)",
    },
    # CEST 16 — Pneus
    "16": {
        "descricao": "Pneumaticos, camaras de ar e protetores de borracha",
        "mva_original": 46.68,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "excecoes": {
            "16.001.00": {"mva_original": 46.68, "descricao": "Pneus novos de borracha — automoveis"},
            "16.002.00": {"mva_original": 35.85, "descricao": "Pneus novos — onibus e caminhoes"},
            "16.003.00": {"mva_original": 77.12, "descricao": "Pneus novos — motos"},
            "16.004.00": {"mva_original": 54.45, "descricao": "Pneus novos — maquinas agricolas"},
            "16.005.00": {"mva_original": 99.12, "descricao": "Camaras de ar"},
            "16.007.00": {"mva_original": 102.11,"descricao": "Protetores de borracha"},
            "16.008.00": {"mva_original": 117.13,"descricao": "Protetor de borracha — outros"},
            "16.009.00": {"mva_original": 140.35,"descricao": "Acessorios para pneus"},
        },
    },
    # CEST 17 — Produtos Alimenticios
    "17": {
        "descricao": "Produtos alimenticios",
        "mva_original": 50.0,  # media
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "notas": "MVA e aliquota variam muito por produto. Alguns itens com aliquota 7% (reducao BC) ou 12%.",
        "excecoes": {
            "17.001.00": {"mva_original": 58.75, "aliq_interna": 18.0},
            "17.001.01": {"mva_original": 62.49, "aliq_interna": 18.0},
            "17.002.00": {"mva_original": 82.18, "aliq_interna": 18.0},
            "17.002.01": {"mva_original": 90.11, "aliq_interna": 18.0},
            "17.003.00": {"mva_original": 62.74, "aliq_interna": 18.0},
            "17.004.01": {"mva_original": 80.17, "aliq_interna": 18.0},
            "17.006.00": {"mva_original": 37.49, "aliq_interna": 18.0},
            "17.006.02": {"mva_original": 40.34, "aliq_interna": 18.0},
            "17.007.00": {"mva_original": 39.99, "aliq_interna": 18.0},
            "17.008.00": {"mva_original": 148.82,"aliq_interna": 18.0},
            "17.009.00": {"mva_original": 75.79, "aliq_interna": 18.0},
            "17.012.00": {"mva_original": 29.29, "aliq_interna": 7.0},   # reducao BC
            "17.013.00": {"mva_original": 34.74, "aliq_interna": 18.0},
            "17.014.00": {"mva_original": 41.44, "aliq_interna": 18.0},
            "17.015.00": {"mva_original": 46.30, "aliq_interna": 18.0},
            "17.016.00": {"mva_original": 24.34, "aliq_interna": 18.0},
            "17.019.00": {"mva_original": 45.79, "aliq_interna": 18.0},
            "17.019.02": {"mva_original": 48.27, "aliq_interna": 18.0},
            "17.020.00": {"mva_original": 37.59, "aliq_interna": 18.0},
            "17.021.00": {"mva_original": 55.15, "aliq_interna": 18.0},
            "17.023.00": {"mva_original": 58.18, "aliq_interna": 18.0},
            "17.025.00": {"mva_original": 47.78, "aliq_interna": 7.0},   # reducao BC
            "17.026.00": {"mva_original": 41.47, "aliq_interna": 7.0},   # reducao BC
            "17.027.00": {"mva_original": 35.68, "aliq_interna": 7.0},   # reducao BC
            "17.027.02": {"mva_original": 35.68, "aliq_interna": 7.0},   # reducao BC
            "17.034.00": {"mva_original": 58.61, "aliq_interna": 18.0},
            "17.035.00": {"mva_original": 78.16, "aliq_interna": 18.0},
            "17.036.00": {"mva_original": 74.12, "aliq_interna": 18.0},
            "17.037.00": {"mva_original": 66.66, "aliq_interna": 18.0},
            "17.038.00": {"mva_original": 79.09, "aliq_interna": 18.0},
            "17.039.00": {"mva_original": 42.50, "aliq_interna": 18.0},
            "17.040.00": {"mva_original": 48.34, "aliq_interna": 18.0},
            "17.041.00": {"mva_original": 68.90, "aliq_interna": 18.0},
            "17.048.00": {"mva_original": 43.24, "aliq_interna": 18.0},
            "17.048.01": {"mva_original": 48.78, "aliq_interna": 18.0},
            "17.048.02": {"mva_original": 54.54, "aliq_interna": 18.0},
            "17.050.00": {"mva_original": 55.12, "aliq_interna": 12.0},
            "17.051.00": {"mva_original": 76.48, "aliq_interna": 12.0},
            "17.053.00": {"mva_original": 66.40, "aliq_interna": 18.0},
            "17.054.00": {"mva_original": 90.14, "aliq_interna": 18.0},
            "17.056.00": {"mva_original": 58.24, "aliq_interna": 18.0},
            "17.057.00": {"mva_original": 59.52, "aliq_interna": 18.0},
            "17.058.00": {"mva_original": 54.16, "aliq_interna": 18.0},
            "17.059.00": {"mva_original": 53.41, "aliq_interna": 12.0},
            "17.060.00": {"mva_original": 48.65, "aliq_interna": 18.0},
            "17.062.00": {"mva_original": 46.16, "aliq_interna": 18.0},
            "17.062.01": {"mva_original": 55.69, "aliq_interna": 18.0},
            "17.063.00": {"mva_original": 100.53,"aliq_interna": 18.0},
        },
    },
    # CEST 19 — Papelaria
    "19": {
        "descricao": "Produtos de papelaria",
        "mva_original": 54.79,  # media
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "excecoes": {
            "19.001.00": {"mva_original": 54.79},
            "19.002.00": {"mva_original": 62.45},
            "19.003.00": {"mva_original": 140.33},
            "19.004.00": {"mva_original": 44.58},
            "19.005.00": {"mva_original": 88.19},
            "19.006.00": {"mva_original": 57.61},
            "19.007.00": {"mva_original": 46.53},
            "19.008.00": {"mva_original": 61.83},
            "19.009.00": {"mva_original": 64.38},
            "19.010.00": {"mva_original": 56.48},
            "19.011.00": {"mva_original": 30.95},
            "19.012.00": {"mva_original": 127.86},
            "19.013.00": {"mva_original": 76.75},
            "19.014.00": {"mva_original": 61.94},
            "19.015.00": {"mva_original": 105.22},
            "19.016.00": {"mva_original": 73.57},
            "19.017.00": {"mva_original": 37.63},
            "19.018.00": {"mva_original": 67.98},
            "19.019.00": {"mva_original": 70.67},
            "19.020.00": {"mva_original": 50.87},
            "19.021.00": {"mva_original": 55.04},
            "19.022.00": {"mva_original": 97.39},
            "19.023.00": {"mva_original": 65.05},
            "19.024.00": {"mva_original": 127.12},
            "19.025.00": {"mva_original": 66.36},
            "19.026.00": {"mva_original": 69.77},
            "19.027.00": {"mva_original": 47.04},
            "19.028.00": {"mva_original": 40.77},
            "19.029.00": {"mva_original": 140.33},
            "19.030.00": {"mva_original": 64.45},
            "19.031.00": {"mva_original": 34.89},
            "19.032.00": {"mva_original": 64.57},
            "19.033.00": {"mva_original": 61.42},
        },
    },
    # CEST 20 — HPPC (Higiene Pessoal, Perfumaria e Cosmeticos)
    # MVA Regra Geral: varia por item (36.9% a 126.9%)
    # MVA Entre Interdependentes: 177.19% (uniforme)
    # Aliquota interna: 18% (maioria) ou 25% (perfumaria especifica)
    "20": {
        "descricao": "Perfumaria, higiene pessoal e cosmeticos",
        "mva_original": 72.0,   # media representativa
        "mva_interdependentes": 177.19,
        "aliq_interna_sp": 18.0,  # base; alguns itens sao 25%
        "op_interna_sp": True,
        "notas": "Aliquota 25% para: perfumes, desodorantes, talcos, cremes, maquiagem (CEST 20.007-20.041). Verificar NCM especifico.",
        # Itens com aliquota 25%
        "aliq_25_pct": [
            "20.007.00","20.008.00","20.009.00","20.010.00","20.011.00",
            "20.012.00","20.013.00","20.014.00","20.015.00","20.018.00",
            "20.019.00","20.020.00","20.021.00","20.022.00","20.024.00",
            "20.025.00","20.027.00","20.028.00","20.029.00","20.031.00",
            "20.032.00","20.034.00","20.039.00","20.041.00",
        ],
        "excecoes": {
            "20.001.00": {"mva_original": 36.9,  "aliq_interna": 18.0, "descricao": "Absorventes higienicos"},
            "20.002.00": {"mva_original": 42.0,  "aliq_interna": 18.0, "descricao": "Fraldas descartaveis"},
            "20.003.00": {"mva_original": 72.0,  "aliq_interna": 18.0, "descricao": "Cremes e hidratantes"},
            "20.004.00": {"mva_original": 55.0,  "aliq_interna": 18.0, "descricao": "Papel higienico e lencol"},
            "20.005.00": {"mva_original": 48.0,  "aliq_interna": 18.0, "descricao": "Shampoo e condicionador"},
            "20.006.00": {"mva_original": 62.0,  "aliq_interna": 18.0, "descricao": "Sabonete"},
            "20.007.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Desodorante"},
            "20.008.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Talco"},
            "20.009.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Creme p/ cabelo"},
            "20.010.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Creme dental"},
            "20.011.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Perfume e agua de colonia"},
            "20.012.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: batom"},
            "20.013.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: base"},
            "20.014.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: pos"},
            "20.015.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: sombra"},
            "20.018.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: brilho labial"},
            "20.019.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: esmalte"},
            "20.020.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: removedor de esmalte"},
            "20.021.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: gel e creme para corpo"},
            "20.022.00": {"mva_original": 100.0, "aliq_interna": 25.0, "descricao": "Cosmtico: mascara"},
            "20.023.00": {"mva_original": 126.9, "aliq_interna": 12.0, "descricao": "Cosmtico: depilatoria"},
            "20.024.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: tintura capilar"},
            "20.025.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: fixador capilar"},
            "20.026.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: bronzeador"},
            "20.027.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: protetor solar"},
            "20.028.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: maquiagem"},
            "20.029.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: blush"},
            "20.030.00": {"mva_original": 72.0,  "aliq_interna": 18.0, "descricao": "Cosmtico: creme anti-rugas"},
            "20.031.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: corretivo"},
            "20.032.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: rimel"},
            "20.033.00": {"mva_original": 72.0,  "aliq_interna": 18.0, "descricao": "Cosmtico: creme para maos"},
            "20.034.00": {"mva_original": 95.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: removedor de maquiagem"},
            "20.035.00": {"mva_original": 72.0,  "aliq_interna": 18.0, "descricao": "Cosmtico: oleo corporal"},
            "20.039.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: esfoliante"},
            "20.041.00": {"mva_original": 72.0,  "aliq_interna": 25.0, "descricao": "Cosmtico: serum"},
            "20.049.00": {"mva_original": 62.0,  "aliq_interna": 18.0, "descricao": "Escova e pente"},
            "20.050.00": {"mva_original": 62.0,  "aliq_interna": 18.0, "descricao": "Esponja"},
            "20.064.00": {"mva_original": 62.0,  "aliq_interna": 18.0, "descricao": "Produtos para higiene bucal"},
        },
    },
    # CEST 21 — Eletronicos, Eletroeletronicos e Eletrodomesticos
    "21": {
        "descricao": "Eletronicos, eletroeletronicos e eletrodomesticos",
        "mva_original": 40.0,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "notas": "MVA varia de 17% a 265%. Aliquota: 8.8%, 12%, 18%, 25% ou 30% por NCM.",
        # Fonte: Planilha SEFAZ-SP v0085 — vigência 01/01/2026 (Portaria SRE 56/2024)
        # MVA original em %; aliq_interna = alíquota geral (exceções de produto não modeladas aqui)
        "excecoes": {
            "21.001.00": {"mva_original": 46.0,  "aliq_interna": 18.0},
            "21.002.00": {"mva_original": 40.0,  "aliq_interna": 18.0},
            "21.003.00": {"mva_original": 39.0,  "aliq_interna": 18.0},
            "21.004.00": {"mva_original": 59.0,  "aliq_interna": 18.0},
            "21.005.00": {"mva_original": 39.0,  "aliq_interna": 18.0},
            "21.006.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.007.00": {"mva_original": 84.0,  "aliq_interna": 18.0},
            "21.008.00": {"mva_original": 48.0,  "aliq_interna": 18.0},
            "21.009.00": {"mva_original": 53.0,  "aliq_interna": 8.8},
            "21.010.00": {"mva_original": 149.0, "aliq_interna": 18.0},  # aliq 12% p/ condensador/evaporador frigorífico
            "21.011.00": {"mva_original": 39.0,  "aliq_interna": 18.0},
            "21.012.00": {"mva_original": 138.0, "aliq_interna": 18.0},  # aliq 12% p/ outros centrifugadores
            "21.013.00": {"mva_original": 45.0,  "aliq_interna": 18.0},
            "21.014.00": {"mva_original": 51.0,  "aliq_interna": 18.0},
            "21.015.00": {"mva_original": 36.0,  "aliq_interna": 18.0},
            "21.016.00": {"mva_original": 20.0,  "aliq_interna": 18.0},
            "21.017.00": {"mva_original": 17.0,  "aliq_interna": 18.0},
            "21.018.00": {"mva_original": 29.0,  "aliq_interna": 18.0},  # aliq 8.8% p/ NCM 8443.91.91/.92/.99
            "21.019.00": {"mva_original": 50.0,  "aliq_interna": 18.0},
            "21.020.00": {"mva_original": 51.0,  "aliq_interna": 18.0},
            "21.021.00": {"mva_original": 47.0,  "aliq_interna": 18.0},
            "21.022.00": {"mva_original": 42.0,  "aliq_interna": 8.8},   # aliq 8.8% p/ NCM 8450.2010
            "21.023.00": {"mva_original": 121.0, "aliq_interna": 18.0},
            "21.024.00": {"mva_original": 43.0,  "aliq_interna": 18.0},
            "21.025.00": {"mva_original": 72.0,  "aliq_interna": 18.0},
            "21.026.00": {"mva_original": 80.0,  "aliq_interna": 18.0},
            "21.027.00": {"mva_original": 43.0,  "aliq_interna": 18.0},
            "21.028.00": {"mva_original": 40.0,  "aliq_interna": 18.0},
            "21.029.00": {"mva_original": 30.0,  "aliq_interna": 18.0},
            "21.030.00": {"mva_original": 36.0,  "aliq_interna": 18.0},
            "21.031.00": {"mva_original": 40.0,  "aliq_interna": 18.0},
            "21.032.00": {"mva_original": 211.0, "aliq_interna": 18.0},
            "21.033.00": {"mva_original": 31.0,  "aliq_interna": 18.0},
            "21.034.00": {"mva_original": 38.0,  "aliq_interna": 18.0},
            "21.035.00": {"mva_original": 42.0,  "aliq_interna": 18.0},
            "21.036.00": {"mva_original": 40.0,  "aliq_interna": 18.0},
            "21.037.00": {"mva_original": 70.0,  "aliq_interna": 8.8},
            "21.038.00": {"mva_original": 46.0,  "aliq_interna": 18.0},
            "21.040.00": {"mva_original": 43.0,  "aliq_interna": 18.0},
            "21.041.00": {"mva_original": 38.0,  "aliq_interna": 18.0},
            "21.042.00": {"mva_original": 64.0,  "aliq_interna": 18.0},
            "21.043.00": {"mva_original": 41.0,  "aliq_interna": 18.0},
            "21.044.00": {"mva_original": 45.0,  "aliq_interna": 18.0},
            "21.045.00": {"mva_original": 40.0,  "aliq_interna": 18.0},
            "21.046.00": {"mva_original": 40.0,  "aliq_interna": 18.0},
            "21.047.00": {"mva_original": 46.0,  "aliq_interna": 18.0},
            "21.048.00": {"mva_original": 35.0,  "aliq_interna": 18.0},
            "21.049.00": {"mva_original": 41.0,  "aliq_interna": 18.0},
            "21.050.00": {"mva_original": 47.0,  "aliq_interna": 18.0},
            "21.051.00": {"mva_original": 126.0, "aliq_interna": 18.0},
            "21.052.00": {"mva_original": 35.0,  "aliq_interna": 18.0},
            "21.053.00": {"mva_original": 50.0,  "aliq_interna": 18.0},
            "21.053.01": {"mva_original": 28.0,  "aliq_interna": 18.0},
            "21.054.00": {"mva_original": 38.0,  "aliq_interna": 18.0},
            "21.055.00": {"mva_original": 55.0,  "aliq_interna": 18.0},
            "21.055.01": {"mva_original": 62.0,  "aliq_interna": 18.0},
            "21.056.00": {"mva_original": 39.0,  "aliq_interna": 18.0},
            "21.056.01": {"mva_original": 68.0,  "aliq_interna": 18.0},
            "21.057.00": {"mva_original": 41.0,  "aliq_interna": 18.0},
            "21.058.00": {"mva_original": 47.0,  "aliq_interna": 18.0},
            "21.059.00": {"mva_original": 43.0,  "aliq_interna": 18.0},
            "21.061.00": {"mva_original": 39.0,  "aliq_interna": 18.0},
            "21.062.00": {"mva_original": 50.0,  "aliq_interna": 18.0},
            "21.063.00": {"mva_original": 89.0,  "aliq_interna": 18.0},
            "21.064.00": {"mva_original": 89.0,  "aliq_interna": 18.0},
            "21.065.00": {"mva_original": 64.0,  "aliq_interna": 18.0},
            "21.066.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.067.00": {"mva_original": 38.0,  "aliq_interna": 18.0},
            "21.067.01": {"mva_original": 34.0,  "aliq_interna": 18.0},
            "21.068.00": {"mva_original": 25.0,  "aliq_interna": 18.0},
            "21.069.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.070.00": {"mva_original": 33.0,  "aliq_interna": 18.0},
            "21.071.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.072.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.073.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.074.00": {"mva_original": 265.0, "aliq_interna": 12.0},
            "21.075.00": {"mva_original": 54.0,  "aliq_interna": 18.0},
            "21.076.00": {"mva_original": 124.0, "aliq_interna": 18.0},
            "21.077.00": {"mva_original": 124.0, "aliq_interna": 18.0},
            "21.078.00": {"mva_original": 41.0,  "aliq_interna": 12.0},
            "21.079.00": {"mva_original": 30.0,  "aliq_interna": 25.0},
            "21.080.00": {"mva_original": 125.0, "aliq_interna": 18.0},
            "21.081.00": {"mva_original": 156.0, "aliq_interna": 18.0},
            "21.082.00": {"mva_original": 82.0,  "aliq_interna": 18.0},
            "21.083.00": {"mva_original": 42.0,  "aliq_interna": 18.0},
            "21.084.00": {"mva_original": 197.0, "aliq_interna": 18.0},
            "21.085.00": {"mva_original": 31.0,  "aliq_interna": 18.0},
            "21.086.00": {"mva_original": 223.0, "aliq_interna": 18.0},
            "21.087.00": {"mva_original": 44.0,  "aliq_interna": 18.0},
            "21.088.00": {"mva_original": 49.0,  "aliq_interna": 18.0},
            "21.088.01": {"mva_original": 64.0,  "aliq_interna": 18.0},
            "21.090.00": {"mva_original": 39.0,  "aliq_interna": 18.0},
            "21.091.00": {"mva_original": 118.0, "aliq_interna": 18.0},
            "21.092.00": {"mva_original": 90.0,  "aliq_interna": 18.0},
            "21.093.00": {"mva_original": 56.0,  "aliq_interna": 18.0},
            "21.094.00": {"mva_original": 46.0,  "aliq_interna": 18.0},
            "21.095.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.096.00": {"mva_original": 108.0, "aliq_interna": 18.0},
            "21.097.00": {"mva_original": 108.0, "aliq_interna": 18.0},
            "21.098.00": {"mva_original": 44.0,  "aliq_interna": 18.0},
            "21.098.01": {"mva_original": 88.0,  "aliq_interna": 18.0},
            "21.099.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.100.00": {"mva_original": 39.0,  "aliq_interna": 18.0},
            "21.101.00": {"mva_original": 40.0,  "aliq_interna": 18.0},
            "21.102.00": {"mva_original": 55.0,  "aliq_interna": 18.0},
            "21.103.00": {"mva_original": 62.0,  "aliq_interna": 18.0},
            "21.104.00": {"mva_original": 37.0,  "aliq_interna": 18.0},
            "21.105.00": {"mva_original": 46.0,  "aliq_interna": 18.0},
            "21.106.00": {"mva_original": 78.0,  "aliq_interna": 18.0},
            "21.107.00": {"mva_original": 66.0,  "aliq_interna": 18.0},
            "21.108.00": {"mva_original": 56.0,  "aliq_interna": 18.0},
            "21.109.00": {"mva_original": 183.0, "aliq_interna": 18.0},
            "21.110.00": {"mva_original": 66.0,  "aliq_interna": 18.0},
            "21.111.00": {"mva_original": 53.0,  "aliq_interna": 18.0},
            "21.112.00": {"mva_original": 106.0, "aliq_interna": 18.0},
            "21.113.00": {"mva_original": 96.0,  "aliq_interna": 18.0},
            "21.114.00": {"mva_original": 86.0,  "aliq_interna": 18.0},
            "21.115.00": {"mva_original": 59.0,  "aliq_interna": 18.0},
            "21.116.00": {"mva_original": 106.0, "aliq_interna": 12.0},
            "21.117.00": {"mva_original": 90.0,  "aliq_interna": 18.0},
            "21.118.00": {"mva_original": 105.0, "aliq_interna": 18.0},
            "21.119.00": {"mva_original": 78.0,  "aliq_interna": 18.0},
            "21.120.00": {"mva_original": 76.0,  "aliq_interna": 18.0},
            "21.121.00": {"mva_original": 56.0,  "aliq_interna": 18.0},
            "21.122.00": {"mva_original": 60.0,  "aliq_interna": 18.0},
            "21.123.00": {"mva_original": 51.0,  "aliq_interna": 18.0},
            "21.124.00": {"mva_original": 51.0,  "aliq_interna": 18.0},
            "21.125.00": {"mva_original": 60.0,  "aliq_interna": 18.0},
            "21.127.00": {"mva_original": 54.0,  "aliq_interna": 18.0},
        },
    },
    # CEST 22 — Racoes para Animais Domesticos
    "22": {
        "descricao": "Racoes para animais domesticos",
        "mva_original": 58.34,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
    },
    # CEST 23 — Sorvetes e Preparados para Fabricacao
    "23": {
        "descricao": "Sorvetes e preparados para fabricacao de sorvete em maquina",
        "mva_original": 70.0,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "pmpf": True,
        "notas": "Usa PMPF (Preco Medio Ponderado Final). MVA 70% quando nao ha PMPF.",
    },
    # CEST 24 — Tintas e Vernizes
    "24": {
        "descricao": "Tintas e vernizes",
        "mva_original": 52.0,
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "excecoes": {
            "24.001.00": {"mva_original": 52.0,  "descricao": "Tintas em geral"},
            "24.002.00": {"mva_original": 114.0, "descricao": "Vernizes e lacas"},
            "24.002.01": {"mva_original": 0.0,   "descricao": "Verniz especifico — sem ST SP"},
            "24.003.00": {"mva_original": 93.0,  "descricao": "Preparacoes para pintura"},
        },
    },
    # CEST 25 — Veiculos Automotores
    "25": {
        "descricao": "Veiculos automotores novos",
        "mva_original": 30.0,
        "aliq_interna_sp": 12.0,
        "op_interna_sp": True,
        "notas": "Aliquota interna SP = 12% para veiculos. MVA 30% uniforme.",
    },
    # CEST 26 — Veiculos de Duas e Tres Rodas (Motos)
    "26": {
        "descricao": "Motocicletas e ciclomotores",
        "mva_original": 34.0,
        "aliq_interna_sp": 12.0,
        "op_interna_sp": True,
        "notas": "Aliquota 12% para ST. Para motos acima 250cc sem ST: 25%.",
    },
    # CEST 28 — Venda Porta a Porta
    "28": {
        "descricao": "Venda de mercadorias pelo sistema porta a porta",
        "mva_original": 22.0,  # media
        "aliq_interna_sp": 18.0,
        "op_interna_sp": True,
        "notas": "MVA por segmento: cosmeticos 63-90%; outros 18-26%. Convenio 45/99.",
    },
}


def get_mva(cest: str, uf_destino: str) -> tuple:
    """
    Retorna (mva_original_pct, aliq_interna_pct, fonte, tem_pmpf, monofasico).
    Busca pelo CEST completo (com excecoes) ou pelo prefixo (segmento).
    MVA em percentual: 72.15 = 72,15%.
    """
    cest_limpo = cest.replace(".", "").strip()

    # Formata como XX.XXX.XX
    if len(cest_limpo) >= 7:
        cest_fmt = f"{cest_limpo[:2]}.{cest_limpo[2:5]}.{cest_limpo[5:7]}"
    elif len(cest_limpo) >= 5:
        cest_fmt = f"{cest_limpo[:2]}.{cest_limpo[2:5]}.00"
    else:
        cest_fmt = cest

    prefixo = cest_limpo[:2] if len(cest_limpo) >= 2 else ""
    dados_seg = MVA_POR_CEST.get(prefixo, {})

    if not dados_seg:
        return 0.0, 18.0, "CEST nao localizado — verificar tabela CEST estadual", False, False

    # Verifica excecao especifica pelo CEST completo
    excecoes = dados_seg.get("excecoes", {})
    exc = excecoes.get(cest_fmt) or excecoes.get(cest_fmt[:-3] + "00")

    mva = float(exc.get("mva_original", dados_seg.get("mva_original", 0.0))) if exc else float(dados_seg.get("mva_original", 0.0))
    aliq_int = float(exc.get("aliq_interna", dados_seg.get("aliq_interna_sp", 18.0))) if exc else float(dados_seg.get("aliq_interna_sp", 18.0))

    # Verifica monofasico
    monofasico = bool(dados_seg.get("monofasico", False))

    # Verifica PMPF
    pmpf = bool(dados_seg.get("pmpf", False))

    fonte = f"Planilha SEFAZ-SP v0085 (Convenio ICMS 52/17) — CEST {cest_fmt}"
    if exc:
        fonte += f" (excecao especifica)"

    return mva, aliq_int, fonte, pmpf, monofasico


# ────────────────────────────────────────────────────────────────────
# VERIFICACAO DE INCIDENCIA DE ST
# ────────────────────────────────────────────────────────────────────

def cest_tem_st(cest: str, uf_destino: str) -> tuple:
    """
    Verifica se o CEST esta sujeito a ST no estado destino.
    Retorna (sujeito: bool, justificativa: str).
    """
    if not cest:
        return False, "CEST nao informado — impossivel verificar incidencia de ST"

    cest_limpo = cest.replace(".", "").strip()
    prefixo = cest_limpo[:2] if len(cest_limpo) >= 2 else ""
    dados = MVA_POR_CEST.get(prefixo)

    if not dados:
        return False, f"CEST prefixo '{prefixo}' nao localizado na base — verificar tabela CEST"

    op_interna_sp = dados.get("op_interna_sp", False)
    monofasico = dados.get("monofasico", False)

    if monofasico:
        return False, f"Produto monofasico — tributacao especial (nao e ST classica)"

    # Verifica excecao especifica
    cest_fmt = f"{cest_limpo[:2]}.{cest_limpo[2:5]}.{cest_limpo[5:7]}" if len(cest_limpo) >= 7 else cest
    excecoes = dados.get("excecoes", {})
    exc = excecoes.get(cest_fmt) or excecoes.get(cest_fmt[:-3] + "00" if len(cest_fmt) >= 9 else cest_fmt)
    if exc and exc.get("mva_original", 1.0) == 0.0:
        return False, f"CEST {cest_fmt} sem ST especifica (mva=0 na excecao)"

    # Para UF SP como destino: verifica Op. Interna
    if uf_destino.upper() == "SP":
        if not op_interna_sp:
            return False, f"SP nao adota ST internamente para CEST {prefixo} (Op. Interna = N)"
        return True, f"SP adota ST internamente — Convenio ICMS 52/17 CEST {prefixo}"

    # Para outros estados como destino: verifica se existe protocolo
    protocolo = buscar_protocolo("SP", uf_destino, cest)
    if protocolo:
        return True, f"Produto sujeito a ST — {protocolo['lei']} — CEST {cest_fmt}"

    return False, (
        f"Nao localizado protocolo/convenio ST entre SP e {uf_destino} para CEST {cest_fmt}. "
        "Verificar se destinatario deve recolher por antecipacao tributaria."
    )


def cst_indica_st(cst: str) -> bool:
    CST_ST = {"10", "30", "70", "90"}
    CSOSN_ST = {"201", "202", "203"}
    return cst.strip() in CST_ST or cst.strip() in CSOSN_ST


# ────────────────────────────────────────────────────────────────────
# BENEFICIOS FISCAIS — SP como destino (principais)
# ────────────────────────────────────────────────────────────────────

BENEFICIOS_FISCAIS = {
    "SP": {
        "cesta_basica": {
            "descricao": "Reducao de BC de 61,11% para alimentos da cesta basica",
            "legislacao": "Art. 3 do Anexo II do RICMS/SP — Dec. 45.490/2000",
            "reducao_bc": 61.11,
        },
        "medicamentos_isentos": {
            "descricao": "Isencao de ICMS em medicamentos para doencas graves",
            "legislacao": "Art. 72 do Anexo I do RICMS/SP — Dec. 45.490/2000",
            "isencao": True,
        },
    },
    "MG": {
        "industria_mg": {
            "descricao": "Credito presumido para industriais mineiros",
            "legislacao": "RICMS/MG Parte 1 Anexo IV item 14",
        },
    },
    "PR": {
        "cesta_basica": {
            "descricao": "Isencao ICMS produtos da cesta basica no PR",
            "legislacao": "Art. 4 do Anexo I do RICMS/PR — Dec. 7.871/2017",
        },
    },
}

def get_beneficios(uf: str) -> dict:
    return BENEFICIOS_FISCAIS.get(uf.upper(), {})


# ────────────────────────────────────────────────────────────────────
# CFOP — OPERACAO INTERESTADUAL
# ────────────────────────────────────────────────────────────────────

def operacao_interestadual(cfop: str) -> bool:
    return cfop.strip().startswith("6")

def identificar_segmento_ncm(ncm: str) -> str:
    """Identifica segmento pelo prefixo NCM (referencia para alertas)."""
    ncm_limpo = ncm.replace(".", "").strip()
    mapa = {
        "84": "maquinas/autopecas", "85": "eletronicos/autopecas",
        "40": "borracha/autopecas", "68": "autopecas",
        "2202": "bebidas", "2203": "bebidas", "2201": "bebidas",
        "2402": "cigarros", "2403": "cigarros",
        "2523": "cimentos",
        "2710": "combustiveis", "2711": "combustiveis",
        "3208": "tintas", "3209": "tintas",
        "3301": "cosmeticos", "3302": "cosmeticos", "3303": "cosmeticos",
        "3304": "cosmeticos", "3305": "cosmeticos", "3306": "cosmeticos",
        "3307": "cosmeticos",
        "8517": "eletronicos", "8471": "eletronicos",
        "8703": "veiculos", "8711": "motos",
        "2309": "racao_animal", "2105": "sorvetes",
    }
    for prefixo, seg in mapa.items():
        if ncm_limpo.startswith(prefixo):
            return seg
    return "nao_identificado"


# ────────────────────────────────────────────────────────────────────
# INFERENCIA DE CEST PELO NCM
# Fallback para NF-e sem CEST preenchido
# Retorna o CEST mais representativo do segmento para aquele NCM.
# ────────────────────────────────────────────────────────────────────

# NCM (prefixo) → CEST representativo do segmento
_NCM_PARA_CEST = {
    # Autopecas
    "4009": "01.001.00", "4010": "01.001.00", "4016": "01.001.00",
    "7007": "01.001.00", "7009": "01.001.00",
    "8407": "01.001.00", "8408": "01.001.00", "8409": "01.001.00",
    "8413": "01.001.00", "8414": "01.001.00", "8415": "01.001.00",
    "8421": "01.001.00", "8431": "01.001.00", "8481": "01.001.00",
    "8482": "01.001.00", "8483": "01.001.00", "8484": "01.001.00",
    "8511": "01.001.00", "8512": "01.001.00", "8536": "01.001.00",
    "8544": "01.001.00", "8708": "01.001.00",
    "6813": "01.006.00",  # pastilhas de freio
    # Bebidas frias
    "2201": "03.001.00", "2202": "03.002.00", "2203": "03.004.00",
    "2204": "03.007.00", "2205": "03.007.00", "2206": "03.007.00",
    "2208": "03.007.00",
    # Cigarros
    "2402": "04.001.00", "2403": "04.001.00",
    # Cimentos
    "2523": "05.001.00",
    # Ferramentas
    "8201": "08.001.00", "8202": "08.001.00", "8203": "08.001.00",
    "8204": "08.001.00", "8205": "08.001.00", "8207": "08.001.00",
    "8466": "08.015.00",
    # Material de construcao
    "3214": "10.001.00", "3925": "10.001.00", "3926": "10.001.00",
    "4418": "10.022.00", "6907": "10.040.00", "6908": "10.040.00",
    "7214": "10.001.00", "7217": "10.001.00", "7308": "10.001.00",
    "7312": "10.001.00", "7315": "10.001.00", "7317": "10.001.00",
    "7318": "10.001.00", "7326": "10.001.00", "7412": "10.001.00",
    "8301": "10.001.00", "8302": "10.001.00", "8310": "10.001.00",
    "8484": "10.001.00",
    # Materiais de limpeza
    "3401": "11.006.00", "3402": "11.003.00", "3406": "11.012.00",
    "3407": "11.012.00",
    # Materiais eletricos
    "8504": "12.005.00", "8535": "12.001.00", "8536": "12.001.00",
    "8537": "12.001.00", "8538": "12.001.00", "8544": "12.009.00",
    "9405": "12.006.00",
    # Medicamentos (CEST 13 — SP nao tem ST interna, mas outros estados podem ter)
    "3001": "13.001.00", "3002": "13.001.00", "3003": "13.001.00",
    "3004": "13.001.00", "3005": "13.001.00", "3006": "13.001.00",
    # Pneus
    "4011": "16.001.00", "4012": "16.005.00", "4013": "16.005.00",
    # Alimentos
    "0401": "17.001.00", "0402": "17.001.00", "0406": "17.001.00",
    "1601": "17.006.00", "1602": "17.006.00", "1901": "17.001.00",
    "1904": "17.001.00", "1905": "17.001.00", "2001": "17.001.00",
    "2004": "17.001.00", "2005": "17.001.00", "2007": "17.001.00",
    "2009": "17.001.00", "2103": "17.013.00", "2104": "17.013.00",
    "2106": "17.001.00",
    # Papelaria
    "4820": "19.001.00", "9608": "19.001.00",
    # HPPC / Cosmeticos
    "3301": "20.011.00", "3302": "20.011.00", "3303": "20.011.00",
    "3304": "20.003.00", "3305": "20.005.00", "3306": "20.010.00",
    "3307": "20.007.00", "4818": "20.004.00",
    # Eletronicos
    "8415": "21.001.00", "8418": "21.001.00", "8443": "21.023.00",
    "8450": "21.001.00", "8451": "21.001.00", "8452": "21.001.00",
    "8471": "21.068.00", "8473": "21.068.00", "8508": "21.001.00",
    "8516": "21.001.00", "8517": "21.079.00", "8521": "21.024.00",
    "8525": "21.023.00", "8527": "21.023.00", "8528": "21.023.00",
    # Racoes
    "2309": "22.001.00",
    # Sorvetes
    "2105": "23.001.00",
    # Tintas
    "3208": "24.001.00", "3209": "24.001.00", "3210": "24.001.00",
    "3212": "24.001.00", "3213": "24.001.00",
    # Veiculos
    "8703": "25.001.00", "8704": "25.001.00",
    # Motos
    "8711": "26.001.00", "8712": "26.001.00",
}

def inferir_cest_por_ncm(ncm: str) -> str:
    """
    Tenta inferir o CEST mais provavel a partir do NCM.
    Retorna string CEST no formato 'XX.XXX.XX' ou '' se nao encontrado.
    Usado como fallback quando a NF-e nao informa o CEST.
    """
    ncm_limpo = ncm.replace(".", "").strip()
    # Tenta do mais especifico (8 digitos) ao menos especifico (4 digitos)
    for tam in (8, 6, 4):
        prefixo = ncm_limpo[:tam]
        if prefixo in _NCM_PARA_CEST:
            return _NCM_PARA_CEST[prefixo]
    return ""

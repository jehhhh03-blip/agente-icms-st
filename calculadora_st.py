# -*- coding: utf-8 -*-
"""
Calculadora ICMS-ST
Implementa todas as fórmulas legais: MVA ajustada, BC-ST, ICMS-ST, FCP-ST, DIFAL.
Referência: Convênio ICMS 142/2018 e legislações estaduais.
"""

from dataclasses import dataclass, field
from typing import Optional
import math


@dataclass
class ResultadoCalculo:
    # ── Inputs usados ────────────────────────────────────────────────────────
    uf_origem: str = ""
    uf_destino: str = ""
    ncm: str = ""
    cest: str = ""
    cfop: str = ""
    crt_emitente: str = ""

    # ── Valores base da operação ─────────────────────────────────────────────
    valor_mercadoria: float = 0.0
    valor_frete: float = 0.0
    valor_seguro: float = 0.0
    valor_ipi: float = 0.0
    valor_despesas: float = 0.0
    valor_desconto: float = 0.0
    valor_outros: float = 0.0

    # ── ICMS próprio ─────────────────────────────────────────────────────────
    aliquota_interestadual: float = 0.0
    reducao_bc_proprio: float = 0.0
    base_icms_proprio: float = 0.0
    valor_icms_proprio: float = 0.0

    # ── ST ──────────────────────────────────────────────────────────────────
    aliquota_interna: float = 0.0
    mva_original: float = 0.0
    mva_ajustado: float = 0.0
    mva_tipo: str = ""
    reducao_bc_st: float = 0.0
    base_calculo_st: float = 0.0
    valor_icms_st: float = 0.0

    # ── FCP-ST ───────────────────────────────────────────────────────────────
    aliquota_fcp: float = 0.0
    valor_fcp_st: float = 0.0

    # ── Totais ───────────────────────────────────────────────────────────────
    valor_total_st_recolher: float = 0.0
    valor_nf_com_st: float = 0.0

    # ── Diagnóstico ──────────────────────────────────────────────────────────
    ha_incidencia_st: bool = False
    protocolo_encontrado: bool = False
    protocolo_numero: str = ""
    legislacao_aplicada: str = ""
    beneficios_identificados: list = field(default_factory=list)
    alertas: list = field(default_factory=list)
    passos_calculo: list = field(default_factory=list)
    nivel_confianca: str = ""  # ALTO / MÉDIO / BAIXO
    responsavel_recolhimento: str = ""
    fundamento_legal: str = ""
    observacoes: list = field(default_factory=list)


def _arredondar(valor: float, casas: int = 2) -> float:
    """Arredondamento comercial (half-up)."""
    fator = 10 ** casas
    return math.floor(valor * fator + 0.5) / fator


def calcular_mva_ajustado(mva_original: float,
                           alq_interna: float,
                           alq_interestadual: float) -> float:
    """
    Fórmula oficial do MVA Ajustado (Convênio ICMS 142/2018, cláusula 8ª):

        MVA_Aj = [ (1 - ALQ_Inter) / (1 - ALQ_Intra) × (1 + MVA_Original) ] - 1

    Onde:
      ALQ_Inter = alíquota interestadual aplicável à operação
      ALQ_Intra = alíquota interna da UF de destino

    As alíquotas são passadas em percentual (ex: 18.0) e convertidas internamente.
    Retorna MVA ajustado em percentual (ex: 167.22).
    """
    alq_int = alq_interna / 100
    alq_inter = alq_interestadual / 100
    mva_orig = mva_original / 100

    if alq_inter >= 1.0:
        raise ValueError("Alíquota interestadual inválida (>= 100%)")

    # (1 - ALQ_Inter) / (1 - ALQ_Intra): quando ALQ_Inter < ALQ_Intra o resultado
    # é > 1, aumentando o MVA — comportamento correto para compensar o menor crédito
    # de ICMS próprio na entrada interestadual.
    mva_aj_decimal = ((1 - alq_inter) / (1 - alq_int) * (1 + mva_orig)) - 1
    return _arredondar(mva_aj_decimal * 100, 4)


def calcular_base_operacao(valor_mercadoria: float,
                            valor_frete: float,
                            valor_seguro: float,
                            valor_ipi: float,
                            valor_despesas: float,
                            valor_desconto: float,
                            valor_outros: float = 0.0) -> float:
    """
    Base da operação para fins de ST:
    BC_op = vProd + vFrete + vSeg + vIPI + vOutro - vDesc
    Conforme art. 13, §1º da LC 87/1996.
    """
    return _arredondar(
        valor_mercadoria + valor_frete + valor_seguro
        + valor_ipi + valor_despesas + valor_outros
        - valor_desconto
    )


def calcular_base_icms_proprio(base_operacao: float,
                                reducao_bc: float = 0.0) -> float:
    """BC do ICMS próprio com eventual redução de base."""
    if reducao_bc > 0:
        return _arredondar(base_operacao * (1 - reducao_bc / 100))
    return _arredondar(base_operacao)


def calcular_icms_proprio(base_icms: float, aliquota: float) -> float:
    return _arredondar(base_icms * aliquota / 100)


def calcular_base_st(base_operacao: float,
                     mva_ajustado: float,
                     reducao_bc_st: float = 0.0) -> float:
    """
    BC_ST = base_operacao × (1 + MVA_Aj/100) × (1 - Redução_BC_ST/100)
    Cláusula 8ª do Convênio ICMS 142/2018.
    """
    bc_st = base_operacao * (1 + mva_ajustado / 100)
    if reducao_bc_st > 0:
        bc_st = bc_st * (1 - reducao_bc_st / 100)
    return _arredondar(bc_st)


def calcular_icms_st(base_st: float,
                     aliquota_interna: float,
                     valor_icms_proprio: float,
                     reducao_bc_st: float = 0.0) -> float:
    """
    ICMS_ST = (BC_ST × ALQ_Interna) - ICMS_Próprio
    Se resultado negativo → ST = 0 (não há complemento neste modelo).
    """
    icms_st = _arredondar(base_st * aliquota_interna / 100) - valor_icms_proprio
    return _arredondar(max(icms_st, 0.0))


def calcular_fcp_st(base_st: float, aliquota_fcp: float) -> float:
    """FCP-ST = BC_ST × ALQ_FCP / 100."""
    return _arredondar(base_st * aliquota_fcp / 100)


def calcular_difal(base_operacao: float,
                   alq_interna_destino: float,
                   alq_interestadual: float,
                   reducao_bc_destino: float = 0.0) -> dict:
    """
    DIFAL (EC 87/2015 + Convênio 236/2021):
    Diferencial de alíquota para não contribuintes.
    BC_DIFAL = base_operacao × (1 - reducao_bc/100)
    DIFAL = BC_DIFAL × (ALQ_Interna - ALQ_Inter) / 100
    """
    bc_difal = base_operacao * (1 - reducao_bc_destino / 100)
    difal = _arredondar(bc_difal * (alq_interna_destino - alq_interestadual) / 100)
    return {
        "bc_difal": _arredondar(bc_difal),
        "difal": max(difal, 0.0),
        "legislacao": "EC 87/2015 + Convênio ICMS 236/2021",
    }


def executar_calculo_completo(
    uf_origem: str,
    uf_destino: str,
    ncm: str,
    cest: str,
    cfop: str,
    crt: str,
    valor_mercadoria: float,
    valor_frete: float,
    valor_seguro: float,
    valor_ipi: float,
    valor_despesas: float,
    valor_desconto: float,
    valor_outros: float,
    aliquota_interestadual: float,
    aliquota_interna: float,
    mva_original: float,
    reducao_bc_proprio: float,
    reducao_bc_st: float,
    aliquota_fcp: float,
    protocolo_numero: str,
    legislacao_aplicada: str,
    ha_protocolo: bool,
    is_operacao_interna: bool,
    beneficios: list,
    alertas_externos: list,
) -> ResultadoCalculo:
    """
    Orquestra o cálculo completo do ICMS-ST, registrando cada passo.
    """
    r = ResultadoCalculo()
    passos = []

    # ── Preenchimento dos inputs ──────────────────────────────────────────────
    r.uf_origem = uf_origem
    r.uf_destino = uf_destino
    r.ncm = ncm
    r.cest = cest
    r.cfop = cfop
    r.crt_emitente = crt
    r.valor_mercadoria = valor_mercadoria
    r.valor_frete = valor_frete
    r.valor_seguro = valor_seguro
    r.valor_ipi = valor_ipi
    r.valor_despesas = valor_despesas
    r.valor_desconto = valor_desconto
    r.valor_outros = valor_outros
    r.aliquota_interestadual = aliquota_interestadual
    r.aliquota_interna = aliquota_interna
    r.mva_original = mva_original
    r.reducao_bc_proprio = reducao_bc_proprio
    r.reducao_bc_st = reducao_bc_st
    r.aliquota_fcp = aliquota_fcp
    r.protocolo_encontrado = ha_protocolo
    r.protocolo_numero = protocolo_numero
    r.legislacao_aplicada = legislacao_aplicada
    r.beneficios_identificados = beneficios
    r.alertas = alertas_externos[:]

    # ── Verificação de incidência ─────────────────────────────────────────────
    if is_operacao_interna:
        r.ha_incidencia_st = True  # ST interna também pode existir
        r.alertas.append("ATENÇÃO: Operação interna — verificar ST interna conforme legislação estadual")
        r.nivel_confianca = "MÉDIO"
        r.responsavel_recolhimento = "Remetente (ST interna)"
    elif not ha_protocolo:
        r.ha_incidencia_st = False
        r.alertas.append(
            "Sem protocolo/convênio ST entre as UFs para este produto. "
            "Responsabilidade pode ser do destinatário (antecipação tributária)."
        )
        r.nivel_confianca = "BAIXO"
        r.responsavel_recolhimento = "Destinatário (antecipação tributária — verificar legislação local)"
        r.fundamento_legal = "Ausência de acordo ST — verificar art. 9º Convênio ICMS 142/2018"
        r.passos_calculo = ["Não há protocolo ST interestadual. Cálculo não aplicável como ST clássica."]
        return r

    r.ha_incidencia_st = True
    r.responsavel_recolhimento = f"Remetente (substituto tributário — {uf_origem})"

    # ── Passo 1: Base da operação ─────────────────────────────────────────────
    # base_op INCLUI IPI → usada como base para BC_ST (LC 87/1996 art. 13 §1º II)
    base_op = calcular_base_operacao(
        valor_mercadoria, valor_frete, valor_seguro,
        valor_ipi, valor_despesas, valor_desconto, valor_outros
    )
    # base_op_proprio EXCLUI IPI → BC do ICMS próprio nas saídas interestaduais
    # para contribuintes (LC 87/1996 art. 13 caput II c/c §3º: o IPI não integra
    # a BC do ICMS quando o destinatário for contribuinte e a mercadoria se
    # destinar à comercialização ou industrialização)
    base_op_proprio = calcular_base_operacao(
        valor_mercadoria, valor_frete, valor_seguro,
        0.0, valor_despesas, valor_desconto, valor_outros
    )
    passos.append(
        f"1. BASE DA OPERAÇÃO\n"
        f"   BC_ST  (com IPI) = vProd + vFrete + vSeg + vIPI + vOutro - vDesc\n"
        f"   = {valor_mercadoria:.2f} + {valor_frete:.2f} + {valor_seguro:.2f} "
        f"+ {valor_ipi:.2f} + {valor_despesas:.2f} + {valor_outros:.2f} - {valor_desconto:.2f}\n"
        f"   BC_ST = R$ {base_op:.2f}\n"
        f"   BC_Prop (sem IPI) = R$ {base_op_proprio:.2f}"
    )

    # ── Passo 2: BC e ICMS próprio ────────────────────────────────────────────
    # Usa base SEM IPI conforme LC 87/1996
    base_icms_proprio = calcular_base_icms_proprio(base_op_proprio, reducao_bc_proprio)
    r.base_icms_proprio = base_icms_proprio

    icms_proprio = calcular_icms_proprio(base_icms_proprio, aliquota_interestadual)
    r.valor_icms_proprio = icms_proprio
    passos.append(
        f"2. ICMS PRÓPRIO (BC sem IPI — LC 87/1996 art. 13 §3º)\n"
        f"   BC_Próprio = {base_op_proprio:.2f}"
        + (f" × (1 - {reducao_bc_proprio:.2f}%) = {base_icms_proprio:.2f}" if reducao_bc_proprio > 0 else f" = {base_icms_proprio:.2f}") + "\n"
        f"   ICMS_Próprio = {base_icms_proprio:.2f} × {aliquota_interestadual:.2f}% = R$ {icms_proprio:.2f}\n"
        f"   Fundamentação: Resolução SF 22/1989 + LC 87/1996 art. 13 §3º"
    )

    # ── Passo 3: MVA ajustado (se interestadual) ──────────────────────────────
    if not is_operacao_interna and aliquota_interestadual > 0:
        try:
            mva_aj = calcular_mva_ajustado(mva_original, aliquota_interna, aliquota_interestadual)
            r.mva_ajustado = mva_aj
            r.mva_tipo = "AJUSTADO (interestadual)"
            passos.append(
                f"3. MVA AJUSTADO — Convênio ICMS 142/2018 cláusula 8ª\n"
                f"   Fórmula: [(1 - ALQ_Inter) / (1 - ALQ_Intra) × (1 + MVA_Original)] - 1\n"
                f"   = [(1 - {aliquota_interestadual/100:.4f}) / (1 - {aliquota_interna/100:.4f}) "
                f"× (1 + {mva_original/100:.4f})] - 1\n"
                f"   MVA_Original = {mva_original:.4f}%\n"
                f"   MVA_Ajustado = {mva_aj:.4f}%"
            )
        except Exception as e:
            mva_aj = mva_original
            r.mva_ajustado = mva_aj
            r.mva_tipo = "ORIGINAL (erro no ajuste)"
            r.alertas.append(f"Erro ao calcular MVA ajustado: {e} — usando MVA original")
            passos.append(f"3. MVA: usando original {mva_original:.2f}% (erro no ajuste: {e})")
    else:
        mva_aj = mva_original
        r.mva_ajustado = mva_aj
        r.mva_tipo = "ORIGINAL (operação interna)"
        passos.append(f"3. MVA: {mva_original:.2f}% (operação interna — sem ajuste)")

    # ── Passo 4: Base de cálculo da ST ───────────────────────────────────────
    base_st = calcular_base_st(base_op, mva_aj, reducao_bc_st)
    r.base_calculo_st = base_st
    passos.append(
        f"4. BASE DE CÁLCULO ST — art. 8º LC 87/1996 + Convênio 142/2018\n"
        f"   BC_ST = Base_Op × (1 + MVA_Aj/100)"
        + (f" × (1 - {reducao_bc_st:.2f}%)" if reducao_bc_st > 0 else "") + "\n"
        f"   = {base_op:.2f} × (1 + {mva_aj:.4f}/100)"
        + (f" × (1 - {reducao_bc_st:.2f}/100)" if reducao_bc_st > 0 else "") + "\n"
        f"   BC_ST = R$ {base_st:.2f}"
    )

    # ── Passo 5: ICMS-ST ─────────────────────────────────────────────────────
    icms_st = calcular_icms_st(base_st, aliquota_interna, icms_proprio)
    r.valor_icms_st = icms_st
    passos.append(
        f"5. ICMS-ST — art. 8º §1º LC 87/1996\n"
        f"   ICMS_ST = (BC_ST × ALQ_Interna) - ICMS_Próprio\n"
        f"   = ({base_st:.2f} × {aliquota_interna:.2f}%) - {icms_proprio:.2f}\n"
        f"   = {_arredondar(base_st * aliquota_interna / 100):.2f} - {icms_proprio:.2f}\n"
        f"   ICMS_ST = R$ {icms_st:.2f}"
    )

    # ── Passo 6: FCP-ST ──────────────────────────────────────────────────────
    fcp_st = 0.0
    if aliquota_fcp > 0:
        fcp_st = calcular_fcp_st(base_st, aliquota_fcp)
        r.valor_fcp_st = fcp_st
        r.aliquota_fcp = aliquota_fcp
        passos.append(
            f"6. FCP-ST (Fundo de Combate à Pobreza) — legislação estadual {uf_destino}\n"
            f"   FCP_ST = BC_ST × {aliquota_fcp:.2f}%\n"
            f"   = {base_st:.2f} × {aliquota_fcp:.2f}%\n"
            f"   FCP_ST = R$ {fcp_st:.2f}"
        )
    else:
        passos.append(f"6. FCP-ST: não aplicável ao estado {uf_destino}")

    # ── Passo 7: Total a recolher ─────────────────────────────────────────────
    total_st = _arredondar(icms_st + fcp_st)
    r.valor_total_st_recolher = total_st
    passos.append(
        f"7. TOTAL ICMS-ST A RECOLHER\n"
        f"   = ICMS_ST + FCP_ST\n"
        f"   = {icms_st:.2f} + {fcp_st:.2f}\n"
        f"   = R$ {total_st:.2f}"
    )

    r.passos_calculo = passos

    # ── Nível de confiança ────────────────────────────────────────────────────
    if r.protocolo_encontrado and mva_original > 0 and aliquota_interna > 0:
        r.nivel_confianca = "ALTO"
    elif r.protocolo_encontrado:
        r.nivel_confianca = "MÉDIO"
    else:
        r.nivel_confianca = "BAIXO"

    # ── Fundamento legal ──────────────────────────────────────────────────────
    r.fundamento_legal = (
        f"LC 87/1996 (Lei Kandir) arts. 6º a 10 | "
        f"{legislacao_aplicada} | "
        f"Convênio ICMS 142/2018"
    )

    return r

# -*- coding: utf-8 -*-
"""
Agente Principal de ICMS-ST
Orquestra parser, base legislativa e calculadora para produzir análise completa.
"""

from parser_nfe import DadosNFe, DadosProduto, parse_xml_nfe, parse_xml_string
from base_legislativa import (
    get_aliquota_interestadual,
    get_aliquota_interna,
    get_fcp,
    buscar_protocolo,
    get_mva,
    get_beneficios,
    cest_tem_st,
    cst_indica_st,
    operacao_interestadual,
    identificar_segmento_ncm,
    inferir_cest_por_ncm,
)
from calculadora_st import executar_calculo_completo, ResultadoCalculo
from typing import Optional


# ──────────────────────────────────────────────────────────────────────────────
# ANÁLISE POR ITEM
# ──────────────────────────────────────────────────────────────────────────────

def analisar_item(
    produto: DadosProduto,
    nfe: DadosNFe,
    frete_proporcional: float = 0.0,
    seguro_proporcional: float = 0.0,
    outros_proporcional: float = 0.0,
) -> dict:
    """
    Analisa um item da NF-e e retorna o dict completo de análise ST.
    """
    uf_orig = nfe.emitente.uf.upper()
    uf_dest = nfe.destinatario.uf.upper()
    crt = nfe.emitente.crt
    cfop = produto.cfop
    ncm = produto.ncm
    cest = produto.cest
    cst = produto.cst_csosn

    alertas = []
    observacoes = []
    beneficios = []

    # ── 1. Tipo de operação ──────────────────────────────────────────────────
    is_interestadual = operacao_interestadual(cfop) or (uf_orig != uf_dest)
    is_interna = not is_interestadual
    tipo_operacao = "INTERESTADUAL" if is_interestadual else "INTERNA"

    # ── 2. Regime tributário ─────────────────────────────────────────────────
    regime = {
        "1": "Simples Nacional",
        "2": "Simples Nacional — Excesso de Receita Bruta",
        "3": "Regime Normal",
    }.get(crt, f"CRT desconhecido ({crt})")

    # Alerta Simples Nacional
    if crt in ("1", "2"):
        alertas.append(
            "ATENÇÃO: Emitente no Simples Nacional. Pelo art. 13 §6º LC 123/2006, "
            "o optante do SN não é substituto tributário nas operações interestaduais, "
            "EXCETO se indicado como ST no PGDAS-D. Verifique a habilitação específica."
        )
        observacoes.append(
            "Resolução CGSN 140/2018, art. 28: o SN recolhe o ICMS-ST quando "
            "expressamente indicado no PGDAS como substituto."
        )

    # ── 3. Destinatário contribuinte ─────────────────────────────────────────
    is_contribuinte = nfe.destinatario.is_contribuinte
    consumidor_final = nfe.consumidor_final == "1"
    if consumidor_final or not is_contribuinte:
        alertas.append(
            "Destinatário é consumidor final ou não contribuinte. "
            "Pode haver incidência de DIFAL (EC 87/2015 + Convênio ICMS 236/2021) "
            "em vez de ST clássica."
        )

    # ── 4. CEST sujeita à ST? ────────────────────────────────────────────────
    # Fallback: se CEST não veio no XML, tenta inferir pelo NCM
    if not cest and ncm:
        cest_inferido = inferir_cest_por_ncm(ncm)
        if cest_inferido:
            cest = cest_inferido
            alertas.append(
                f"CEST não informado no XML. CEST inferido pelo NCM {ncm}: {cest}. "
                "Confirme o CEST correto na tabela CONFAZ antes de recolher."
            )
        else:
            alertas.append(
                f"CEST não informado no XML e NCM {ncm} não encontrado na tabela de inferência. "
                "Informe o CEST manualmente para calcular a ST."
            )

    sujeita_st, justificativa_ncm = cest_tem_st(cest, uf_dest)
    segmento = identificar_segmento_ncm(ncm)
    cest_prefixo = cest.replace(".", "").strip()[:2] if cest else ""

    # CST também indica ST?
    cst_com_st = cst_indica_st(cst)
    if cst_com_st and not sujeita_st:
        sujeita_st = True
        justificativa_ncm += f" | CST/CSOSN {cst} indica cobrança de ICMS-ST"

    if not sujeita_st:
        alertas.append(
            f"NCM {ncm} não identificada na base de produtos sujeitos à ST. "
            "Verificar tabela CEST estadual atualizada."
        )

    # ── 5. Protocolo / convênio ─────────────────────────────────────────────
    protocolo = None
    ha_protocolo = False
    prot_numero = ""
    legislacao_aplicada = ""

    if is_interestadual and sujeita_st:
        protocolo = buscar_protocolo(uf_orig, uf_dest, cest_prefixo)
        if protocolo:
            ha_protocolo = True
            prot_numero = protocolo.get("numero", "")
            legislacao_aplicada = (
                f"{prot_numero} | Convênio ICMS 142/2018"
            )
        else:
            # Verifica convênio nacional geral
            ha_protocolo = False
            prot_numero = "Não localizado"
            legislacao_aplicada = "Convênio ICMS 142/2018 (verificar Anexo por NCM/CEST)"
            alertas.append(
                f"Não localizado protocolo ou convênio ST específico entre {uf_orig} e {uf_dest} "
                f"para CEST {cest} / NCM {ncm}. "
                "A responsabilidade pela ST pode ser do destinatário (antecipação tributária). "
                "Consulte a legislação da UF destinatária."
            )

    elif not is_interestadual:
        ha_protocolo = True  # ST interna
        prot_numero = "ST interna — legislação estadual"
        legislacao_aplicada = f"Legislação interna do estado {uf_orig}"

    # ── 6. Alíquotas ────────────────────────────────────────────────────────
    alq_inter = get_aliquota_interestadual(uf_orig, uf_dest, crt)
    alq_interna = get_aliquota_interna(uf_dest, "geral")
    alq_fcp = get_fcp(uf_dest)

    # Valida alíquota declarada no XML vs. calculada
    if produto.aliquota_icms > 0 and abs(produto.aliquota_icms - alq_inter) > 0.5:
        alertas.append(
            f"DIVERGÊNCIA DE ALÍQUOTA: XML declara {produto.aliquota_icms:.2f}% "
            f"mas a Resolução SF 22/1989 indica {alq_inter:.2f}% para {uf_orig}→{uf_dest}. "
            "Verificar se há regime especial ou redução."
        )
        alq_inter = produto.aliquota_icms  # usa a declarada

    # ── 7. MVA ───────────────────────────────────────────────────────────────
    cest_full = cest if cest else ""
    mva_orig, aliq_int_cest, mva_fonte, pmpf_flag, monofasico_flag = get_mva(cest_full, uf_dest)
    # Usa a alíquota interna específica do CEST (mais precisa que a geral do estado)
    alq_interna = aliq_int_cest if aliq_int_cest > 0 else alq_interna

    # Se XML declarou MVA e base não tem — usa o declarado
    if mva_orig == 0.0 and produto.mva_declarado > 0:
        mva_orig = produto.mva_declarado
        mva_fonte = "MVA declarado no XML (sem correspondência na base legislativa local)"
        alertas.append(
            f"MVA utilizado ({mva_orig:.2f}%) foi extraído do próprio XML. "
            "Verificar se corresponde à legislação vigente da UF destinatária."
        )
    elif mva_orig == 0.0:
        alertas.append(
            "MVA não localizado para este CEST/NCM. "
            "Consultar tabela CEST atualizada do estado destinatário. "
            "CÁLCULO ST NÃO PODE SER CONCLUÍDO SEM MVA VÁLIDO."
        )

    # ── 8. Reduções de base ─────────────────────────────────────────────────
    reducao_bc_proprio = produto.reducao_bc
    reducao_bc_st = produto.reducao_bc_st

    # ── 9. Benefícios fiscais ────────────────────────────────────────────────
    benef_estado = get_beneficios(uf_dest)
    for chave, benef in benef_estado.items():
        ncm_aplic = benef.get("ncm_aplicavel", [])
        if ncm_aplic:
            if any(ncm.startswith(n) for n in ncm_aplic):
                beneficios.append(
                    f"BENEFÍCIO FISCAL: {benef['descricao']} — {benef['legislacao']}"
                )
        else:
            beneficios.append(
                f"BENEFÍCIO FISCAL disponível em {uf_dest}: {benef['descricao']} — {benef['legislacao']}"
            )

    # ── 10. Verificações especiais ───────────────────────────────────────────
    # Monofásico e PMPF já retornados pelo get_mva()
    if monofasico_flag:
        alertas.append(
            f"PRODUTO MONOFÁSICO: NCM {ncm} / CEST {cest} está sujeito à tributação monofásica. "
            "A ST clássica não se aplica. Verificar Convênio específico do produto."
        )
    if pmpf_flag:
        alertas.append(
            f"PMPF: Produto sujeito ao Preço Médio Ponderado a Consumidor Final (PMPF). "
            "Consultar tabela PMPF vigente publicada pela SEFAZ do estado destinatário."
        )

    # Inscrição ST do emitente
    if is_interestadual and not nfe.emitente.ie_st:
        alertas.append(
            f"Emitente não possui Inscrição Estadual ST no estado {uf_dest}. "
            "Verificar se há regime especial ou se o destinatário deve recolher por antecipação."
        )

    # Validade temporal (simplificado)
    if protocolo:
        vig = protocolo.get("vigencia", "")
        if vig:
            observacoes.append(f"Protocolo em vigor desde {vig}. Verificar se não houve denúncia.")

    # ── 11. Cálculo completo ─────────────────────────────────────────────────
    resultado = executar_calculo_completo(
        uf_origem=uf_orig,
        uf_destino=uf_dest,
        ncm=ncm,
        cest=cest,
        cfop=cfop,
        crt=crt,
        valor_mercadoria=produto.valor_total,
        valor_frete=frete_proporcional,
        valor_seguro=seguro_proporcional,
        valor_ipi=produto.valor_ipi,
        valor_despesas=outros_proporcional,
        valor_desconto=0.0,
        valor_outros=0.0,
        aliquota_interestadual=alq_inter,
        aliquota_interna=alq_interna,
        mva_original=mva_orig,
        reducao_bc_proprio=reducao_bc_proprio,
        reducao_bc_st=reducao_bc_st,
        aliquota_fcp=alq_fcp,
        protocolo_numero=prot_numero,
        legislacao_aplicada=legislacao_aplicada,
        ha_protocolo=ha_protocolo,
        is_operacao_interna=is_interna,
        beneficios=beneficios,
        alertas_externos=alertas,
    )

    resultado.observacoes = observacoes

    # Comparação com o declarado no XML
    divergencias = []
    if produto.valor_st_declarado > 0:
        diff = abs(resultado.valor_icms_st - produto.valor_st_declarado)
        if diff > 0.10:
            divergencias.append(
                f"DIVERGÊNCIA ST: Calculado R$ {resultado.valor_icms_st:.2f} | "
                f"Declarado no XML R$ {produto.valor_st_declarado:.2f} | "
                f"Diferença R$ {diff:.2f}"
            )
            resultado.alertas.append(divergencias[-1])

    return {
        "produto": produto,
        "tipo_operacao": tipo_operacao,
        "regime_emitente": regime,
        "segmento_ncm": segmento,
        "sujeita_st": sujeita_st,
        "justificativa_ncm": justificativa_ncm,
        "ha_protocolo": ha_protocolo,
        "mva_fonte": mva_fonte,
        "resultado": resultado,
        "divergencias_xml": divergencias,
    }


# ──────────────────────────────────────────────────────────────────────────────
# ANÁLISE COMPLETA DA NF-e
# ──────────────────────────────────────────────────────────────────────────────

def analisar_nfe(nfe: DadosNFe) -> dict:
    """Analisa todos os itens da NF-e e consolida o resultado."""

    if nfe.erros_parse:
        return {"erro": True, "mensagens": nfe.erros_parse}

    total_itens = len(nfe.produtos)
    if total_itens == 0:
        return {"erro": True, "mensagens": ["Nenhum produto encontrado no XML."]}

    # Distribui frete/seguro proporcionalmente
    v_prod_total = nfe.totais.v_prod or sum(p.valor_total for p in nfe.produtos) or 1.0
    v_frete = nfe.totais.v_frete
    v_seg = nfe.totais.v_seg
    v_outros = nfe.totais.v_outro

    analises = []
    for prod in nfe.produtos:
        proporcao = prod.valor_total / v_prod_total if v_prod_total else 1 / total_itens
        analise = analisar_item(
            produto=prod,
            nfe=nfe,
            frete_proporcional=round(v_frete * proporcao, 2),
            seguro_proporcional=round(v_seg * proporcao, 2),
            outros_proporcional=round(v_outros * proporcao, 2),
        )
        analises.append(analise)

    # Totais consolidados
    total_st_calculado = sum(a["resultado"].valor_icms_st for a in analises)
    total_fcp_st = sum(a["resultado"].valor_fcp_st for a in analises)
    total_recolher = sum(a["resultado"].valor_total_st_recolher for a in analises)

    return {
        "erro": False,
        "nfe": nfe,
        "analises": analises,
        "consolidado": {
            "total_icms_st_calculado": round(total_st_calculado, 2),
            "total_fcp_st": round(total_fcp_st, 2),
            "total_recolher": round(total_recolher, 2),
            "total_st_declarado_xml": round(nfe.totais.v_icms_st, 2),
            "total_fcp_st_declarado": round(nfe.totais.v_fcp_st, 2),
        },
    }


def analisar_arquivo(caminho: str) -> dict:
    """Entry point: recebe caminho do XML e retorna análise completa."""
    nfe = parse_xml_nfe(caminho)
    return analisar_nfe(nfe)


def analisar_xml_string(xml: str) -> dict:
    """Entry point: recebe string XML e retorna análise completa."""
    nfe = parse_xml_string(xml)
    return analisar_nfe(nfe)

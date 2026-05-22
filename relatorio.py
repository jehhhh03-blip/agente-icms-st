# -*- coding: utf-8 -*-
"""
Gerador de relatorio textual estruturado do Agente ICMS-ST.
Produz saida formatada para console e para arquivo .txt.
"""

from calculadora_st import ResultadoCalculo
from parser_nfe import DadosNFe, DadosProduto
from datetime import datetime


SEP_DUPLO   = "=" * 80
SEP_SIMPLES = "-" * 80


def _linha(rotulo: str, valor, prefixo: str = "  ") -> str:
    return f"{prefixo}{rotulo:<35} {valor}"


def _secao(titulo: str) -> str:
    return f"\n{SEP_SIMPLES}\n  {titulo.upper()}\n{SEP_SIMPLES}"


def gerar_relatorio(analise: dict) -> str:
    """
    Recebe o dict retornado por agente_st.analisar_nfe() e gera relatorio.
    """
    linhas = []
    add = linhas.append

    if analise.get("erro"):
        add(SEP_DUPLO)
        add("  AGENTE ICMS-ST -- ERRO NA ANALISE")
        add(SEP_DUPLO)
        for msg in analise.get("mensagens", []):
            add(f"  [ERRO] {msg}")
        return "\n".join(linhas)

    nfe: DadosNFe = analise["nfe"]
    analises: list = analise["analises"]
    cons: dict = analise["consolidado"]

    # CABECALHO
    add(SEP_DUPLO)
    add("  AGENTE DE INTELIGENCIA TRIBUTARIA -- ICMS-ST")
    add("  Analise Automatizada de Substituicao Tributaria")
    add(f"  Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    add(SEP_DUPLO)

    # DADOS DA NF-e
    add(_secao("1. IDENTIFICACAO DA NF-E"))
    add(_linha("Numero NF-e:", nfe.numero or "-"))
    add(_linha("Serie:", nfe.serie or "-"))
    add(_linha("Data de Emissao:", nfe.data_emissao or "-"))
    add(_linha("Natureza da Operacao:", nfe.nat_op or "-"))
    add(_linha("Chave de Acesso:", nfe.chave or "-"))
    add("")
    add(_linha("Emitente:", nfe.emitente.nome or "-"))
    add(_linha("CNPJ Emitente:", nfe.emitente.cnpj or "-"))
    add(_linha("UF Emitente:", nfe.emitente.uf or "-"))
    regime_map = {"1": "Simples Nacional", "2": "SN - Excesso de Receita", "3": "Regime Normal"}
    add(_linha("CRT (Regime Tributario):", f"{nfe.emitente.crt} - " + regime_map.get(nfe.emitente.crt, "Nao informado")))
    add(_linha("IE-ST Emitente:", nfe.emitente.ie_st or "Nao informado"))
    add("")
    add(_linha("Destinatario:", nfe.destinatario.nome or "-"))
    add(_linha("CNPJ/CPF Destinatario:", nfe.destinatario.cnpj_cpf or "-"))
    add(_linha("UF Destinatario:", nfe.destinatario.uf or "-"))
    add(_linha("Contribuinte ICMS:", "SIM" if nfe.destinatario.is_contribuinte else "NAO"))
    ind_map = {"1": "Contribuinte com IE", "2": "Contribuinte isento", "9": "Nao contribuinte"}
    add(_linha("indIEDest:", f"{nfe.destinatario.ind_iedest} - " + ind_map.get(nfe.destinatario.ind_iedest, "-")))
    add("")
    add(_linha("Consumidor Final:", "SIM" if nfe.consumidor_final == "1" else "NAO"))
    add(_linha("Total Produtos (XML):", f"R$ {nfe.totais.v_prod:.2f}"))
    add(_linha("Total NF-e (XML):", f"R$ {nfe.totais.v_nf:.2f}"))
    add(_linha("ICMS-ST declarado (XML):", f"R$ {nfe.totais.v_icms_st:.2f}"))
    add(_linha("FCP-ST declarado (XML):", f"R$ {nfe.totais.v_fcp_st:.2f}"))

    # ANALISE POR ITEM
    for idx, analise_item in enumerate(analises, 1):
        prod: DadosProduto = analise_item["produto"]
        res: ResultadoCalculo = analise_item["resultado"]

        add("")
        add(SEP_DUPLO)
        add(f"  ITEM {idx:02d} -- {prod.descricao}")
        add(SEP_DUPLO)

        add(_secao(f"2.{idx} RESUMO DA OPERACAO"))
        add(_linha("UF Origem:", res.uf_origem))
        add(_linha("UF Destino:", res.uf_destino))
        add(_linha("Tipo de Operacao:", analise_item["tipo_operacao"]))
        add(_linha("Regime Emitente:", analise_item["regime_emitente"]))
        add(_linha("NCM:", prod.ncm))
        add(_linha("CEST:", prod.cest or "Nao informado"))
        add(_linha("CFOP:", prod.cfop))
        add(_linha("CST/CSOSN:", prod.cst_csosn))
        add(_linha("Segmento (NCM):", analise_item["segmento_ncm"]))
        add(_linha("Produto sujeito a ST:", "[SIM]" if analise_item["sujeita_st"] else "[NAO IDENTIFICADO]"))
        add(_linha("Justificativa:", analise_item["justificativa_ncm"]))

        add(_secao(f"3.{idx} ANALISE LEGAL"))
        add(_linha("Existe protocolo/convenio ST:", "[SIM]" if res.protocolo_encontrado else "[NAO LOCALIZADO]"))
        add(_linha("Protocolo/Convenio:", res.protocolo_numero or "-"))
        add(_linha("Legislacao aplicada:", res.legislacao_aplicada or "-"))
        add(_linha("MVA fonte:", analise_item["mva_fonte"]))
        add(_linha("MVA Original:", f"{res.mva_original:.4f}%"))
        add(_linha("MVA Ajustado:", f"{res.mva_ajustado:.4f}%" if res.mva_ajustado else "-"))
        add(_linha("Tipo de MVA:", res.mva_tipo or "-"))
        add(_linha("Aliquota Interestadual:", f"{res.aliquota_interestadual:.2f}%"))
        add(_linha("Aliquota Interna (destino):", f"{res.aliquota_interna:.2f}%"))
        add(_linha("FCP Aplicavel:", f"{res.aliquota_fcp:.2f}%" if res.aliquota_fcp > 0 else "Nao aplicavel"))
        if res.reducao_bc_proprio > 0:
            add(_linha("Reducao BC Proprio:", f"{res.reducao_bc_proprio:.2f}%"))
        if res.reducao_bc_st > 0:
            add(_linha("Reducao BC ST:", f"{res.reducao_bc_st:.2f}%"))
        add("")
        if res.beneficios_identificados:
            add("  BENEFICIOS FISCAIS IDENTIFICADOS:")
            for b in res.beneficios_identificados:
                add(f"    * {b}")
        else:
            add("  Beneficios fiscais: Nenhum identificado para este produto/estado.")

        add(_secao(f"4.{idx} MEMORIA DE CALCULO -- PASSO A PASSO"))
        add(f"  Produto: {prod.descricao}")
        add(f"  Codigo: {prod.codigo} | Qtde: {prod.quantidade} {prod.unidade}")
        add(f"  Valor unitario: R$ {prod.valor_unitario:.4f} | Total produto: R$ {prod.valor_total:.2f}")
        add(f"  Valor IPI: R$ {prod.valor_ipi:.2f}")
        add("")
        for passo in res.passos_calculo:
            for linha_passo in passo.split("\n"):
                add(f"  {linha_passo}")
            add("")

        add(_secao(f"5.{idx} RESULTADO FINAL DO ITEM"))
        add(_linha("Incide ICMS-ST:", "[SIM]" if res.ha_incidencia_st else "[NAO]"))
        add(_linha("Base de calculo ST:", f"R$ {res.base_calculo_st:.2f}"))
        add(_linha("ICMS Proprio:", f"R$ {res.valor_icms_proprio:.2f}"))
        add(_linha("ICMS-ST:", f"R$ {res.valor_icms_st:.2f}"))
        if res.valor_fcp_st > 0:
            add(_linha("FCP-ST:", f"R$ {res.valor_fcp_st:.2f}"))
        add(_linha("TOTAL A RECOLHER (ST + FCP):", f"R$ {res.valor_total_st_recolher:.2f}"))
        add(_linha("Responsavel pelo recolhimento:", res.responsavel_recolhimento))
        add(_linha("Nivel de confianca:", res.nivel_confianca))
        add("")
        add("  Fundamentacao Legal:")
        add(f"    {res.fundamento_legal}")

        if prod.valor_st_declarado > 0:
            add("")
            add("  Valores declarados no XML para comparacao:")
            add(_linha("  BC ST declarado:", f"R$ {prod.bc_st_declarado:.2f}"))
            add(_linha("  MVA declarado:", f"{prod.mva_declarado:.4f}%"))
            add(_linha("  ICMS-ST declarado:", f"R$ {prod.valor_st_declarado:.2f}"))

        if analise_item["divergencias_xml"]:
            add("")
            add("  [ATENCAO] DIVERGENCIAS ENCONTRADAS:")
            for div in analise_item["divergencias_xml"]:
                add(f"    * {div}")

        if res.alertas:
            add("")
            add("  [ALERTA] RISCOS TRIBUTARIOS:")
            for alerta in res.alertas:
                add(f"    >> {alerta}")

        if res.observacoes:
            add("")
            add("  [INFO] OBSERVACOES FISCAIS:")
            for obs in res.observacoes:
                add(f"    * {obs}")

    # CONSOLIDADO GERAL
    add("")
    add(SEP_DUPLO)
    add("  CONSOLIDADO GERAL DA NF-E")
    add(SEP_DUPLO)
    add(_linha("Total ICMS-ST Calculado:", f"R$ {cons['total_icms_st_calculado']:.2f}"))
    add(_linha("Total FCP-ST Calculado:", f"R$ {cons['total_fcp_st']:.2f}"))
    add(_linha("TOTAL A RECOLHER:", f"R$ {cons['total_recolher']:.2f}"))
    add("")
    add(_linha("ICMS-ST Declarado no XML:", f"R$ {cons['total_st_declarado_xml']:.2f}"))
    add(_linha("FCP-ST Declarado no XML:", f"R$ {cons['total_fcp_st_declarado']:.2f}"))

    diff_st = cons["total_icms_st_calculado"] - cons["total_st_declarado_xml"]
    if abs(diff_st) > 0.10:
        add("")
        add(f"  [DIVERGENCIA TOTAL ST]: R$ {diff_st:+.2f} (calculado vs. declarado)")
        if diff_st > 0:
            add("  >> ST possivelmente SUBDECLARADA. Risco de autuacao.")
        else:
            add("  >> ST possivelmente SOBREDECLARADA. Verificar possivel ressarcimento.")

    add("")
    add(_secao("REFERENCIAS LEGAIS PRINCIPAIS"))
    refs = [
        "* LC 87/1996 (Lei Kandir) arts. 6 a 10 (ST), art. 13 (base de calculo)",
        "* LC 123/2006 Simples Nacional: art. 13 par.6 (ST no SN)",
        "* Resolucao CGSN 140/2018: regras ST para optantes do SN",
        "* Resolucao SF 22/1989: aliquotas interestaduais",
        "* EC 87/2015 + Convenio ICMS 236/2021: DIFAL nao contribuintes",
        "* Convenio ICMS 142/2018: regimes ST e antecipacao -- framework nacional",
        "* Convenio ICMS 52/2017: DIFAL e partilha entre estados",
        "* Tabela CEST (Convenio ICMS 92/2015 e atualizacoes): segmentos sujeitos a ST",
    ]
    for ref in refs:
        add(f"  {ref}")

    add("")
    add(SEP_DUPLO)
    add("  DISCLAIMER: Esta analise e gerada automaticamente e tem carater orientativo.")
    add("  Sempre confirme com a legislacao vigente da UF destinataria e com um")
    add("  profissional habilitado (contador/advogado tributarista) antes de recolher.")
    add(SEP_DUPLO)

    return "\n".join(linhas)


def salvar_relatorio(relatorio: str, caminho: str) -> None:
    """Salva o relatorio em arquivo de texto."""
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(relatorio)
    print(f"\n[OK] Relatorio salvo em: {caminho}")


def gerar_relatorio_json(analise: dict) -> dict:
    """Versao JSON do relatorio para integracao com sistemas."""
    if analise.get("erro"):
        return {"status": "erro", "mensagens": analise.get("mensagens", [])}

    nfe = analise["nfe"]
    cons = analise["consolidado"]

    # Valor total dos produtos e percentual ST
    total_valor_produtos = round(sum(a["produto"].valor_total for a in analise["analises"]), 2)
    pct_st = round(cons["total_recolher"] / total_valor_produtos * 100, 2) if total_valor_produtos > 0 else 0.0

    resultado_json = {
        "status": "ok",
        "nfe": {
            "numero": nfe.numero,
            "serie": nfe.serie,
            "data_emissao": nfe.data_emissao,
            "chave": nfe.chave,
            "emitente_uf": nfe.emitente.uf,
            "emitente_cnpj": nfe.emitente.cnpj,
            "emitente_crt": nfe.emitente.crt,
            "destinatario_uf": nfe.destinatario.uf,
            "destinatario_cnpj_cpf": nfe.destinatario.cnpj_cpf,
            "destinatario_contribuinte": nfe.destinatario.is_contribuinte,
        },
        "consolidado": {
            **cons,
            "total_valor_produtos": total_valor_produtos,
            "percentual_st_sobre_produto": pct_st,
        },
        "itens": [],
    }

    for a in analise["analises"]:
        res: ResultadoCalculo = a["resultado"]
        prod = a["produto"]
        resultado_json["itens"].append({
            "descricao": prod.descricao,
            "ncm": prod.ncm,
            "cest": prod.cest,
            "cfop": prod.cfop,
            "cst_csosn": prod.cst_csosn,
            "valor_produto": prod.valor_total,
            "ha_incidencia_st": res.ha_incidencia_st,
            "protocolo": res.protocolo_numero,
            "legislacao": res.legislacao_aplicada,
            "mva_original": res.mva_original,
            "mva_ajustado": res.mva_ajustado,
            "aliquota_interna": res.aliquota_interna,
            "aliquota_interestadual": res.aliquota_interestadual,
            "base_icms_proprio": res.base_icms_proprio,
            "icms_proprio": res.valor_icms_proprio,
            "base_st": res.base_calculo_st,
            "icms_st": res.valor_icms_st,
            "fcp_st": res.valor_fcp_st,
            "total_recolher": res.valor_total_st_recolher,
            "responsavel": res.responsavel_recolhimento,
            "nivel_confianca": res.nivel_confianca,
            "fundamento_legal": res.fundamento_legal,
            "alertas": res.alertas,
            "beneficios": res.beneficios_identificados,
            "passos_calculo": res.passos_calculo,
        })

    return resultado_json

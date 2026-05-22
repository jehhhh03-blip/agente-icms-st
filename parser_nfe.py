# -*- coding: utf-8 -*-
"""
Parser de XML NF-e (padrão SEFAZ — layout 4.00)
Extrai todos os campos necessários para a análise de ICMS-ST.
"""

import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from typing import Optional


NF_NS = "http://www.portalfiscal.inf.br/nfe"


def _tag(ns: str, nome: str) -> str:
    return f"{{{ns}}}{nome}"


def _find_text(elem, caminho: str, ns: str = NF_NS) -> str:
    """Busca texto em um elemento XML, suportando namespace."""
    partes = caminho.split("/")
    atual = elem
    for parte in partes:
        if atual is None:
            return ""
        atual = atual.find(_tag(ns, parte))
    return (atual.text or "").strip() if atual is not None else ""


def _find_float(elem, caminho: str, ns: str = NF_NS) -> float:
    txt = _find_text(elem, caminho, ns)
    try:
        return float(txt)
    except (ValueError, TypeError):
        return 0.0


@dataclass
class DadosEmitente:
    cnpj: str = ""
    nome: str = ""
    uf: str = ""
    crt: str = ""  # 1=SN, 2=SN excesso, 3=Normal
    ie: str = ""
    ie_st: str = ""
    cnae: str = ""


@dataclass
class DadosDestinatario:
    cnpj_cpf: str = ""
    nome: str = ""
    uf: str = ""
    ie: str = ""
    ind_iedest: str = ""  # 1=contribuinte, 2=isento, 9=não contribuinte
    is_contribuinte: bool = False


@dataclass
class DadosProduto:
    codigo: str = ""
    descricao: str = ""
    ncm: str = ""
    cest: str = ""
    cfop: str = ""
    unidade: str = ""
    quantidade: float = 0.0
    valor_unitario: float = 0.0
    valor_total: float = 0.0
    # Tributação ICMS declarada
    cst_csosn: str = ""
    modalidade_bc: str = ""          # 0=margem, 1=pauta, 2=preço tabelado, 3=valor operação
    modalidade_bc_st: str = ""
    aliquota_icms: float = 0.0
    valor_icms: float = 0.0
    reducao_bc: float = 0.0
    reducao_bc_st: float = 0.0
    mva_declarado: float = 0.0
    bc_st_declarado: float = 0.0
    aliquota_st_declarado: float = 0.0
    valor_st_declarado: float = 0.0
    # IPI
    cst_ipi: str = ""
    aliquota_ipi: float = 0.0
    valor_ipi: float = 0.0
    # PIS/COFINS (referência)
    cst_pis: str = ""
    cst_cofins: str = ""


@dataclass
class DadosTotais:
    v_prod: float = 0.0
    v_frete: float = 0.0
    v_seg: float = 0.0
    v_desc: float = 0.0
    v_outro: float = 0.0
    v_ipi: float = 0.0
    v_icms: float = 0.0
    v_icms_st: float = 0.0
    v_fcp_st: float = 0.0
    v_nf: float = 0.0


@dataclass
class DadosNFe:
    chave: str = ""
    numero: str = ""
    serie: str = ""
    data_emissao: str = ""
    nat_op: str = ""
    uf_emissao: str = ""
    tipo_op: str = ""  # 0=entrada, 1=saída
    finalidade: str = ""
    consumidor_final: str = ""  # 0=normal, 1=consumidor final
    presenca: str = ""
    ind_pag: str = ""
    emitente: DadosEmitente = field(default_factory=DadosEmitente)
    destinatario: DadosDestinatario = field(default_factory=DadosDestinatario)
    produtos: list = field(default_factory=list)
    totais: DadosTotais = field(default_factory=DadosTotais)
    info_complementar: str = ""
    erros_parse: list = field(default_factory=list)


def _parse_emitente(emit_elem) -> DadosEmitente:
    emit = DadosEmitente()
    emit.cnpj = _find_text(emit_elem, "CNPJ")
    emit.nome = _find_text(emit_elem, "xNome")
    emit.uf = _find_text(emit_elem, "enderEmit/UF")
    emit.crt = _find_text(emit_elem, "CRT")
    emit.ie = _find_text(emit_elem, "IE")
    emit.ie_st = _find_text(emit_elem, "IEST")
    emit.cnae = _find_text(emit_elem, "CNAE")
    return emit


def _parse_destinatario(dest_elem) -> DadosDestinatario:
    dest = DadosDestinatario()
    dest.cnpj_cpf = _find_text(dest_elem, "CNPJ") or _find_text(dest_elem, "CPF")
    dest.nome = _find_text(dest_elem, "xNome")
    dest.uf = _find_text(dest_elem, "enderDest/UF")
    dest.ie = _find_text(dest_elem, "IE")
    dest.ind_iedest = _find_text(dest_elem, "indIEDest")
    # 1 = contribuinte com IE, 2 = isento, 9 = não contribuinte
    dest.is_contribuinte = dest.ind_iedest == "1" and bool(dest.ie and dest.ie not in ("ISENTO", ""))
    return dest


def _parse_icms_grupo(imposto_elem) -> dict:
    """Extrai dados ICMS de qualquer grupo (ICMS00, ICMS10, ICMS20, etc.)."""
    ns = NF_NS
    icms_tag = _tag(ns, "ICMS")
    icms_elem = imposto_elem.find(icms_tag)
    if icms_elem is None:
        return {}

    dados = {}
    # Encontra o grupo dentro de <ICMS>
    for grupo in icms_elem:
        tag_local = grupo.tag.split("}")[-1] if "}" in grupo.tag else grupo.tag
        dados["grupo"] = tag_local

        def g(nome): return _find_text(grupo, nome)
        def gf(nome): return _find_float(grupo, nome)

        dados["cst"] = g("CST") or g("CSOSN")
        dados["modalidade_bc"] = g("modBC")
        dados["modalidade_bc_st"] = g("modBCST")
        dados["reducao_bc"] = gf("pRedBC")
        dados["reducao_bc_st"] = gf("pRedBCST")
        dados["bc_icms"] = gf("vBC")
        dados["aliquota_icms"] = gf("pICMS")
        dados["valor_icms"] = gf("vICMS")
        dados["mva"] = gf("pMVAST")
        dados["bc_st"] = gf("vBCST")
        dados["aliquota_st"] = gf("pICMSST")
        dados["valor_st"] = gf("vICMSST")
        dados["valor_fcp_st"] = gf("vFCPST")
        dados["aliquota_fcp_st"] = gf("pFCPST")
        break  # só um grupo por item

    return dados


def _parse_ipi(imposto_elem) -> dict:
    ns = NF_NS
    ipi_elem = imposto_elem.find(_tag(ns, "IPI"))
    if ipi_elem is None:
        return {}
    dados = {}
    for sub in ["IPITrib", "IPINT"]:
        filho = ipi_elem.find(_tag(ns, sub))
        if filho:
            dados["cst"] = _find_text(filho, "CST")
            dados["aliquota"] = _find_float(filho, "pIPI")
            dados["valor"] = _find_float(filho, "vIPI")
            break
    return dados


def _parse_produto(det_elem) -> DadosProduto:
    ns = NF_NS
    prod_elem = det_elem.find(_tag(ns, "prod"))
    imp_elem = det_elem.find(_tag(ns, "imposto"))

    p = DadosProduto()
    if prod_elem is not None:
        p.codigo = _find_text(prod_elem, "cProd")
        p.descricao = _find_text(prod_elem, "xProd")
        p.ncm = _find_text(prod_elem, "NCM")
        p.cest = _find_text(prod_elem, "CEST")
        p.cfop = _find_text(prod_elem, "CFOP")
        p.unidade = _find_text(prod_elem, "uCom")
        p.quantidade = _find_float(prod_elem, "qCom")
        p.valor_unitario = _find_float(prod_elem, "vUnCom")
        p.valor_total = _find_float(prod_elem, "vProd")

    if imp_elem is not None:
        icms = _parse_icms_grupo(imp_elem)
        p.cst_csosn = icms.get("cst", "")
        p.modalidade_bc = icms.get("modalidade_bc", "")
        p.modalidade_bc_st = icms.get("modalidade_bc_st", "")
        p.aliquota_icms = icms.get("aliquota_icms", 0.0)
        p.valor_icms = icms.get("valor_icms", 0.0)
        p.reducao_bc = icms.get("reducao_bc", 0.0)
        p.reducao_bc_st = icms.get("reducao_bc_st", 0.0)
        p.mva_declarado = icms.get("mva", 0.0)
        p.bc_st_declarado = icms.get("bc_st", 0.0)
        p.aliquota_st_declarado = icms.get("aliquota_st", 0.0)
        p.valor_st_declarado = icms.get("valor_st", 0.0)

        ipi = _parse_ipi(imp_elem)
        p.cst_ipi = ipi.get("cst", "")
        p.aliquota_ipi = ipi.get("aliquota", 0.0)
        p.valor_ipi = ipi.get("valor", 0.0)

    return p


def _parse_totais(total_elem) -> DadosTotais:
    ns = NF_NS
    t = DadosTotais()
    icms_tot = total_elem.find(_tag(ns, "ICMSTot"))
    if icms_tot is not None:
        t.v_prod = _find_float(icms_tot, "vProd")
        t.v_frete = _find_float(icms_tot, "vFrete")
        t.v_seg = _find_float(icms_tot, "vSeg")
        t.v_desc = _find_float(icms_tot, "vDesc")
        t.v_outro = _find_float(icms_tot, "vOutro")
        t.v_ipi = _find_float(icms_tot, "vIPI")
        t.v_icms = _find_float(icms_tot, "vICMS")
        t.v_icms_st = _find_float(icms_tot, "vST")
        t.v_fcp_st = _find_float(icms_tot, "vFCPST")
        t.v_nf = _find_float(icms_tot, "vNF")
    return t


def parse_xml_nfe(xml_path: str) -> DadosNFe:
    """
    Parseia um arquivo XML de NF-e e retorna DadosNFe populado.
    Suporta XML com ou sem o envelope <nfeProc>.
    """
    nfe = DadosNFe()

    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
    except ET.ParseError as e:
        nfe.erros_parse.append(f"Erro ao parsear XML: {e}")
        return nfe
    except FileNotFoundError:
        nfe.erros_parse.append(f"Arquivo não encontrado: {xml_path}")
        return nfe

    ns = NF_NS
    # Suporta raiz <nfeProc> ou <NFe> diretamente
    inf_nfe = root.find(f".//{_tag(ns, 'infNFe')}")
    if inf_nfe is None:
        nfe.erros_parse.append("Elemento <infNFe> não encontrado no XML.")
        return nfe

    # Chave de acesso
    nfe.chave = inf_nfe.get("Id", "").replace("NFe", "")

    # Identificação
    ide = inf_nfe.find(_tag(ns, "ide"))
    if ide is not None:
        nfe.numero = _find_text(ide, "nNF")
        nfe.serie = _find_text(ide, "serie")
        nfe.data_emissao = _find_text(ide, "dhEmi") or _find_text(ide, "dEmi")
        nfe.nat_op = _find_text(ide, "natOp")
        nfe.tipo_op = _find_text(ide, "tpNF")
        nfe.finalidade = _find_text(ide, "finNFe")
        nfe.consumidor_final = _find_text(ide, "indFinal")
        nfe.presenca = _find_text(ide, "indPres")
        uf_cod = _find_text(ide, "cUF")
        nfe.uf_emissao = _cod_uf_para_sigla(uf_cod)

    # Emitente
    emit_elem = inf_nfe.find(_tag(ns, "emit"))
    if emit_elem is not None:
        nfe.emitente = _parse_emitente(emit_elem)
        if not nfe.emitente.uf and nfe.uf_emissao:
            nfe.emitente.uf = nfe.uf_emissao

    # Destinatário
    dest_elem = inf_nfe.find(_tag(ns, "dest"))
    if dest_elem is not None:
        nfe.destinatario = _parse_destinatario(dest_elem)

    # Produtos (itens)
    for det in inf_nfe.findall(_tag(ns, "det")):
        nfe.produtos.append(_parse_produto(det))

    # Totais
    total_elem = inf_nfe.find(_tag(ns, "total"))
    if total_elem is not None:
        nfe.totais = _parse_totais(total_elem)

    # Info complementar
    inf_adic = inf_nfe.find(_tag(ns, "infAdic"))
    if inf_adic is not None:
        nfe.info_complementar = _find_text(inf_adic, "infCpl")

    return nfe


def _cod_uf_para_sigla(cod: str) -> str:
    """Converte código IBGE da UF para sigla."""
    mapa = {
        "11": "RO", "12": "AC", "13": "AM", "14": "RR", "15": "PA",
        "16": "AP", "17": "TO", "21": "MA", "22": "PI", "23": "CE",
        "24": "RN", "25": "PB", "26": "PE", "27": "AL", "28": "SE",
        "29": "BA", "31": "MG", "32": "ES", "33": "RJ", "35": "SP",
        "41": "PR", "42": "SC", "43": "RS", "50": "MS", "51": "MT",
        "52": "GO", "53": "DF",
    }
    return mapa.get(cod.strip(), cod.strip())


def parse_xml_string(xml_content: str) -> DadosNFe:
    """Versão que aceita string XML em vez de arquivo."""
    import tempfile, os
    with tempfile.NamedTemporaryFile(mode="w", suffix=".xml",
                                    encoding="utf-8", delete=False) as f:
        f.write(xml_content)
        tmp = f.name
    try:
        return parse_xml_nfe(tmp)
    finally:
        os.unlink(tmp)

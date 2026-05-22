# -*- coding: utf-8 -*-
"""
Servidor web Flask — Agente ICMS-ST
Landing page com upload de XML e análise tributária automática.
"""

import sys
import os
import json
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template, request, jsonify
from agente_st import analisar_arquivo
from relatorio import gerar_relatorio_json

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB máximo


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analisar", methods=["POST"])
def analisar():
    # Aceita um ou múltiplos XMLs enviados com o campo "xml"
    arquivos = [f for f in request.files.getlist("xml")
                if f and f.filename.lower().endswith(".xml")]
    if not arquivos:
        return jsonify({"erro": True, "mensagem": "Nenhum arquivo .xml enviado."}), 400

    resultados, erros = [], []

    for arquivo in arquivos:
        tmp_path = None
        try:
            with tempfile.NamedTemporaryFile(suffix=".xml", delete=False,
                                             mode="wb") as tmp:
                arquivo.save(tmp)
                tmp_path = tmp.name
            analise = analisar_arquivo(tmp_path)
            rel = gerar_relatorio_json(analise)
            rel["nome_arquivo"] = arquivo.filename
            resultados.append(rel)
        except Exception as e:
            erros.append({"arquivo": arquivo.filename, "erro": str(e)})
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.unlink(tmp_path)

    if not resultados:
        return jsonify({"erro": True,
                        "mensagem": "Falha em todos os arquivos: " +
                        "; ".join(f"{e['arquivo']}: {e['erro']}" for e in erros)}), 500

    # ── Arquivo único — retorna formato original (compatível) ─────────────
    if len(resultados) == 1:
        r = resultados[0]
        if erros:
            r["avisos"] = erros
        return jsonify(r)

    # ── Lote — agrega todos os resultados ─────────────────────────────────
    def _soma(key):
        return round(sum(r["consolidado"].get(key, 0) for r in resultados), 2)

    total_valor_prod = _soma("total_valor_produtos")
    total_recolher   = _soma("total_recolher")
    pct_st = round(total_recolher / total_valor_prod * 100, 2) if total_valor_prod > 0 else 0.0

    # Achata itens adicionando referência à NF-e de origem
    itens_flat = []
    for r in resultados:
        numero_nfe = r["nfe"].get("numero", "-")
        for it in r.get("itens", []):
            it["nfe_numero"]   = numero_nfe
            it["nfe_arquivo"]  = r.get("nome_arquivo", "-")
            itens_flat.append(it)

    return jsonify({
        "status":         "ok",
        "modo":           "lote",
        "total_arquivos": len(resultados),
        "erros":          erros,
        "nfes":           resultados,
        # "nfe" e "consolidado" no nível raiz para compatibilidade com o header
        "nfe": resultados[0]["nfe"],
        "consolidado": {
            "total_icms_st_calculado":    _soma("total_icms_st_calculado"),
            "total_fcp_st":               _soma("total_fcp_st"),
            "total_recolher":             total_recolher,
            "total_st_declarado_xml":     _soma("total_st_declarado_xml"),
            "total_fcp_st_declarado":     _soma("total_fcp_st_declarado"),
            "total_valor_produtos":       total_valor_prod,
            "percentual_st_sobre_produto": pct_st,
        },
        "itens": itens_flat,
    })


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("  AGENTE ICMS-ST — Servidor Web")
    print("  Acesse: http://localhost:5000")
    print("=" * 60 + "\n")
    app.run(debug=False, host="0.0.0.0", port=5000)

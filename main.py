# -*- coding: utf-8 -*-
"""
Agente ICMS-ST — Interface de linha de comando
Uso: python main.py <caminho_do_xml> [--json] [--salvar]
"""

import sys
import os
import json
import argparse
from datetime import datetime

# Força UTF-8 no console Windows
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

# Garante que o diretório do projeto está no path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agente_st import analisar_arquivo
from relatorio import gerar_relatorio, salvar_relatorio, gerar_relatorio_json


BANNER = """
================================================================================
   AGENTE DE INTELIGENCIA TRIBUTARIA -- ICMS-ST v1.0
   Analise Automatizada de Substituicao Tributaria em NF-e
   Base Legal: Convenio ICMS 142/2018 | LC 87/1996 | LC 123/2006
================================================================================
"""


def main():
    parser = argparse.ArgumentParser(
        description="Agente de análise de ICMS-ST em arquivos XML de NF-e",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos:
  python main.py nota_fiscal.xml
  python main.py nota_fiscal.xml --salvar
  python main.py nota_fiscal.xml --json
  python main.py nota_fiscal.xml --json --salvar
        """,
    )
    parser.add_argument(
        "xml",
        help="Caminho para o arquivo XML da NF-e",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Saída em formato JSON (para integração com sistemas)",
    )
    parser.add_argument(
        "--salvar",
        action="store_true",
        help="Salva o relatório em arquivo (.txt ou .json)",
    )

    args = parser.parse_args()

    print(BANNER)

    # Verifica existência do arquivo
    if not os.path.isfile(args.xml):
        print(f"❌ Arquivo não encontrado: {args.xml}")
        sys.exit(1)

    print(f"📂 Analisando: {args.xml}")
    print("⏳ Processando...\n")

    try:
        analise = analisar_arquivo(args.xml)
    except Exception as e:
        print(f"❌ Erro durante a análise: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

    if args.json:
        saida = gerar_relatorio_json(analise)
        texto = json.dumps(saida, ensure_ascii=False, indent=2)
        print(texto)
        if args.salvar:
            base = os.path.splitext(args.xml)[0]
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            caminho_saida = f"{base}_ICMS_ST_{ts}.json"
            with open(caminho_saida, "w", encoding="utf-8") as f:
                f.write(texto)
            print(f"\n✅ JSON salvo em: {caminho_saida}")
    else:
        relatorio = gerar_relatorio(analise)
        print(relatorio)
        if args.salvar:
            base = os.path.splitext(args.xml)[0]
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            caminho_saida = f"{base}_ICMS_ST_{ts}.txt"
            salvar_relatorio(relatorio, caminho_saida)


if __name__ == "__main__":
    main()

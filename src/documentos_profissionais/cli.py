import argparse
import json
import sys
from pathlib import Path

from . import core
from .server import servir

AJUDA = """ARA 162 Documentos Profissionais — currículo, e-mails e apresentações claras.

Uso: ara162 <comando> [opções]

Comandos:
  demo                          demonstração offline (dados fictícios fixos)
  analisar ARQUIVO.json         analisa {tipo, titulo, texto} e devolve nota + checklist
  modelo TIPO [TEMA]            esqueleto pronto (email|curriculo|apresentacao)
  grafico [ARQUIVO]             gera assets/grafico.svg (ou o caminho dado)
  serve [--porta N]             interface web em 127.0.0.1:1620
  --version / --help

Nada sai da máquina: análise 100% local, sem rede.
"""


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("help", "-h", "--help"):
        print(AJUDA)
        return 0
    if argv[0] in ("--version", "version"):
        print(f"ara162 {core.VERSAO}")
        return 0
    comando, resto = argv[0], argv[1:]
    p = argparse.ArgumentParser(prog=f"ara162 {comando}")
    try:
        if comando == "demo":
            print(json.dumps(core.demo(), ensure_ascii=False, indent=2))
        elif comando == "analisar":
            p.add_argument("arquivo")
            a = p.parse_args(resto)
            documento = json.loads(Path(a.arquivo).read_text(encoding="utf-8"))
            print(json.dumps(core.analisar(documento), ensure_ascii=False, indent=2))
        elif comando == "modelo":
            p.add_argument("tipo")
            p.add_argument("tema", nargs="*", default=[])
            a = p.parse_args(resto)
            print(core.modelo(a.tipo, " ".join(a.tema))["modelo"])
        elif comando == "grafico":
            p.add_argument("arquivo", nargs="?", default="assets/grafico.svg")
            a = p.parse_args(resto)
            destino = Path(a.arquivo)
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(core.grafico_svg(), encoding="utf-8")
            print(f"gráfico em {destino}")
        elif comando == "serve":
            p.add_argument("--porta", type=int, default=core.PORTA)
            a = p.parse_args(resto)
            servir(a.porta)
        else:
            print(f"comando desconhecido: {comando}\n\n{AJUDA}", file=sys.stderr)
            return 2
    except (core.ErroDocumento, OSError, json.JSONDecodeError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0

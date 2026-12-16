#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif com PIL.

Cena: dashboard escuro azul-cinza, documento de vidro como herói à
esquerda, nota grande e checklist neon azul à direita — espelho da UI.
Dados reais da demo do agente.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from documentos_profissionais import core  # noqa: E402

RAIZ = os.path.join(os.path.dirname(__file__), "..")
L, A = 1100, 640
FUNDO = (10, 16, 29)
VIDRO = (20, 32, 54)
BORDA = (56, 120, 180)
NEON = (56, 189, 248)
TEXTO = (232, 241, 252)
SUAVE = (147, 167, 196)


def fonte(tamanho, negrito=False):
    nome = "DejaVuSans-Bold.ttf" if negrito else "DejaVuSans.ttf"
    caminho = "/usr/share/fonts/truetype/dejavu/" + nome
    if os.path.exists(caminho):
        return ImageFont.truetype(caminho, tamanho)
    return ImageFont.load_default()


def cena(progresso):
    d = core.demo()
    img = Image.new("RGB", (L, A), FUNDO)
    dr = ImageDraw.Draw(img, "RGBA")
    for i in range(40):  # brilho radial azul no canto
        r = 420 - i * 10
        dr.ellipse([L - r, -r // 2, L + r, r], fill=(18, 58, 107, 6))
    dr.rounded_rectangle([36, 30, 82, 76], 14, fill=(14, 116, 233))
    dr.text((44, 42), "162", font=fonte(20, True), fill=(4, 18, 31))
    dr.text((98, 32), "Documentos Profissionais", font=fonte(26, True), fill=TEXTO)
    dr.text((98, 64), "currículo, e-mails e apresentações claras — 100% local",
            font=fonte(15), fill=SUAVE)
    for i, rotulo in enumerate(("E-mail", "Currículo", "Apresentação")):
        x = 640 + i * 140
        ativo = i == 0
        dr.rounded_rectangle([x, 36, x + 128, 72], 18,
                             fill=(14, 116, 233) if ativo else VIDRO,
                             outline=BORDA, width=1)
        dr.text((x + 16, 45), rotulo, font=fonte(15, ativo), fill=TEXTO)
    # documento de vidro (herói)
    dr.rounded_rectangle([36, 110, 640, 560], 26, fill=(24, 40, 68, 235),
                         outline=BORDA, width=2)
    dr.polygon([(596, 110), (640, 154), (596, 154)], fill=(14, 26, 46),
               outline=BORDA)
    dr.text((64, 134), "ASSUNTO / TÍTULO", font=fonte(12, True), fill=SUAVE)
    dr.rounded_rectangle([64, 156, 612, 202], 12, fill=(8, 16, 30), outline=BORDA)
    dr.text((80, 168), "Proposta de piloto — decisão até sexta",
            font=fonte(17), fill=TEXTO)
    dr.text((64, 222), "TEXTO DO DOCUMENTO", font=fonte(12, True), fill=SUAVE)
    linhas = ["Olá, Marina. Escrevo para propor um piloto de",
              "duas semanas da nova rotina de relatórios.",
              "Hoje a equipe gasta seis horas por semana",
              "montando planilhas à mão…",
              "Você pode aprovar o início na próxima",
              "semana, por favor? Obrigado pela atenção."]
    for i, linha in enumerate(linhas):
        dr.text((80, 252 + i * 30), linha, font=fonte(17),
                fill=TEXTO if i < 2 + progresso // 2 else SUAVE)
    dr.rounded_rectangle([64, 486, 300, 534], 24, fill=(14, 116, 233))
    dr.text((92, 498), "Analisar documento", font=fonte(16, True), fill=(255, 255, 255))
    # painel nota + checklist
    dr.rounded_rectangle([668, 110, 1064, 300], 22, fill=VIDRO, outline=BORDA, width=1)
    dr.text((694, 128), "NOTA GERAL", font=fonte(12, True), fill=SUAVE)
    nota = round(d["email"]["nota"] * progresso / 11)
    dr.text((694, 148), str(nota), font=fonte(84, True), fill=NEON)
    dr.text((830, 196), f"checklist {d['email']['checklist']}",
            font=fonte(17), fill=TEXTO)
    dr.text((830, 224), f"{d['email']['palavras']} palavras", font=fonte(17), fill=SUAVE)
    dr.rounded_rectangle([668, 322, 1064, 560], 22, fill=VIDRO, outline=BORDA, width=1)
    dr.text((694, 340), "CHECKLIST", font=fonte(12, True), fill=SUAVE)
    itens = ["Assunto claro", "Saudação presente", "Objetivo no início",
             "Chamada para ação", "Despedida cordial", "Tamanho enxuto"]
    for i, item in enumerate(itens):
        y = 370 + i * 30
        feito = i * 2 < progresso
        dr.ellipse([694, y, 716, y + 22], fill=(14, 80, 120) if feito else (40, 52, 74))
        if feito:
            dr.text((699, y + 2), "✓", font=fonte(14, True), fill=(125, 211, 252))
        dr.text((728, y + 1), item, font=fonte(16), fill=TEXTO if feito else SUAVE)
    dr.text((36, 592), "ARA 162 · 127.0.0.1:1620 · nenhum texto sai da máquina",
            font=fonte(14), fill=SUAVE)
    return img


def main():
    os.makedirs(os.path.join(RAIZ, "assets"), exist_ok=True)
    cena(11).save(os.path.join(RAIZ, "assets", "print.png"))
    quadros = [cena(i) for i in range(12)]
    quadros[0].save(os.path.join(RAIZ, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=140, loop=0)
    print("print.png e demo.gif gerados (1100x640, 12 quadros)")


if __name__ == "__main__":
    main()

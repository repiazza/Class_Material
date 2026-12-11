#!/usr/bin/env python3
"""Renderiza as mídias 15.32–15.36 e valida os exemplos em C89."""
import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw
from renderizar_pacote_01 import BG, CYAN, GREEN, INK, LINE, MUTED, SIZE, VIOLET, font, save_gif
from renderizar_pacote_03 import FunctionSlide, LEFT, RIGHT, SUM, main_code

MEDIA = (
    ("Escopo de bloco e de arquivo", "escopo_bloco_arquivo.png"),
    ("Variáveis locais em funções diferentes", "locais_independentes.gif"),
    ("Blocos aninhados", "blocos_aninhados.gif"),
    ("Sombreamento de identificadores", "sombreamento.gif"),
    ("Escopos especiais", "escopos_especiais.png"),
)
FILE_SCOPE = [
    "static int iTotal = 10;", "",
    "int iAumentar(void)", "{", "  int iParcela = 2;",
    "  return iTotal + iParcela;", "}", "",
    "int iLer(void)", "{", "  return iTotal;", "}",
]
LOCALS = [
    "int iPrimeira(void)", "{", "  int iValor = 10;", "  return iValor;", "}", "",
    "int iSegunda(void)", "{", "  int iValor = 20;", "  return iValor;", "}", "",
    *main_code("  int iPrimeiro;", "  int iSegundo;",
               "  iPrimeiro = iPrimeira();", "  iSegundo = iSegunda();",
               r'  printf("%d %d\n", iPrimeiro, iSegundo);'),
]
NESTED = main_code("  int iA = 10;", "  {", "    int iB = 20;",
                   r'    printf("%d %d\n", iA, iB);', "  }", r'  printf("%d\n", iA);')
SHADOW = main_code("  int iValor = 10;", r'  printf("%d\n", iValor);',
                   "  {", "    int iValor = 20;", r'    printf("%d\n", iValor);',
                   "  }", r'  printf("%d\n", iValor);')
PROTOTYPE = "int iSomar(int iA, int iB);"
LABEL = ["int iExemplo(void)", "{", "  goto fim;", "  {", "fim:", "    return 1;", "  }", "}"]


class ScopeSlide(FunctionSlide):
    def __init__(self, number):
        self.image = Image.new("RGB", SIZE, BG)
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, 1919, 7), fill=CYAN)
        self.text(72, 49, f"15.{number:02d}  /  FUNDAMENTOS DE C", 25, CYAN, "bold")
        self.text(72, 98, MEDIA[number - 32][0], 61, INK, "bold")
        self.rule(72, 1776, 175)

    def bracket(self, x, start, end, color, *, tick=13):
        self.draw.line((x + tick, start, x, start, x, end, x + tick, end), fill=color, width=4)

    def scope_start(self, x, y, line, token, size, color):
        edge = x + round(font("mono", size).getlength(line[:line.index(token) + len(token)]))
        self.draw.line((edge, y - 10, edge, y + 39), fill=color, width=3)

    def output(self, lines):
        self.card((1042, 756, 1810, 903), GREEN if lines else LINE)
        self.text(1064, 774, "TERMINAL  /  SAÍDA DE printf", 23, MUTED, "bold")
        for index, value in enumerate(lines or ("│",)):
            self.text(1064, 808 + index * 28, value, 26, GREEN if lines else MUTED, "mono")


def file_scope():
    s = ScopeSlide(32)
    s.panel(LEFT, "Duas funções no mesmo arquivo")
    s.panel(RIGHT, "Regiões de visibilidade")
    x, y, step, size = 174, 325, 42, 32
    s.bracket(105, y + 14, 861, CYAN)
    s.bracket(132, y + 4 * step + 13, y + 6 * step + 28, VIOLET)
    s.code(x, y, FILE_SCOPE, size=size, step=step, right=943)
    s.scope_start(x, y, FILE_SCOPE[0], "iTotal", size, CYAN)
    s.scope_start(x, y + 4 * step, FILE_SCOPE[4], "iParcela", size, VIOLET)
    s.text(176, 833, "Fim do arquivo do exemplo", 26, MUTED)
    s.slot((1042, 328, 1810, 479), "FAIXA EXTERNA  /  ESCOPO DE ARQUIVO", "iTotal", CYAN)
    s.note(1042, 513, ["Começa logo após o declarador e segue", "até o fim da unidade de tradução.", "As duas funções podem usar iTotal."], size=28, step=40)
    s.slot((1042, 655, 1810, 804), "FAIXA INTERNA  /  ESCOPO DE BLOCO", "iParcela", VIOLET)
    s.note(1042, 836, ["Começa após o declarador e acaba no } de iAumentar."], size=27)
    s.footer("ESCOPO E LINKAGE", "Escopo e ligação são propriedades distintas. Aqui, iTotal tem escopo de arquivo e ligação interna.")
    return s.image


def independent(out):
    result = tuple(out["15.33"][0].split())
    states = (
        (2, "iPrimeira está ativa. Seu iValor vale 10.", "10", "—", ()),
        (16, "iPrimeira retornou 10 a main. Seu iValor saiu de cena.", "—", "—", ()),
        (8, "iSegunda está ativa. Seu próprio iValor vale 20.", "—", "20", ()),
        (17, "iSegunda devolve 20. O controle volta a main.", "—", "—", ()),
        (18, "main imprime os valores que recebeu.", "—", "—", (" ".join(result),)),
    )
    frames = []
    for i, (line, note, first, second, terminal) in enumerate(states):
        s = ScopeSlide(33)
        s.panel(LEFT, "Trechos em C89")
        top = 323 + line * 27
        s.draw.rounded_rectangle((101, top - 4, 938, top + 23), 5, fill="#244663")
        s.draw.rectangle((101, top - 4, 105, top + 23), fill=CYAN)
        s.code(113, 323, LOCALS, size=24, step=27, right=938)
        s.panel(RIGHT, "Dois objetos locais homônimos")
        for x, name, value, color in ((1042, "iPrimeira", first, CYAN), (1448, "iSegunda", second, VIOLET)):
            s.slot((x, 361, x + 362, 504), name + "  /  iValor", value, color if value != "—" else LINE)
            s.text(x, 537, "Nome visível aqui" if value != "—" else "Fora deste contexto", 25, MUTED)
        if i:
            s.slot((1042, 598, 1810, 707), "RETORNOS JÁ RECEBIDOS EM main",
                   "   /   ".join(result[:1 if i < 3 else 2]), GREEN, size=31)
        s.note(1042, 717, [note], size=25)
        s.output(terminal)
        s.footer("IDENTIDADE", "Novo ciclo. As caixas representam objetos conceituais de funções diferentes." if i == 0 else
                 "Cada declaração pertence ao seu bloco. As caixas não indicam endereços de memória.")
        frames.append(s.image)
    return frames, [3600, 4000, 3700, 3700, 4400]


def block_code(s, lines, active, *, inner, shadow):
    s.panel(LEFT, "Trecho em C89  /  contornos dos blocos")
    x, y, step, size = 177, 329, 50, 32
    inner_open, inner_close = (4, 7) if shadow else (3, 6)
    s.bracket(104, y + step, y + (len(lines) - 1) * step + 31, CYAN)
    s.bracket(136, y + inner_open * step, y + inner_close * step + 31, VIOLET if inner else MUTED)
    s.code(x, y, lines, size=size, step=step, highlight=active, right=940)


def blocks(out, shadow):
    number = 35 if shadow else 34
    if shadow:
        lines = SHADOW
        cases = (
            (3, "iValor resolve para a declaração externa.", "Visível", "Fora do bloco", 1),
            (5, "A declaração interna introduz outro iValor.", "Oculto", "Visível", 1),
            (6, "Aqui, printf lê o valor do objeto interno.", "Oculto", "Visível", 2),
            (7, "Ao sair do bloco, o nome externo volta a ser visível.", "Visível", "Fora do bloco", 2),
            (8, "printf lê o objeto externo, que conservou 10.", "Visível", "Fora do bloco", 3),
        )
    else:
        lines = NESTED
        cases = (
            (2, "A declaração externa torna iA visível.", "Visível", "Fora do bloco", 0),
            (3, "Entramos no bloco interno, antes de declarar iB.", "Visível", "Ainda não declarado", 0),
            (5, "Após a declaração de iB, ambos os nomes são visíveis.", "Visível", "Visível", 1),
            (6, "O bloco interno acaba aqui. iA continua visível.", "Visível", "Fora do bloco", 1),
            (7, "Neste ponto, somente iA pode ser usado.", "Visível", "Fora do bloco", 2),
        )
    frames = []
    for i, (active, note, outer, inner, lines_printed) in enumerate(cases):
        s = ScopeSlide(number)
        block_code(s, lines, active, inner=i in (1, 2), shadow=shadow)
        s.panel(RIGHT, "Resolução de iValor neste ponto" if shadow else "Nomes disponíveis neste ponto")
        declarations = ("Bloco externo  /  iValor", "Bloco interno  /  iValor") if shadow else (
            "Bloco externo  /  iA", "Bloco interno  /  iB",
        )
        for x, name, status, value, color in (
            (1042, declarations[0], outer, "10", CYAN),
            (1448, declarations[1], inner, "20" if inner == "Visível" else "—", VIOLET),
        ):
            s.slot((x, 359, x + 364, 505), name, value, color if status == "Visível" else LINE)
            s.text(x, 536, status, 28, color if status == "Visível" else MUTED, "bold")
        if shadow and outer == "Oculto":
            s.text(1042, 583, "Objeto preservado", 25, MUTED)
        s.note(1042, 684, [note], size=26)
        s.output(out[f"15.{number}"][:lines_printed])
        if i == 0:
            reminder = "Novo ciclo. A execução começa no bloco externo."
        elif shadow:
            reminder = "O nome interno oculta a declaração externa. O valor do objeto externo permanece 10."
        else:
            reminder = "Os contornos indicam regiões do código. A visibilidade de iB termina no } interno."
        s.footer("SOMBREAMENTO" if shadow else "ESCOPO", reminder)
        frames.append(s.image)
    return frames, [3500, 3900, 4000, 3700, 4500]


def special(out):
    s = ScopeSlide(36)
    s.panel(LEFT, "Protótipo  /  parâmetros declarados")
    s.panel(RIGHT, "Rótulo  /  escopo de função")
    x, y, size = 117, 412, 38
    s.code(x, y, [PROTOTYPE], size=size, right=940)
    mono = font("mono", size)
    end = x + round(mono.getlength(PROTOTYPE[:-1]))
    for name, dy, color in (("iA", 0, CYAN), ("iB", 53, VIOLET)):
        start = x + round(mono.getlength(PROTOTYPE[:PROTOTYPE.index(name) + len(name)]))
        s.draw.line((start, y + 42, start, y + 94 + dy, end, y + 94 + dy), fill=color, width=4)
        s.text(119, y + 81 + dy, name, 28, color, "mono")
    s.draw.line((end, y - 12, end, y + 158), fill=MUTED, width=3)
    s.text(120, 632, "Fim do declarador: as duas faixas terminam.", 29, INK)
    s.note(120, 731, ["Os nomes iA e iB valem somente no protótipo.", "O protótipo informa os tipos da interface."], size=28)
    y, step = 338, 48
    s.bracket(1042, y + 42, y + 7 * step + 30, CYAN)
    s.bracket(1072, y + 3 * step + 1, y + 6 * step + 27, VIOLET)
    s.code(1110, y, LABEL, size=33, step=step, right=1809)
    s.arrow(1625, y + 2 * step + 14, 1625, y + 4 * step + 14, CYAN)
    s.text(1649, y + 3 * step - 3, "salto", 25, CYAN, "bold")
    s.note(1042, 758, ["goto pode usar fim em toda a função.", "O bloco interno não limita o escopo do rótulo.",
                        f"Neste exemplo, o salto leva a return {out['15.36 rótulo'][0]}."], size=27, step=40)
    s.footer("RÓTULO", "fim identifica um destino de salto nesta função. O trecho serve para ilustrar seu escopo.")
    return s.image


def compile_examples():
    cases = (
        ("15.32", [*FILE_SCOPE, *main_code(r'  printf("%d %d\n", iAumentar(), iLer());')], "12 10\n"),
        ("15.33", LOCALS, "10 20\n"),
        ("15.34", NESTED, "10 20\n10\n"),
        ("15.35", SHADOW, "10\n20\n10\n"),
        ("15.36 protótipo", [PROTOTYPE, *SUM, *main_code(r'  printf("%d\n", iSomar(2, 3));')], "5\n"),
        ("15.36 rótulo", [*LABEL, *main_code(r'  printf("%d\n", iExemplo());')], "1\n"),
    )
    out = {}
    env = {**os.environ, "LC_ALL": "C"}
    with TemporaryDirectory() as temp:
        directory = Path(temp)
        path = directory / "exemplo.c"
        gcc = ["gcc", "-std=c89", "-pedantic-errors", "-Wall", "-Wextra", "-Werror"]
        for case, lines, expected in cases:
            path.write_text("\n".join(["#include <stdio.h>", "", *lines, ""]), encoding="utf-8")
            subprocess.run([*gcc, "exemplo.c", "-o", "exemplo"], cwd=directory, check=True, timeout=15, env=env)
            run = subprocess.run(["./exemplo"], cwd=directory, capture_output=True, text=True, check=True, timeout=5, env=env)
            if run.stdout != expected or run.stderr:
                raise ValueError(f"{case}: stdout={run.stdout!r}, stderr={run.stderr!r}")
            print(f"{case}: status {run.returncode}, stdout {run.stdout!r}")
            out[case] = run.stdout.splitlines()

        negative = [
            ("15.32", [line.replace("return iTotal;", "return iParcela;") for line in FILE_SCOPE], "iParcela"),
            ("15.34", [line.replace(r'printf("%d\n", iA)', r'printf("%d\n", iB)') for line in NESTED], "iB"),
            ("15.36", [PROTOTYPE, *main_code("  (void)iA;")], "iA"),
        ]
        for case, lines, name in negative:
            path.write_text("\n".join(["#include <stdio.h>", "", *lines, ""]), encoding="utf-8")
            run = subprocess.run([*gcc, "-fsyntax-only", "exemplo.c"], cwd=directory,
                                 capture_output=True, text=True, timeout=15, env=env)
            if run.returncode == 0 or name not in run.stderr or "undeclared" not in run.stderr:
                raise ValueError(f"{case}: diagnóstico de escopo ausente: {run.stderr}")
            print(f"{case}: {name} fora do escopo rejeitado em -fsyntax-only, sem execução")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    out = compile_examples()
    items = (file_scope(), independent(out), blocks(out, False), blocks(out, True), special(out))
    for number, ((_, name), item) in enumerate(zip(MEDIA, items), 32):
        path = args.output / f"15_{number:02d}_{name}"
        if path.suffix == ".gif":
            save_gif(path, *item)
        else:
            item.save(path, compress_level=9)


if __name__ == "__main__":
    main()

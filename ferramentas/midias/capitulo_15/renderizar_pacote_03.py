#!/usr/bin/env python3
"""Renderiza as mídias 15.20–15.31 e valida seus exemplos em C89."""
import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw
from renderizar_pacote_01 import (
    BG, CYAN, GOLD, GREEN, INK, LINE, MUTED, RED, SIZE, VIOLET, Slide, font, save_gif,
)

MEDIA = (
    ("Anatomia de uma função", "anatomia_funcao.png"),
    ("Declaração, protótipo e definição", "declaracao_prototipo_definicao.png"),
    ("Chamada de uma função", "chamada_funcao.gif"),
    ("Encadeamento de chamadas", "encadeamento_chamadas.gif"),
    ("Funções void", "funcoes_void.png"),
    ("Compatibilidade de interfaces", "compatibilidade_interfaces.png"),
    ("Passagem por valor", "passagem_valor.gif"),
    ("Alteração de um parâmetro local", "alteracao_parametro.gif"),
    ("Passagem de endereço por valor", "endereco_por_valor.gif"),
    ("Retorno de valores", "retorno_valores.gif"),
    ("Parâmetros versus argumentos", "parametros_argumentos.png"),
    ("Conversões em chamadas e retornos", "conversoes_chamadas_retornos.png"),
)
SUM = ["int iSomar(int iA, int iB)", "{", "  return iA + iB;", "}"]
DOUBLE = ["int iDobrarSoma(int iA, int iB)", "{", "  return 2 * iSomar(iA, iB);", "}"]
REPEAT = ["int iRepetir(int iNumero)", "{", "  return iNumero;", "}"]
CHANGE = ["void vAlterar(int iNumero)", "{", "  iNumero = 20;", "}"]
INDIRECT = ["void vAlterar(int *piNumero)", "{", "  *piNumero = 20;", "}"]
SHOW = ["void vMostrar(void)", "{", r'  printf("Ola\n");', "  return;", "}"]
GET = ["int iObter(void)", "{", "  return 10;", "}"]
CONVERT = ["int iConverter(double dValor)", "{", "  return dValor;", "}"]
PROTOTYPE = "int iSomar(int, int);"
NO_PROTOTYPE = "int iSomar();"
OUTPUT = r'  printf("%d\n", iResultado);'
OUTPUT_ORIGINAL = r'  printf("%d\n", iValor);'
ASSIGN_SUM = "  iResultado = iSomar(2, 3);"
INITIAL = "  int iValor = 10;"
LEFT = (72, 205, 975, 924)
RIGHT = (1003, 205, 1848, 924)
HALVES = ((72, 205, 944, 924), (976, 205, 1848, 924))


class FunctionSlide(Slide):
    def __init__(self, number):
        self.image = Image.new("RGB", SIZE, BG)
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, 1919, 7), fill=CYAN)
        self.text(72, 49, f"15.{number:02d}  /  FUNDAMENTOS DE C", 25, CYAN, "bold")
        self.text(72, 98, MEDIA[number - 20][0], 61, INK, "bold")
        self.rule(72, 1776, 175)

    def center(self, x, y, value, size=30, color=INK, kind="sans"):
        self.text(x - round(font(kind, size).getlength(value) / 2), y, value, size, color, kind)

    def arrow(self, x1, y1, x2, y2, color):
        if not (x1 == x2 or y1 == y2):
            raise ValueError("A seta deve ser horizontal ou vertical.")
        self.draw.line((x1, y1, x2, y2), fill=color, width=4)
        if y1 == y2:
            offset = -14 if x2 > x1 else 14
            head = ((x2 + offset, y2 - 8), (x2 + offset, y2 + 8))
        else:
            offset = -14 if y2 > y1 else 14
            head = ((x2 - 8, y2 + offset), (x2 + 8, y2 + offset))
        self.draw.polygon(((x2, y2), *head), fill=color)

    def slot(self, box, label, value, color=LINE, *, size=47):
        x, y, r, _ = box
        if max(font("mono", size).getlength(value), font("bold", 23).getlength(label)) > r - x - 44:
            raise ValueError(f"Texto excede a caixa: {label!r} / {value!r}")
        self.card(box, color)
        self.text(x + 22, y + 19, label, 23, MUTED, "bold")
        self.text(x + 22, y + 61, value, size, color if color != LINE else INK, "mono")

    def terminal(self, output):
        self.slot((1040, 782, 1810, 896), "TERMINAL  /  SAÍDA DE printf",
                  str(output) if output is not None else "│", GREEN if output is not None else LINE, size=34)

    def code_panel(self, functions, active, *, step=36, size=30):
        self.panel(LEFT, "Trechos em C89")
        lines = []
        target = None
        for index, function in enumerate(functions):
            if active is not None and active[0] == index:
                target = len(lines) + active[1]
            lines.extend(function)
            if index + 1 < len(functions):
                lines.append("")
        self.code(126, 322, lines, size=size, step=step, highlight=target, right=938)


def main_code(*body):
    return ["int main(void)", "{", *body, "  return 0;", "}"]


def anatomy():
    s = FunctionSlide(20)
    s.panel((72, 205, 1848, 924), "Definição de iSomar")
    x, y, size = 158, 495, 56
    parts = (
        (0, 3, "Tipo de retorno", CYAN),
        (4, 10, "Nome da função", VIOLET),
        (10, len(SUM[0]), "Parâmetros", GOLD),
    )
    mono = font("mono", size)
    for index, (left, right, label, color) in enumerate(parts, 1):
        start = x + round(mono.getlength(SUM[0][:left]))
        end = x + round(mono.getlength(SUM[0][:right]))
        s.text(start, y, SUM[0][left:right], size, color, "mono")
        s.draw.line((start, y + 65, end, y + 65), fill=color, width=4)
        s.center((start + end) // 2, y + 80, str(index), 21, color, "bold")
    for start, label, text, color in [
        (158, "1  Tipo de retorno", "int", CYAN),
        (542, "2  Nome da função", "iSomar", VIOLET),
        (1000, "3  Parâmetros", "int iA, int iB", GOLD),
    ]:
        s.text(start, 333, label, 33, color, "bold")
        s.text(start, 392, text, 34, INK, "mono")
    s.card((129, 611, 1360, 868), CYAN)
    s.code(160, 640, SUM[1:], size=43, step=68)
    s.text(1110, 649, "Corpo", 39, CYAN, "bold")
    s.text(1490, 491, "Interface", 36, MUTED, "bold")
    s.footer("RETORNO", "O tipo int descreve a interface. O valor retornado vem da expressão iA + iB.")
    return s.image


def declarations():
    s = FunctionSlide(21)
    s.panel((72, 205, 1848, 924), "Declarações de iSomar em C89")
    s.card((103, 345, 637, 855))
    s.text(133, 380, "Sem protótipo", 34, MUTED, "bold")
    s.code(133, 470, [NO_PROTOTYPE], size=33, right=604)
    s.note(133, 573, ["A lista vazia nesta", "declaração não informa", "número ou tipos de", "parâmetros."], size=30)
    s.card((665, 316, 1814, 885), CYAN)
    s.text(698, 347, "Com protótipo", 35, CYAN, "bold")
    s.card((700, 427, 1186, 843), LINE)
    s.text(727, 459, "Só declaração", 29, MUTED, "bold")
    s.code(727, 541, [PROTOTYPE], size=30, right=1158)
    s.note(727, 633, ["Informa os tipos dos", "parâmetros e o retorno."], size=27)
    s.card((1217, 427, 1779, 843), VIOLET)
    s.text(1243, 459, "Definição tipada", 29, VIOLET, "bold")
    s.code(1243, 531, SUM, size=30, step=48, right=1753)
    s.note(1243, 754, ["Fornece protótipo e corpo."], size=26)
    s.footer("RELAÇÃO", "Toda definição também declara a função. Uma declaração pode aparecer sem o corpo.")
    return s.image


def call_lanes(s, names, active, levels, link):
    """Diagrama conceitual. Uma única faixa assinala a função ativa."""
    width = 730 // len(names)
    centers = []
    for index, name in enumerate(names):
        x = 1037 + index * (width + 15)
        centers.append(x + width // 2)
        s.card((x, 343, x + width, 471), CYAN if index == active else LINE)
        s.center(centers[-1], 366, name, 25, INK, "mono")
        s.center(centers[-1], 417, levels[index], 23, CYAN if index == active else MUTED, "bold")
        s.draw.line((centers[-1], 476, centers[-1], 603), fill=LINE, width=3)
    if link:
        source, target, label, color = link
        s.arrow(centers[source], 603, centers[target], 603, color)
        s.center((centers[source] + centers[target]) // 2, 550, label, 25, color, "bold")


def calls(out, nested):
    number = 23 if nested else 22
    start = (0, 3, "main está prestes a fazer a chamada.", None, None)
    main = main_code("  int iResultado;",
                     "  iResultado = iDobrarSoma(2, 3);" if nested else ASSIGN_SUM, OUTPUT)
    result = out[f"15.{number}"][0]
    if nested:
        functions = (main, DOUBLE, SUM)
        names = ("main", "iDobrarSoma", "iSomar")
        frames = [
            start,
            (1, 0, "iDobrarSoma recebe iA = 2 e iB = 3.", (0, 1, "chama", VIOLET), None),
            (2, 0, "O controle entra em iSomar com iA = 2 e iB = 3.", (1, 2, "chama", VIOLET), None),
            (1, 2, "Com o retorno 5, iDobrarSoma calcula 2 × 5.", (2, 1, "retorno 5", GREEN), None),
            (0, 3, "iDobrarSoma devolve 10 a main.", (1, 0, "retorno 10", GREEN), None),
            (0, 4, "printf imprime o valor recebido.", None, result),
        ]
    else:
        functions = (main, SUM)
        names = ("main", "iSomar")
        frames = [
            start,
            (1, 0, "A chamada transfere o controle a iSomar.", (0, 1, "chamada com 2 e 3", VIOLET), None),
            (1, 2, "Dentro de iSomar, 2 + 3 produz 5.", None, None),
            (0, 3, "O valor 5 volta ao ponto de chamada em main.", (1, 0, "retorno 5", GREEN), None),
            (0, 4, "Agora printf escreve 5 no terminal.", None, result),
        ]
    images = []
    for i, (active, line, description, link, output) in enumerate(frames):
        s = FunctionSlide(number)
        s.code_panel(functions[::-1], (len(functions) - 1 - active, line), step=34 if nested else 42, size=28 if nested else 32)
        s.panel(RIGHT, "Controle entre funções")
        levels = tuple("Ativa" if j == active else "Aguarda" if j < active else "Inativa" for j in range(len(names)))
        call_lanes(s, names, active, levels, link)
        s.note(1039, 666, [description], size=28)
        s.terminal(output)
        s.footer("FLUXO", "Novo ciclo: main começa com o terminal vazio." if i == 0
                 else "As faixas indicam controle e espera no modelo. A impressão aparece no terminal.")
        images.append(s.image)
    return images, [3400] + [3500] * (len(images) - 2) + [4100]


def void_functions(out):
    s = FunctionSlide(24)
    for (x, y, r, bottom), title, lines, label, value, note in zip(
        HALVES, ("Sem valor de retorno", "Com valor de retorno"), (SHOW, GET),
        ("EFEITO DE vMostrar()", "VALOR DE iObter()"), (out["15.24"][0], out["15.24"][1]),
        ("return; encerra vMostrar sem devolver valor.", "return 10; entrega um int ao chamador."),
    ):
        s.panel((x, y, r, bottom), title)
        s.code(x + 44, 335, lines, size=37, step=61, right=r - 42)
        s.slot((x + 40, 685, r - 40, 821), label, value, GREEN)
        s.text(x + 40, 854, note, 27, MUTED)
    s.footer("DUAS POSIÇÕES", "void antes do nome indica ausência de valor de retorno. void entre parênteses indica ausência de parâmetros.")
    return s.image


def compatibility(out):
    s = FunctionSlide(25)
    s.panel((72, 205, 1848, 924), "Interface declarada e chamadas")
    s.code(112, 321, [PROTOTYPE], size=41)
    for x, label in ((112, "Chamada"), (652, "Classificação"), (1090, "Motivo e resultado")):
        s.text(x, 425, label, 28, MUTED, "bold")
    rows = (
        ("iSomar(2, 3)", "Válida", f"Dois int. Retorno: {out['15.25'][0]}.", GREEN),
        ("iSomar(2)", "Inválida", "Falta o segundo argumento.", RED),
        ("iSomar(2, 3, 4)", "Inválida", "Há um terceiro argumento a mais.", RED),
        ("iSomar(2.5, 3)", "Válida com conversão", f"2.5 passa a 2 (int). Retorno: {out['15.25'][1]}.", CYAN),
    )
    for i, (code, badge, explanation, color) in enumerate(rows):
        y = 502 + 97 * i
        s.card((105, y - 12, 1815, y + 61))
        s.code(119, y, [code], size=35)
        s.text(652, y + 3, badge, 30, color, "bold")
        s.text(1090, y + 3, explanation, 30)
    s.footer("C89", "A quantidade deve corresponder ao protótipo. Os casos inválidos foram verificados sem execução.")
    return s.image


def transfer(out, number):
    if number == 26:
        function = REPEAT
        main = main_code(INITIAL, "  int iResultado;", "  iResultado = iRepetir(iValor);", OUTPUT)
        parameter, callee = "iNumero", "iRepetir"
        stages = [
            (0, 2, "O chamador já tem seu próprio objeto.", None),
            (0, 4, "O argumento iValor fornece seu valor, 10.", None),
            (1, 0, "Uma cópia inicializa o parâmetro iNumero.", "cópia de 10"),
            (1, 2, "return iNumero seleciona 10 para devolver.", None),
            (0, 4, "main recebe 10. O parâmetro deixa de existir.", None),
        ]
    elif number == 27:
        function = CHANGE
        main = main_code(INITIAL, "  vAlterar(iValor);", OUTPUT_ORIGINAL)
        parameter, callee = "iNumero", "vAlterar"
        stages = [
            (0, 2, "O objeto iValor começa com 10.", None),
            (1, 0, "O parâmetro recebe a cópia 10.", "cópia de 10"),
            (1, 2, "A atribuição muda apenas o parâmetro para 20.", None),
            (0, 3, "A chamada termina. O parâmetro sai de cena.", None),
            (0, 4, "printf lê iValor, que manteve o valor 10.", None),
        ]
    else:
        function = INDIRECT
        main = main_code(INITIAL, "  vAlterar(&iValor);", OUTPUT_ORIGINAL)
        parameter, callee = "piNumero", "vAlterar"
        stages = [
            (0, 2, "main possui o objeto iValor com valor 10.", None),
            (1, 0, "O valor de &iValor é copiado para piNumero.", "cópia de endereço"),
            (1, 2, "*piNumero designa o objeto iValor de main.", "referência abstrata"),
            (1, 2, "A escrita indireta muda o objeto iValor para 20.", "referência abstrata"),
            (0, 3, "A função retorna. iValor mantém o novo valor.", None),
            (0, 4, "printf lê o mesmo objeto e imprime 20.", None),
        ]

    frames = []
    for i, (active, line, description, link) in enumerate(stages):
        s = FunctionSlide(number)
        s.code_panel((function, main), (1 - active, line), step=41, size=31)
        s.panel(RIGHT, "Modelo dos objetos e da passagem de valor")
        caller = out["15.28"][0] if number == 28 and i >= 3 else "10"
        if active == 1:
            pval = "&iValor" if number == 28 else "20" if (number == 27 and i == 2) else "10"
        else:
            pval = "—"
        s.slot((1042, 361, 1388, 502), "main  /  iValor", caller, CYAN)
        s.slot((1453, 361, 1810, 502), f"{callee}  /  {parameter}", pval, VIOLET if active == 1 else LINE)
        if link:
            refers = link.startswith("referência")
            source, target = (1630, 1215) if refers else (1215, 1630)
            color = GOLD if refers else VIOLET
            y = 585
            s.draw.line((source, 505, source, y, target, y), fill=color, width=4)
            s.arrow(target, y, target, 508, color)
            s.center(1422, 617, link, 24, color, "bold")
        elif active == 0:
            s.text(1454, 542, "Parâmetro ausente", 25, MUTED)
        s.note(1042, 692, [description], size=27)
        if number == 26:
            labels = {3: "RETORNO  /  VALOR A DEVOLVER", 4: "RETORNO  /  VALOR RECEBIDO POR main"}
            s.slot((1040, 782, 1810, 896), labels.get(i, "RETORNO  /  AINDA PENDENTE"),
                   out["15.26"][0] if i >= 3 else "—", GREEN if i >= 3 else LINE, size=34)
        else:
            s.terminal(out[f"15.{number}"][0] if i == len(stages) - 1 else None)
        s.footer("PASSAGEM POR VALOR",
                 "Novo ciclo: iValor começa em 10." if i == 0 else
                 "C copia o valor do argumento. Aqui esse valor é um endereço." if number == 28 else
                 "O parâmetro e a variável do chamador são objetos distintos.")
        frames.append(s.image)
    return frames, [3400] + [3800] * (len(frames) - 2) + [4300]


def returns(out):
    result = out["15.29"][0]
    frames = []
    stages = (
        ((0, 3), "Chamada", "iSomar(2, 3)", "A chamada ainda precisa produzir o valor."),
        ((1, 2), "Cálculo", "2 + 3 = 5", "A expressão de retorno produz 5 em iSomar."),
        ((0, 3), "Retorno", f"valor {result}", "O valor chega à expressão de chamada."),
        ((0, 3), "Atribuição", f"iResultado = {result}", "O valor recebido é gravado em iResultado."),
        ((0, 4), "Impressão", f"printf → {result}", "printf lê iResultado e o escreve no terminal."),
    )
    main = main_code("  int iResultado;", ASSIGN_SUM, OUTPUT)
    for i, (active, label, value, note) in enumerate(stages):
        s = FunctionSlide(29)
        s.code_panel((SUM, main), (1 - active[0], active[1]), step=42, size=32)
        s.panel(RIGHT, "Do valor calculado ao destino")
        for j, (_, name, detail, _) in enumerate(stages[:4]):
            x = 1044 + (j % 2) * 388
            y = 331 + (j // 2) * 151
            s.slot((x, y, x + 362, y + 124), name, detail if j <= i else "—",
                   GREEN if j == i else LINE, size=31)
        s.text(1044, 654, label, 35, CYAN, "bold")
        s.note(1044, 716, [note], size=27)
        s.terminal(result if i == 4 else None)
        s.footer("VALOR RETORNADO", "Novo ciclo: iResultado ainda não recebeu valor." if i == 0
                 else "O retorno entrega um valor. A atribuição escreve em um objeto do chamador.")
        frames.append(s.image)
    return frames, [3300, 3600, 3800, 3800, 4200]


def arguments():
    s = FunctionSlide(30)
    s.panel((72, 205, 1848, 924), "Correspondência por posição")
    s.text(115, 349, "Chamada", 33, VIOLET, "bold")
    s.code(344, 344, ["iSomar("], size=41)
    s.text(115, 704, "Definição", 33, CYAN, "bold")
    s.code(344, 699, ["int iSomar("], size=41)
    for index, (argument, parameter, value) in enumerate((("iValor", "int iA", "2"), ("3", "int iB", "3"))):
        x = 649 + 532 * index
        s.slot((x, 321, x + 469, 455), f"ARGUMENTO {index+1}", argument, VIOLET, size=42)
        s.slot((x, 676, x + 469, 810), f"PARÂMETRO {index+1}", parameter, CYAN, size=42)
        center = x + 234
        s.arrow(center, 463, center, 659, GREEN)
        s.card((center - 105, 518, center + 105, 591), GREEN)
        s.center(center, 541, "valor " + value, 30, GREEN, "mono")
    s.code(1128, 344, [","], size=41)
    s.code(1665, 344, [")"], size=41)
    s.code(1128, 699, [","], size=41)
    s.code(1665, 699, [")"], size=41)
    s.note(115, 842, ["Antes da chamada: iValor = 2."], size=30)
    s.code(976, 843, ["{ return iA + iB; }"], size=30)
    s.footer("TERMOS", "Argumento é uma expressão da chamada. Parâmetro é declarado na interface da função.")
    return s.image


def conversions(out):
    s = FunctionSlide(31)
    s.panel((72, 205, 1848, 924), "Conversões nas fronteiras da função")
    s.code(115, 319, [" ".join(part.strip() for part in CONVERT)], size=36)
    columns = (119, 711, 1303)
    for i, (arg, param, result) in enumerate(zip(("7", "3.75"), ("7.0", "3.75"), out["15.31"])):
        y = 449 + i * 214
        s.slot((columns[0], y, 600, y + 138), f"ARGUMENTO  /  iConverter({arg})",
               f"{arg}  ·  {'int' if i == 0 else 'double'}", VIOLET, size=36)
        s.slot((columns[1], y, 1192, y + 138), "PARÂMETRO  /  dValor",
               param + "  ·  double", CYAN, size=36)
        s.slot((columns[2], y, 1784, y + 138), "RETORNO  /  VALOR",
               result + "  ·  int", GREEN, size=36)
        s.arrow(612, y + 66, 698, y + 66, CYAN)
        s.arrow(1204, y + 66, 1290, y + 66, GREEN)
    s.note(119, 839, ["Na chamada, 7 é convertido para double. No retorno, a expressão é convertida para int."], size=29)
    s.footer("FAIXA REPRESENTÁVEL", "Ao converter de double para int, a parte fracionária é descartada em direção a zero.")
    return s.image


def compile_examples():
    def println(expr):
        return f'  printf("%d\\n", {expr});'

    cases = (
        ("15.20", SUM, [println("iSomar(2, 3)")], "5\n"),
        ("15.21 protótipo", [PROTOTYPE, *SUM], [println("iSomar(2, 3)")], "5\n"),
        ("15.21 sem protótipo", [NO_PROTOTYPE, *SUM], [println("iSomar(2, 3)")], "5\n"),
        ("15.22", SUM, ["  int iResultado;", ASSIGN_SUM, OUTPUT], "5\n"),
        ("15.23", SUM + DOUBLE, ["  int iResultado;", "  iResultado = iDobrarSoma(2, 3);", OUTPUT], "10\n"),
        ("15.24", SHOW + GET, ["  vMostrar();", println("iObter()")], "Ola\n10\n"),
        ("15.25", [PROTOTYPE, *SUM], [println("iSomar(2, 3)"), println("iSomar(2.5, 3)")], "5\n5\n"),
        ("15.26", REPEAT, [INITIAL, "  int iResultado;", "  iResultado = iRepetir(iValor);", OUTPUT], "10\n"),
        ("15.27", CHANGE, [INITIAL, "  vAlterar(iValor);", OUTPUT_ORIGINAL], "10\n"),
        ("15.27 rastreado", CHANGE, [INITIAL, "  vAlterar(iValor);", OUTPUT_ORIGINAL], "10\n"),
        ("15.28", INDIRECT, [INITIAL, "  vAlterar(&iValor);", OUTPUT_ORIGINAL], "20\n"),
        ("15.29", SUM, ["  int iResultado;", ASSIGN_SUM, OUTPUT], "5\n"),
        ("15.30", SUM, ["  int iValor = 2;", println("iSomar(iValor, 3)")], "5\n"),
        ("15.31", CONVERT, [println("iConverter(7)"), println("iConverter(3.75)")], "7\n3\n"),
    )
    out = {}
    with TemporaryDirectory() as temp:
        directory = Path(temp)
        path = directory / "exemplo.c"
        compiler = ["gcc", "-std=c89", "-Wall", "-Wextra", "-pedantic-errors", "-Werror"]
        for case, definitions, body, expected in cases:
            source = ["#include <stdio.h>", "", *definitions, "", *main_code(*body)]
            path.write_text("\n".join(source) + "\n", encoding="utf-8")
            # Ler após atribuir no teste evita aviso de parâmetro apenas escrito.
            if case == "15.27 rastreado":
                instrumented = [*CHANGE[:3], "  if (iNumero != 20) abort();", CHANGE[3]]
                path.write_text("\n".join(["#include <stdio.h>", "#include <stdlib.h>",
                                           *instrumented, *main_code(*body)]) + "\n", encoding="utf-8")
            flags = ["-Wno-unused-but-set-parameter"] if case == "15.27" else []
            subprocess.run([*compiler, *flags, "exemplo.c", "-o", "exemplo"], cwd=directory, check=True, timeout=15)
            run = subprocess.run(["./exemplo"], cwd=directory, capture_output=True, text=True,
                                 check=True, timeout=5, env={**os.environ, "LC_ALL": "C"})
            if run.stdout != expected or run.stderr:
                raise ValueError(f"{case}: stdout={run.stdout!r}, stderr={run.stderr!r}")
            print(f"{case}: status {run.returncode}, stdout {run.stdout!r}")
            out[case] = run.stdout.splitlines()
        for call in ("iSomar(2)", "iSomar(2, 3, 4)"):
            path.write_text("\n".join([PROTOTYPE, *main_code(f"  (void){call};")]) + "\n", encoding="utf-8")
            result = subprocess.run([*compiler, "-fsyntax-only", "exemplo.c"], cwd=directory,
                                    capture_output=True, text=True, timeout=15, env={**os.environ, "LC_ALL": "C"})
            expected = "too few arguments" if call == "iSomar(2)" else "too many arguments"
            if result.returncode == 0 or expected not in result.stderr:
                raise ValueError(f"{call}: diagnóstico de aridade ausente: {result.stderr}")
            print(f"15.25 {call}: diagnóstico de aridade confirmado, sem execução")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    out = compile_examples()
    artifacts = (
        anatomy(), declarations(), calls(out, False), calls(out, True), void_functions(out),
        compatibility(out), transfer(out, 26), transfer(out, 27), transfer(out, 28),
        returns(out), arguments(), conversions(out),
    )
    for number, ((_, name), artifact) in enumerate(zip(MEDIA, artifacts), 20):
        path = args.output / f"15_{number:02d}_{name}"
        if path.suffix == ".gif":
            save_gif(path, *artifact)
        else:
            artifact.save(path, compress_level=9)


if __name__ == "__main__":
    main()

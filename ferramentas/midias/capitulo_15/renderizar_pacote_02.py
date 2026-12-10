#!/usr/bin/env python3
"""Valida exemplos C89 e renderiza os originais 15.11–15.19."""
import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

from renderizar_pacote_01 import (
    BG, CYAN, GOLD, GREEN, INK, LEFT, LINE, MUTED, RED, RIGHT, SIZE, VIOLET,
    Slide, font, save_gif,
)

MEDIA = (
    ("Operadores aritméticos", "operadores_aritmeticos.png"),
    ("Divisão inteira e divisão real", "divisao_inteira_real.gif"),
    ("Atribuições compostas", "atribuicoes_compostas.gif"),
    ("Pré e pós-incremento", "pre_pos_incremento.gif"),
    ("Precedência de operadores", "precedencia.png"),
    ("Associatividade", "associatividade.png"),
    ("Avaliação de curto-circuito", "curto_circuito.gif"),
    ("Precedência versus ordem de avaliação", "ordem_avaliacao.png"),
    ("Efeitos colaterais e sequence points", "efeitos_colaterais.png"),
)
HALVES = ((72, 210, 943, 926), (977, 210, 1848, 926))
ARITH = ("7 + 3", "7 - 3", "7 * 3", "7 / 3", "7 % 3")
DIVISION = ("5 / 2", "5.0 / 2", "(double)5 / 2", "(double)(5 / 2)")
UPDATES = ("+= 3", "-= 2", "*= 2", "/= 4", "%= 3")
INCREMENTS = ("++iValor", "iValor++")
LOGIC = ("iValor != 0 && 10/iValor > 1", "iValor == 0 || 10/iValor > 1")
PRECEDENCE = ("2 + 3 * 4", "(2 + 3) * 4")
FUNCTIONS = "f() + g() * h()"
VALID = "iValor++;"


class ExpressionSlide(Slide):
    def __init__(self, number):
        self.image = Image.new("RGB", SIZE, BG)
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, 1919, 7), fill=CYAN)
        self.text(72, 49, f"15.{number:02d}  /  FUNDAMENTOS DE C", 25, CYAN, "bold")
        self.text(72, 99, MEDIA[number - 11][0], 63, INK, "bold")
        self.rule(72, 1776, 179)

    def centered(self, x, y, value, size, color=INK, kind="mono"):
        width = round(font(kind, size).getlength(value))
        self.text(x - width // 2, y, value, size, color, kind)

    def value_box(self, x, y, width, title, value, color=GREEN, *, size=48):
        self.card((x, y, x + width, y + 142), color)
        self.text(x + 25, y + 21, title, 24, MUTED, "bold")
        if font("mono", size).getlength(value) > width - 50:
            raise ValueError(f"Valor excede os limites da caixa: {value!r}")
        self.text(x + 25, y + 64, value, size, color, "mono")

    def arrow(self, x, y, end, color=CYAN):
        self.draw.line((x, y, end, y), fill=color, width=3)
        self.draw.polygon(((end, y), (end - 12, y - 7), (end - 12, y + 7)), fill=color)

    def tree(self, x, y, node, spread):
        if isinstance(node, str):
            self.centered(x, y + 11, node, 32)
            return
        operator, left, right = node
        for dx, child in ((-spread, left), (spread, right)):
            self.draw.line((x, y + 49, x + dx, y + 116), fill=LINE, width=4)
            self.tree(x + dx, y + 116, child, spread // 2)
        self.card((x - 33, y, x + 33, y + 51), CYAN)
        self.centered(x, y + 8, operator, 35, CYAN)


def arithmetic(out):
    s = ExpressionSlide(11)
    s.panel(LEFT, "Operandos 7 e 3  /  ambos int")
    s.panel(RIGHT, "Quociente e resto do mesmo cálculo")
    for x, label in ((110, "Expressão"), (371, "Operação"), (746, "Valor · tipo")):
        s.text(x, 327, label, 25, MUTED, "bold")
    for i, (expr, label, result) in enumerate(zip(
        ARITH, ("Adição", "Subtração", "Multiplicação", "Divisão inteira", "Resto"), out["15.11"],
    )):
        y = 396 + 94 * i
        if i >= 3:
            s.card((99, y - 12, 961, y + 66), VIOLET)
        s.text(110, y, expr, 36, CYAN, "mono")
        s.text(371, y + 4, label, 31)
        s.text(746, y, result + " · int", 31, GREEN, "mono")
    s.text(1058, 339, "7 = 3 × 2 + 1", 56, INK, "mono")
    s.value_box(1058, 459, 351, "QUOCIENTE DE 7 / 3", out["15.11"][3], VIOLET)
    s.value_box(1442, 459, 369, "RESTO DE 7 % 3", out["15.11"][4], VIOLET)
    s.note(1058, 677, ["O 3 cabe duas vezes no 7.", "Depois de formar dois grupos de 3, sobra 1."])
    s.footer("EM C89", "O operador % exige operandos inteiros. O divisor deve ser diferente de zero.")
    return s.image


def division(out):
    frames = []
    stages = (
        ("Divisão entre inteiros", ("5 (int) / 2 (int)", "Divisão inteira"), "O quociente inteiro é 2."),
        ("Um operando já é double", ("5.0 (double) / 2 (int)", "2 é convertido em double"), "A divisão é em double."),
        ("Conversão antes da divisão", ("(double)5 produz 5.0", "O outro operando passa a double"), "A divisão preserva a parte fracionária."),
        ("Conversão depois da divisão", ("5 / 2 produz 2 (int)", "(double)2 produz 2.0"), "Converter o quociente não recupera a fração."),
    )
    types = ("int", "double", "double", "double")
    for i in range(5):
        s = ExpressionSlide(12)
        s.panel(LEFT, "Quatro expressões em C89")
        s.panel(RIGHT, "Momento da conversão")
        for j, expr in enumerate(DIVISION):
            y = 373 + j * 126
            s.card((108, y - 19, 952, y + 56), CYAN if i == j else LINE)
            s.text(129, y, expr, 37, CYAN if i == j else INK, "mono")
        if i < 4:
            title, steps, note = stages[i]
            s.text(1057, 334, title, 33, VIOLET, "bold")
            for j, step in enumerate(steps):
                s.text(1057, 426 + j * 76, step, 32)
            s.value_box(1057, 620, 751, "VALOR E TIPO DO RESULTADO",
                        f"{out['15.12'][i]}  ·  {types[i]}")
            s.note(1057, 814, [note], size=28)
        else:
            for j, (result, kind) in enumerate(zip(out["15.12"], types)):
                y = 347 + j * 125
                s.text(1057, y, DIVISION[j], 31, INK, "mono")
                s.text(1057, y + 49, f"{result}  ·  {kind}", 31, GREEN, "mono")
        footer = "Novo ciclo: começamos pela divisão entre dois inteiros." if i == 0 else "O tipo resulta da expressão. O ponto decimal é uma forma de exibir o valor."
        s.footer("DIVISÃO", footer)
        frames.append(s.image)
    return frames, [3400, 3600, 3700, 4000, 4400]


def assignments(out):
    values = out["15.13"]
    frames = []
    lines = ["int iValor = 10;", *(f"iValor {op};" for op in UPDATES)]
    for step, value in enumerate(values):
        s = ExpressionSlide(13)
        s.panel(LEFT, "Trecho de um mesmo bloco")
        s.panel(RIGHT, "O mesmo objeto ao longo das instruções")
        s.code(133, 349, lines, step=77, highlight=step, right=947)
        s.value_box(1056, 328, 754, "iValor  /  int", value)
        if step:
            operator, operand = UPDATES[step - 1].split()
            s.text(1058, 521, f"{values[step-1]} {operator[0]} {operand}", 48, CYAN, "mono")
            s.arrow(1340, 545, 1440)
            s.text(1471, 521, value, 48, GREEN, "mono")
            s.note(1058, 588, ["O resultado é gravado de volta em iValor."])
        else:
            s.note(1058, 541, ["Novo ciclo. A declaração inicializa iValor com 10."])
        s.text(1058, 691, "Histórico de iValor", 29, VIOLET, "bold")
        for j, previous in enumerate(values):
            x = 1058 + 126 * j
            s.card((x, 751, x + 92, 829), GREEN if j == step else LINE)
            s.centered(x + 46, 772, previous if j <= step else "—", 34, INK if j <= step else MUTED)
            if j < step:
                s.arrow(x + 96, 790, x + 119, MUTED)
        s.footer("C89", "Para este objeto, iValor += 3 equivale a iValor = iValor + 3. A atribuição composta avalia o operando esquerdo uma vez.")
        frames.append(s.image)
    return frames, [3400, 3500, 3500, 3500, 3800, 4200]


def increments(out):
    frames = []
    phases = ("Novo ciclo. Caso prefixo: início em 5.", "Prefixo: estado após a instrução.",
              "Novo caso independente: sufixo começa em 5.",
              "Sufixo: estado após a instrução.", "Comparação dos estados finais.")
    for i, phase in enumerate(phases):
        s = ExpressionSlide(14)
        for j, (box, expr, title) in enumerate(zip(HALVES, INCREMENTS, ("Prefixo", "Sufixo"))):
            x = box[0]
            s.panel(box, title + "  /  caso independente", CYAN if j == 0 else VIOLET)
            s.code(x + 40, 331, ["int iValor = 5;", "int iResultado;", f"iResultado = {expr};"],
                   step=66, highlight=2 if i == (1, 3)[j] else None, right=box[2] - 38)
            final = i >= (1, 3)[j]
            pending = j == 1 and i < 2
            value, result = out["15.14"][2*j:2*j+2] if final else ("—" if pending else "5", "—")
            s.value_box(x + 40, 573, 367, "OBJETO iValor", value, CYAN)
            s.value_box(x + 438, 573, 393, "VALOR EM iResultado", result, VIOLET)
            note = ("A expressão usa o valor incrementado.", "A expressão usa o valor anterior.")[j] if final else ("Aguardando o início deste caso." if pending else "A instrução de incremento ainda não ocorreu.")
            s.note(x + 40, 790, [note], size=27)
        s.footer("ESTADOS OBSERVADOS", phase if i != 4 else "Comparação após cada expressão completa.")
        frames.append(s.image)
    return frames, [3200, 4000, 3400, 4000, 4800]


def grouping(out, number):
    s = ExpressionSlide(number)
    if number == 15:
        examples = (
            (PRECEDENCE[0], "2 + (3 * 4)", ("+", "2", ("*", "3", "4")), "Resultado: " + out["15.15"][0]),
            (PRECEDENCE[1], "(2 + 3) * 4", ("*", ("+", "2", "3"), "4"), "Resultado: " + out["15.15"][1]),
        )
        titles = ("Agrupamento pela precedência", "Agrupamento com parênteses")
        note = "A árvore mostra quais operandos pertencem a cada operador. Ela não é um cronograma."
    else:
        examples = (
            ("10 - 3 - 2", "(10 - 3) - 2", ("-", ("-", "10", "3"), "2"), "Resultado: " + out["15.16"][0]),
            ("iA = iB = 7", "iA = (iB = 7)", ("=", "iA", ("=", "iB", "7")),
             f"Expressão: {out['15.16'][1]}   iA: {out['15.16'][2]}   iB: {out['15.16'][3]}"),
        )
        titles = ("Agrupamento à esquerda", "Agrupamento à direita")
        note = "A associatividade agrupa operadores de mesma precedência. A ordem temporal é uma questão distinta."
    for (x, y, right, bottom), title, (expr, grouped, tree, result) in zip(HALVES, titles, examples):
        s.panel((x, y, right, bottom), title)
        s.text(x + 40, 324, expr, 41, INK, "mono")
        s.text(x + 40, 396, "Lido como  " + grouped, 30, VIOLET, "mono")
        s.tree((x + right) // 2, 482, tree, 190)
        s.value_box(x + 38, 763, right - x - 76, "VALOR AO FINAL", result, size=38)
    s.footer("AGRUPAMENTO", note)
    return s.image


def short_circuit(out):
    frames = []
    for case in range(4):
        j, value = case % 2, (0 if case < 2 else 2)
        is_and = j == 0
        truth = (value != 0) if is_and else (value == 0)
        op = ("&&", "||")[j]
        left, right = LOGIC[j].split(f" {op} ")
        skip = not value
        for evaluated in (False, True):
            s = ExpressionSlide(17)
            s.panel(LEFT, "Condições em C89")
            s.panel(RIGHT, "Fluxo garantido pela linguagem")
            s.text(116, 339, f"iValor = {value}", 43, VIOLET, "mono")
            s.code(117, 483, LOGIC, size=33, step=81, highlight=j, right=951)
            label = "Caso inicial em cada operador." if skip else "Agora usamos 2 para percorrer o ramo direito."
            s.note(116, 725, [label, "= atribui. == testa igualdade. != testa diferença."], size=27)
            s.card((1057, 329, 1811, 478), CYAN)
            s.text(1082, 351, "ESQUERDA  /  AVALIADA PRIMEIRO", 24, CYAN, "bold")
            s.text(1082, 406, f"{left}  →  {int(truth)}", 34, INK, "mono")
            if evaluated and not skip:
                s.draw.line((1434, 478, 1434, 545), fill=GREEN, width=4)
                s.draw.polygon(((1426, 540), (1442, 540), (1434, 552)), fill=GREEN)
            elif evaluated:
                s.centered(1434, 503, "Esquerda suficiente", 24, GOLD, "bold")
            s.card((1057, 552, 1811, 719), (GOLD if skip else GREEN) if evaluated else LINE)
            status = ("IGNORADA" if skip else "AVALIADA") if evaluated else "DECISÃO PENDENTE"
            s.text(1082, 574, "DIREITA  /  " + status, 25, (GOLD if skip else GREEN) if evaluated else MUTED, "bold")
            content = (right if skip else "10 / 2 = 5  →  5 > 1  →  1") if evaluated else right
            s.text(1082, 636, content, 32, INK, "mono")
            result = out["15.17"][case] if evaluated else "—"
            s.text(1057, 784, "Resultado lógico  /  0 ou 1", 34, INK, "bold")
            s.card((1654, 750, 1808, 839), GREEN if evaluated else LINE)
            s.centered(1731, 772, result, 48, GREEN if evaluated else MUTED)
            if evaluated and skip:
                footer = "A esquerda já determina o resultado. A divisão por zero não ocorre."
            elif evaluated:
                footer = "A esquerda não determina o resultado sozinha. A direita é avaliada."
            else:
                footer = ("Novo ciclo. " if case == 0 else "") + f"O operador {op} usa o resultado da esquerda para decidir se avalia a direita."
            s.footer("CURTO-CIRCUITO", footer)
            frames.append(s.image)
    return frames, [3000, 4000, 3000, 4000, 3000, 4000, 3000, 4500]


def evaluation_order(out):
    s = ExpressionSlide(18)
    s.panel(LEFT, "Uma árvore de agrupamento")
    s.panel(RIGHT, "Duas ordens de chamada admissíveis")
    s.text(109, 338, FUNCTIONS, 47, INK, "mono")
    s.tree(531, 452, ("+", "f()", ("*", "g()", "h()")), 204)
    s.note(109, 819, ["A soma combina f() e o produto de g() e h()."], size=29)
    for row, order in enumerate((("f()", "g()", "h()"), ("h()", "g()", "f()"))):
        y = 345 + row * 169
        s.text(1057, y, f"Possibilidade {row + 1}", 28, VIOLET, "bold")
        for j, call in enumerate(order):
            x = 1057 + j * 256
            s.card((x, y + 50, x + 190, y + 118))
            s.centered(x + 95, y + 72, call, 31)
            if j < 2:
                s.arrow(x + 201, y + 83, x + 242, VIOLET)
    s.note(1057, 718, ["C89 não especifica a ordem destas chamadas.",
                       "Os exemplos ilustram duas possibilidades.",
                       f"Com retornos 2, 3 e 4 para f, g e h: {out['15.18'][0]}."], size=27)
    s.footer("ORDEM NÃO ESPECIFICADA", "Estas funções retornam constantes e não têm efeitos conflitantes.")
    return s.image


def sequence_points(out):
    s = ExpressionSlide(19)
    left, right = HALVES
    s.panel(left, "Duas expressões completas", GREEN)
    s.panel(right, "Duas modificações na mesma expressão", RED)
    s.text(111, 325, f"Estado inicial: iValor = {out['15.19'][0]}", 31, INK, "mono")
    for i in range(2):
        y = 420 + 186 * i
        s.card((110, y, 905, y + 151))
        s.text(136, y + 23, VALID, 37, CYAN, "mono")
        s.text(606, y + 29, "iValor → " + out["15.19"][i + 1], 31, GREEN, "mono")
        s.text(136, y + 96, "Fim da expressão completa: ponto de sequência.", 26, MUTED)
    s.text(111, 831, "Estado final: iValor = " + out["15.19"][2], 33, GREEN, "mono")
    s.text(1015, 325, "Mesmo estado inicial: iValor = 1", 31, INK, "mono")
    s.code(1015, 450, ["iValor = iValor++ + 1;"], size=36)
    s.note(1015, 563, ["O ++ e a atribuição modificam iValor",
                       "sem um ponto de sequência entre as modificações."], size=29)
    s.card((1014, 688, 1808, 830), RED)
    s.text(1040, 712, "COMPORTAMENTO INDEFINIDO", 29, RED, "bold")
    s.text(1040, 773, "Exemplo ilustrativo. Nenhum resultado é previsto.", 27)
    s.footer("C89", "Entre dois pontos de sequência, o valor armazenado do mesmo objeto pode ser modificado no máximo uma vez.")
    return s.image


def compile_examples():
    def prints(expressions, fmt="%d"):
        return [f'printf("{fmt}\\n", {expr});' for expr in expressions]

    traces = ["int iValor = 10;", *prints(["iValor"])]
    for op in UPDATES:
        traces += [f"iValor {op};", *prints(["iValor"])]
    increments = ["int iValor;", "int iResultado;"]
    for expr in INCREMENTS:
        increments += ["iValor = 5;", f"iResultado = {expr};", *prints(["iValor", "iResultado"])]
    logic = ["int iValor;"]
    probes = ["int iValor;", "int iResultado;"]
    for value in (0, 2):
        for expr in LOGIC:
            logic += [f"iValor = {value};", *prints([expr])]
            probes += [f"iValor = {value};", "iChamadas = 0;",
                       f"iResultado = {expr.replace('10/iValor > 1', 'iDireita(iValor)')};",
                       f"if (iChamadas != {int(bool(value))}) return 1;",
                       *prints(["iResultado"])]
    cases = {
        "15.11": ("", prints(ARITH), "10 4 21 2 1"),
        "15.12": ("", prints(DIVISION[:1]) + prints(DIVISION[1:], "%.1f"), "2 2.5 2.5 2.0"),
        "15.13": ("", traces, "10 13 11 22 5 2"),
        "15.14": ("", increments, "6 6 6 5"),
        "15.15": ("", prints(PRECEDENCE), "14 20"),
        "15.16": ("", ["int iA;", "int iB;", *prints(["10 - 3 - 2", "iA = iB = 7", "iA", "iB"])], "5 7 7 7"),
        "15.17": ("", logic, "0 1 1 1"),
        "15.17 rastreado": ("static int iChamadas;\nstatic int iDireita(int iValor) {\n"
                           "  ++iChamadas;\n  if (iValor == 0) return 0;\n  return 10/iValor > 1;\n}",
                           probes, "0 1 1 1"),
        "15.18": ("static int f(void) { return 2; }\nstatic int g(void) { return 3; }\n"
                  "static int h(void) { return 4; }", prints([FUNCTIONS]), "14"),
        "15.19": ("", ["int iValor = 1;", *prints(["iValor"]), VALID, *prints(["iValor"]),
                        VALID, *prints(["iValor"])], "1 2 3"),
    }
    output = {}
    with TemporaryDirectory() as temp:
        path = Path(temp)
        for case, (prefix, body, expected) in cases.items():
            source = ["#include <stdio.h>", prefix, "int main(void)", "{",
                      *("  " + line for line in body), "  return 0;", "}"]
            (path / "exemplo.c").write_text("\n".join(source) + "\n")
            subprocess.run(["gcc", "-std=c89", "-Wall", "-Wextra", "-pedantic-errors",
                            "-Werror", "exemplo.c", "-o", "exemplo"], cwd=path, check=True, timeout=20)
            run = subprocess.run(["./exemplo"], cwd=path, text=True, capture_output=True,
                                 check=True, timeout=5, env={"LC_ALL": "C"})
            if run.stdout != "\n".join(expected.split()) + "\n" or run.stderr:
                raise ValueError(f"{case}: saída inesperada {run.stdout!r}, {run.stderr!r}")
            print(f"{case}: status {run.returncode}, stdout {run.stdout!r}")
            output[case] = run.stdout.splitlines()
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    out = compile_examples()
    artifacts = (arithmetic(out), division(out), assignments(out), increments(out),
                 grouping(out, 15), grouping(out, 16), short_circuit(out),
                 evaluation_order(out), sequence_points(out))
    for number, ((_, name), artifact) in enumerate(zip(MEDIA, artifacts), 11):
        path = args.output / f"15_{number:02d}_{name}"
        if path.suffix == ".gif":
            save_gif(path, *artifact)
        else:
            artifact.save(path, compress_level=9)


if __name__ == "__main__":
    main()

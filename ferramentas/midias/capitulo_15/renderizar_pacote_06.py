#!/usr/bin/env python3
"""Renderiza 15.46–15.52 e valida os exemplos e rastros em ANSI C89."""
import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw
from renderizar_pacote_01 import BG, CYAN, GOLD, GREEN, INK, LINE, MUTED, SIZE, VIOLET, save_gif
from renderizar_pacote_03 import FunctionSlide, main_code

MEDIA = (
    ("Conceito de recursão", "conceito_recursao.png"),
    ("Contagem regressiva recursiva", "contagem_recursiva.gif"),
    ("Pilha de chamadas", "pilha_chamadas.gif"),
    ("Retorno das chamadas recursivas", "retorno_recursivo.gif"),
    ("Fatorial recursivo", "fatorial_recursivo.gif"),
    ("Recursão versus iteração", "recursao_iteracao.png"),
    ("Recursão sem condição de término", "recursao_sem_termino.png"),
)
LEFT = (72, 205, 979, 931)
RIGHT = (1001, 205, 1848, 931)
PRINT = r'  printf("%d\n", {});'
DOWN = ("void vContar(int iN)", "{", PRINT.format("iN"), "  if (iN == 0)", "    return;",
        "  vContar(iN - 1);", "}")
UP = ("void vContar(int iN)", "{", "  if (iN == 0) {", "    " + PRINT.format("iN").strip(),
      "    return;", "  }", "  vContar(iN - 1);", PRINT.format("iN"), "}")
FACTORIAL = ("int iFatorial(int iN)", "{", "  if (iN == 0)", "    return 1;",
             "  return iN * iFatorial(iN - 1);", "}")
ITERATIVE = ("int iFatorialIter(int iN)", "{", "  int iProduto = 1;", "  int iPasso;",
             "  for (iPasso = 1; iPasso <= iN; ++iPasso)",
             "    iProduto *= iPasso;", "  return iProduto;", "}")
STUCK = ("void vSemFim(int iN)", "{", "  vSemFim(iN);", "}")


class RecursionSlide(FunctionSlide):
    def __init__(self, number):
        self.image = Image.new("RGB", SIZE, BG)
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, 1919, 7), fill=CYAN)
        self.text(72, 49, f"15.{number}  /  FUNDAMENTOS DE C", 25, CYAN, "bold")
        self.text(72, 98, MEDIA[number - 46][0], 61, INK, "bold")
        self.rule(72, 1776, 175)

    def snippet(self, box, title, lines, *, highlight=None, size=32, step=52):
        self.panel(box, title)
        x, y, r, _ = box
        self.code(x + 52, y + 122, lines, size=size, step=step, highlight=highlight, right=r - 42)

    def terminal(self, x, y, width, lines):
        self.card((x, y, x + width, y + 163), GREEN if lines else LINE)
        self.text(x + 20, y + 16, "TERMINAL  /  SAÍDA DE printf", 23, MUTED, "bold")
        for index, line in enumerate(lines or ["│"]):
            self.text(x + 20, y + 47 + 26 * index, line, 25, GREEN if lines else MUTED, "mono")

    def path(self, x, y, values, *, color=CYAN, last=VIOLET):
        for index, value in enumerate(values):
            left = x + 185 * index
            tint = last if index == len(values) - 1 else color
            self.card((left, y, left + 108, y + 84), tint)
            self.center(left + 54, y + 22, str(value), 34, tint, "mono")
            if index + 1 < len(values):
                self.arrow(left + 119, y + 42, left + 172, y + 42, color)

    def status(self, title, lines):
        self.text(1042, 325, title, 31, CYAN, "bold")
        self.note(1042, 376, lines, size=26, step=36)


def concept():
    s = RecursionSlide(46)
    s.snippet(LEFT, "Uma função de contagem · C89", DOWN, highlight=5)
    s.draw.rounded_rectangle((108, 473, 937, 569), radius=9, outline=VIOLET, width=3)
    s.note(124, 746, ["No zero, return encerra a invocação.",
                      "Para iN positivo, a chamada recebe iN - 1."], size=27)
    s.panel(RIGHT, "Como a entrada se aproxima do caso base")
    s.status("Domínio do exemplo · iN ≥ 0", ["A cada chamada, o argumento diminui 1."])
    s.path(1057, 486, (3, 2, 1, 0))
    s.text(1057, 626, "3 → 2 → 1   /   CASO RECURSIVO", 26, CYAN, "bold")
    s.text(1057, 706, "0   /   CASO BASE", 26, VIOLET, "bold")
    s.note(1057, 752, ["Imprime 0 e retorna sem fazer outra chamada."], size=27)
    s.footer("PROGRESSO", "Para uma entrada não negativa, diminuir 1 a cada chamada leva a zero.")
    return s.image


def countdown(output):
    cases = (
        ("Primeira invocação", "Após imprimir 3, antes de chamar com 2."),
        ("Nova chamada com 2", "Após imprimir 2, antes de chamar com 1."),
        ("Nova chamada com 1", "Após imprimir 1, antes de chamar com 0."),
        ("Nova chamada com 0", "Após imprimir 0, antes de testar o caso base."),
        ("Caso base", "iN == 0. O return encerra esta invocação."),
    )
    frames = []
    for index, (title, detail) in enumerate(cases):
        s = RecursionSlide(47)
        s.snippet(LEFT, "Trecho em C89 · chamada inicial vContar(3)", DOWN, highlight=2 if index < 4 else 4)
        s.panel(RIGHT, "Argumento da invocação e saída acumulada")
        s.status(title, [detail])
        s.slot((1042, 482, 1808, 642), "PARÂMETRO DESTA INVOCAÇÃO", f"iN = {max(0, 3 - index)}",
               VIOLET if index == 4 else CYAN, size=46)
        s.terminal(1042, 730, 766, output[:index + 1])
        s.footer("DESCIDA", "A impressão ocorre na entrada de cada invocação. No zero, a função retorna.")
        frames.append(s.image)
    return frames, [3300, 3300, 3300, 3700, 4200]


def invocation_cards(s, start, count, *, factorial=False, after_base=False, initial=3):
    """Mantém a posição de cada chamada enquanto ela existe no diagrama."""
    for index in range(count):
        value = initial - index
        y = start + index * (66 if factorial else 68)
        current = index == count - 1
        color = CYAN if current else LINE
        s.card((1042, y, 1808, y + 58), color)
        s.text(1064, y + 16, f"#{index + 1}   iN = {value}", 26, CYAN if current else INK, "mono")
        if current:
            state = "Executando" if not after_base else "Retomou após a chamada"
        elif factorial:
            state = f"Aguarda o retorno para {value} × ?"
        else:
            state = f"Aguarda vContar({value - 1})"
        s.text(1361, y + 17, state, 23, CYAN if current else MUTED, "bold")


def stack():
    frames = []
    for index in range(5):
        count = min(index + 1, 4)
        value = 4 - count
        s = RecursionSlide(48)
        s.snippet(LEFT, "Mesma contagem · chamada inicial vContar(3)", DOWN,
                  highlight=3 if index == 4 else 2)
        s.panel(RIGHT, "Pilha conceitual · mais recente embaixo")
        s.status(f"{count} invocação em aberto" if count == 1 else f"{count} invocações em aberto",
                 ["Cada invocação tem seu próprio objeto iN." if index == 4 else
                  f"Em vContar({value}), antes de imprimir."])
        invocation_cards(s, 462, count)
        s.note(1042, 779, ["As chamadas em espera conservam seu iN.",
                           "Só a invocação destacada executa neste instante."], size=26)
        s.footer("MODELO DE CHAMADAS", "As caixas representam invocações e seus parâmetros. O diagrama abstrai a implementação física.")
        frames.append(s.image)
    return frames, [3000, 3300, 3300, 3500, 4500]


def unwinding(output):
    cases = (
        (4, 3, "Caso base prestes a imprimir", "As outras três aguardam suas chamadas.", 0),
        (4, 4, "Zero já foi impresso", "O return destacado é a próxima instrução.", 1),
        (3, 7, "vContar(1) retomou", "Após imprimir 1. A invocação de 0 já terminou.", 2),
        (2, 7, "vContar(2) retomou", "Após imprimir 2. A invocação de 1 já terminou.", 3),
        (1, 7, "vContar(3) retomou", "Após imprimir 3. A invocação de 2 já terminou.", 4),
        (0, None, "Controle devolvido a main", "Todas as invocações de vContar terminaram.", 4),
    )
    frames = []
    for count, line, title, detail, printed in cases:
        s = RecursionSlide(49)
        s.snippet(LEFT, "Variante · chamada inicial vContar(3)", UP, highlight=line, step=47)
        s.terminal(123, 752, 802, output[:printed])
        s.panel(RIGHT, "Pilha conceitual · mais recente embaixo")
        s.status(title, [detail])
        invocation_cards(s, 462, count, after_base=1 <= count < 4)
        s.footer("RETOMADA", "Ao receber o controle de volta, quem chamou continua depois da chamada. Aqui, imprime seu próprio iN.")
        frames.append(s.image)
    return frames, [3800, 3700, 3900, 3500, 3500, 4300]


def factorial(returns, output):
    frames = []
    # Mostrar o chamador recebendo o valor logo no próximo quadro.
    states = (
        (5, 2, "Descida de 4 até 0", "Cada chamada positiva deixa um produto pendente."),
        (5, 3, "Caso base", "O próximo retorno fornece 1."),
        (4, 4, "Retomada de iFatorial(1)", "Recebeu 1 de iFatorial(0)."),
        (3, 4, "Retomada de iFatorial(2)", "Recebeu 1 de iFatorial(1)."),
        (2, 4, "Retomada de iFatorial(3)", "Recebeu 2 de iFatorial(2)."),
        (1, 4, "Retomada de iFatorial(4)", "Recebeu 6 de iFatorial(3)."),
        (0, None, "Controle em main", "A chamada inicial retornou e main imprimiu."),
    )
    expansion = (
        (1, 4, "Primeira chamada · iFatorial(4)", "Para calcular 4 × ?, o próximo argumento é 3."),
        (2, 4, "Nova chamada · iFatorial(3)", "A invocação de 4 agora aguarda o retorno de 3."),
        (3, 4, "Nova chamada · iFatorial(2)", "O produto 3 × ? também fica pendente."),
        (4, 4, "Nova chamada · iFatorial(1)", "A próxima chamada recebe 0."),
    )
    for index, (count, line, title, detail) in enumerate((*expansion, *states), -len(expansion)):
        s = RecursionSlide(50)
        s.snippet(LEFT, "Domínio 0 a 5 · chamada inicial iFatorial(4)", FACTORIAL, highlight=line)
        s.note(125, 682, ["Cada invocação conserva seu valor de iN.",
                          "O produto depende do resultado da chamada."], size=28)
        if index == len(states) - 1:
            s.terminal(123, 752, 802, output)
        s.panel(RIGHT, "Pilha conceitual e valores de retorno")
        s.status(title, [detail])
        invocation_cards(s, 441, count, factorial=True, after_base=2 <= index <= 5, initial=4)
        if 1 <= index <= 5:
            result = returns[index - 1]
            expr = f"return {result}" if index == 1 else f"{index - 1} × {returns[index - 2]} = {result}"
            s.slot((1042, 789, 1808, 902), "VALOR A RETORNAR", expr, GREEN, size=31)
        elif not count:
            s.slot((1042, 515, 1808, 644), "RESULTADO RECEBIDO POR main", output[0], GREEN)
        s.footer("DOMÍNIO DO EXEMPLO", "O intervalo 0 a 5 mantém os resultados representáveis em int e garante progresso até a base.")
        frames.append(s.image)
    return frames, [3600, 3500, 3100, 3200, 4200, 3600, 3400, 3400, 3400, 3800, 4000]


def versus(returns, accumulated):
    s = RecursionSlide(51)
    s.snippet(LEFT, "Recursão · iFatorial(4)", FACTORIAL, size=30, step=45)
    s.snippet(RIGHT, "Iteração · iFatorialIter(4)", ITERATIVE, size=28, step=45)
    s.text(125, 691, "Uma invocação por valor de iN", 27, MUTED)
    s.text(1053, 691, "Uma invocação com um acumulador", 27, MUTED)
    s.text(125, 734, "RETORNOS DAS INVOCAÇÕES DE 0 A 4", 25, CYAN, "bold")
    s.text(1053, 734, "ACUMULADOR INICIAL E APÓS CADA PASSO", 25, VIOLET, "bold")
    for x, values, color in ((125, returns, CYAN), (1053, accumulated, VIOLET)):
        s.slot((x, 780, x + 755, 897), "RESULTADO FINAL 24", "  →  ".join(map(str, values)), color, size=31)
    s.footer("MODELO USUAL", "Ambas fazem O(n) passos no modelo usual. Domínio dos exemplos: 0 a 5.")
    return s.image


def missing_base():
    s = RecursionSlide(52)
    s.snippet(LEFT, "Sem base e sem redução · não executar", STUCK, highlight=2)
    s.snippet(RIGHT, "Redução válida · domínio iN ≥ 0", DOWN, size=31, step=44)
    s.path(123, 659, (3, 3, 3, "…"), color=GOLD, last=GOLD)
    s.path(1053, 659, (3, 2, 1, 0))
    s.note(123, 775, ["O mesmo argumento volta a cada chamada.",
                      "Nenhuma invocação alcança um retorno.", "A execução pode esgotar recursos."], size=27)
    s.note(1053, 799, ["A redução alcança o caso base."], size=27)
    s.footer("RISCO", "Chamadas sem término podem esgotar recursos. O comportamento físico depende da implementação.", GOLD)
    return s.image


def verify_examples():
    """Executa o código exibido e versões instrumentadas para conferir os estados."""
    env = {**os.environ, "LC_ALL": "C"}
    cc = ["gcc", "-std=c89", "-pedantic-errors", "-Wall", "-Wextra", "-Werror"]
    with TemporaryDirectory() as temp:
        directory = Path(temp)
        source = directory / "exemplo.c"

        def check(name, lines, output, trace=""):
            source.write_text("\n".join(("#include <stdio.h>", "", *lines, "")), encoding="utf-8")
            subprocess.run([*cc, "exemplo.c", "-o", "exemplo"], cwd=directory, check=True, timeout=15, env=env)
            result = subprocess.run(["./exemplo"], cwd=directory, check=True, capture_output=True,
                                    text=True, timeout=5, env=env)
            if (result.stdout, result.stderr) != (output, trace):
                raise ValueError(f"{name}: stdout={result.stdout!r}, rastro={result.stderr!r}")
            print(f"{name}: stdout={result.stdout!r}, rastro={result.stderr!r}")
            return result.stdout.splitlines()

        down_main = main_code("  vContar(3);")
        descending = check("15.46–48 e redução válida de 15.52", (*DOWN, *down_main), "3\n2\n1\n0\n")
        check("15.46 caso base inicial", (*DOWN, *main_code("  vContar(0);")), "0\n")
        traced_down = (*DOWN[:2], r'  fprintf(stderr, "entra %d\n", iN);', *DOWN[2:])
        check("15.48 chamadas", (*traced_down, *down_main), "3\n2\n1\n0\n",
              "entra 3\nentra 2\nentra 1\nentra 0\n")

        ascending = check("15.49", (*UP, *down_main), "0\n1\n2\n3\n")
        traced_up = (*UP[:2], r'  fprintf(stderr, "entra %d\n", iN);',
                     *UP[2:4], r'    fprintf(stderr, "retorna %d\n", iN);', *UP[4:-1],
                     r'  fprintf(stderr, "retorna %d\n", iN);', UP[-1])
        check("15.49 retomadas", (*traced_up, *down_main), "0\n1\n2\n3\n",
              "entra 3\nentra 2\nentra 1\nentra 0\nretorna 0\nretorna 1\nretorna 2\nretorna 3\n")

        fact_main = main_code(PRINT.format("iFatorial(4)"))
        fact = check("15.50", (*FACTORIAL, *fact_main), "24\n")
        products = (1, 1, 2, 6, 24)
        traced_factorial = (*FACTORIAL[:2], "  int iResultado;",
                            r'  fprintf(stderr, "entra %d\n", iN);',
                            FACTORIAL[2] + " {", r'    fprintf(stderr, "retorna %d: 1\n", iN);',
                            FACTORIAL[3], "  }", "  iResultado = iN * iFatorial(iN - 1);",
                            r'  fprintf(stderr, "retorna %d: %d\n", iN, iResultado);',
                            "  return iResultado;", FACTORIAL[-1])
        expected_trace = "".join(f"entra {i}\n" for i in range(4, -1, -1))
        expected_trace += "".join(f"retorna {i}: {product}\n" for i, product in enumerate(products))
        check("15.50 valores intermediários", (*traced_factorial, *fact_main), "24\n", expected_trace)

        all_inputs = main_code("  int iN;", "  for (iN = 0; iN <= 5; ++iN)", r'    printf("%d %d\n",',
                               "           iFatorial(iN), iFatorialIter(iN));")
        check("15.51 equivalência no domínio", (*FACTORIAL, *ITERATIVE, *all_inputs),
              "1 1\n1 1\n2 2\n6 6\n24 24\n120 120\n")
        accumulated = (1, 1, 2, 6, 24)
        traced_iterative = (*ITERATIVE[:4], r'  fprintf(stderr, "%d\n", iProduto);',
                            ITERATIVE[4] + " {", ITERATIVE[5],
                            r'    fprintf(stderr, "%d\n", iProduto);', "  }", *ITERATIVE[6:])
        check("15.51 valores acumulados", (*traced_iterative, *main_code(PRINT.format("iFatorialIter(4)"))),
              "24\n", "".join(f"{product}\n" for product in accumulated))

        source.write_text("\n".join((*STUCK, "")), encoding="utf-8")
        subprocess.run([*cc, "-fsyntax-only", "exemplo.c"], cwd=directory, check=True, timeout=15, env=env)
        print("15.52 sem término: apenas análise sintática, sem executável nem execução")
    return descending, ascending, products, fact, accumulated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    descending, ascending, products, fact, accumulated = verify_examples()
    args.output.mkdir(parents=True, exist_ok=True)
    slides = (concept(), countdown(descending), stack(), unwinding(ascending),
              factorial(products, fact), versus(products, accumulated), missing_base())
    for number, ((_, filename), slide) in enumerate(zip(MEDIA, slides), 46):
        path = args.output / f"15_{number:02d}_{filename}"
        if path.suffix == ".gif":
            save_gif(path, *slide)
        else:
            slide.save(path, compress_level=9)


if __name__ == "__main__":
    main()

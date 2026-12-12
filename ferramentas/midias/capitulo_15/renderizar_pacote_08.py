#!/usr/bin/env python3
"""Renderiza 15.64–15.69 e verifica os exemplos em C89."""
import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw
from renderizar_pacote_01 import BG, CYAN, GOLD, GREEN, INK, LINE, MUTED, SIZE, VIOLET, save_gif
from renderizar_pacote_03 import FunctionSlide, main_code

MEDIA = (
    ("Biblioteca padrão ANSI C", "biblioteca_padrao.png"),
    ("Conhecendo uma interface de biblioteca", "interface_biblioteca.png"),
    ("Biblioteca padrão versus extensões", "padrao_extensoes.png"),
    ("Construção de um programa integrado", "programa_integrado.gif"),
    ("Organização do programa em módulos", "organizacao_modulos.gif"),
    ("Mapa conceitual de C", "mapa_conceitual.png"),
)
LEFT = (72, 205, 978, 931)
RIGHT = (1002, 205, 1848, 931)
LIMIT = "#define LIMITE 100"
ADD = ("int iAdicionar(int iTotal, int iIncremento)", "{",
       "  int iSoma = iTotal + iIncremento;",
       "  if (iSoma > LIMITE)", "    return LIMITE;", "  return iSoma;", "}")
PRINT_TOTAL = r'  printf("%d\n", iTotal);'
MONO_MAIN = main_code("  int iTotal = 0;", "  iTotal = iAdicionar(iTotal, 40);", PRINT_TOTAL,
                      "  iTotal = iAdicionar(iTotal, 70);", PRINT_TOTAL)
HEADER = ("#ifndef PONTOS_H", "#define PONTOS_H", "int iAdicionar(int iIncremento);", "#endif")
MODULE = ('#include "pontos.h"', LIMIT, "static int iTotal = 0;", "",
          "int iAdicionar(int iIncremento)", "{", "  int iSoma = iTotal + iIncremento;",
          "  if (iSoma > LIMITE)", "    iSoma = LIMITE;", "  iTotal = iSoma;",
          "  return iTotal;", "}")
MODULE_MAIN = ('#include <stdio.h>', '#include "pontos.h"', "", *main_code(
    r'  printf("%d\n", iAdicionar(40));', r'  printf("%d\n", iAdicionar(70));'))
HEADERS = (
    ("Entrada, saída e texto", (
        ("stdio.h", "Fluxos de entrada e saída"), ("string.h", "Strings e blocos de memória"),
        ("ctype.h", "Classificação e conversão de caracteres"), ("locale.h", "Convenções de localidade"),
    )),
    ("Números e representação", (
        ("math.h", "Funções matemáticas"), ("limits.h", "Limites de tipos inteiros"),
        ("float.h", "Características de ponto flutuante"), ("stddef.h", "Tipos e macros comuns, como size_t"),
    )),
    ("Utilidades e interfaces", (
        ("stdlib.h", "Conversão, alocação e outras utilidades"), ("time.h", "Data e tempo"),
        ("stdarg.h", "Acesso a argumentos variáveis"),
    )),
    ("Diagnóstico e controle", (
        ("assert.h", "Verificação de asserções"), ("errno.h", "Indicador e códigos de erro"),
        ("setjmp.h", "Salto não local"), ("signal.h", "Tratamento de sinais"),
    )),
)


class LibrarySlide(FunctionSlide):
    def __init__(self, number):
        self.image = Image.new("RGB", SIZE, BG)
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, 1919, 7), fill=CYAN)
        self.text(72, 49, f"15.{number}  /  FUNDAMENTOS DE C", 25, CYAN, "bold")
        self.text(72, 98, MEDIA[number - 64][0], 61, INK, "bold")
        self.rule(72, 1776, 175)

    def source(self, box, title, lines, *, size=28, step=40, active=None):
        self.panel(box, title)
        x, y, right, _ = box
        if active is not None:
            line_y = y + 107 + step * active
            self.draw.rounded_rectangle((x + 34, line_y - 3, right - 37, line_y + size),
                                        radius=6, fill="#244663")
            self.draw.rectangle((x + 34, line_y - 3, x + 39, line_y + size), fill=CYAN)
        self.code(x + 45, y + 107, lines, size=size, step=step, right=right - 37)

    def console(self, x, y, width, lines):
        self.card((x, y, x + width, y + 128), GREEN if lines else LINE)
        self.text(x + 19, y + 14, "TERMINAL  /  SAÍDA DE printf", 22, MUTED, "bold")
        self.note(x + 19, y + 47, lines or ("│",), color=GREEN if lines else MUTED, size=27, step=33)


def library():
    s = LibrarySlide(64)
    for index, (group, headers) in enumerate(HEADERS):
        left = 72 if index % 2 == 0 else 978
        top = 205 + 365 * (index // 2)
        s.panel((left, top, left + 870, top + 344), group)
        for row, (header, meaning) in enumerate(headers):
            y = top + 111 + 53 * row
            s.card((left + 33, y - 6, left + 204, y + 36))
            s.text(left + 47, y, f"<{header}>", 24, CYAN, "mono")
            s.text(left + 235, y, meaning, 26, INK)
    s.footer("15 HEADERS ANSI C89", "Headers fornecem declarações, tipos e macros da interface. A biblioteca fornece as implementações.")
    return s.image


def interface(length):
    s = LibrarySlide(65)
    s.panel(LEFT, "A interface de <string.h>")
    s.card((115, 354, 930, 470), CYAN)
    s.text(139, 389, "size_t strlen(const char *s);", 35, INK, "mono")
    s.text(125, 534, "RETORNO  /  size_t", 27, CYAN, "bold")
    s.note(125, 580, ("Tipo inteiro sem sinal.", "A interface usa size_t para o comprimento."), size=28)
    s.text(125, 721, "PARÂMETRO  /  const char *s", 27, VIOLET, "bold")
    s.note(125, 766, ("s aponta para uma string terminada em nulo.", "Essa é a pré-condição da chamada."), size=28)
    s.panel(RIGHT, 'O que strlen("C") conta')
    for x, glyph, color, label in ((1090, "'C'", CYAN, "CONTA"), (1462, r"'\0'", VIOLET, "PARA AQUI")):
        s.card((x, 378, x + 296, 552), color)
        s.center(x + 148, 407, glyph, 55, color, "mono")
        s.center(x + 148, 492, label, 24, color, "bold")
    s.draw.line((1386, 466, 1462, 466), fill=LINE, width=3)
    s.center(1238, 567, "s[0]", 24, MUTED, "mono")
    s.center(1610, 567, "s[1]", 24, MUTED, "mono")
    s.text(1054, 636, "O comprimento vai até o primeiro nulo.", 28, INK)
    s.note(1054, 681, ("O terminador fica fora da contagem.",), size=28)
    s.slot((1054, 774, 1803, 897), "COMPRIMENTO  /  size_t", length, GREEN, size=34)
    s.footer("CONTRATO", "O argumento deve apontar para uma sequência acessível até o primeiro caractere nulo.")
    return s.image


def portability():
    s = LibrarySlide(66)
    cases = (
        ("ANSI C89", ("#include <stdio.h>", 'printf("%d\\n", 40);'),
         ("Biblioteca padrão C", "Disponível em ambiente C89 hospedado."), CYAN),
        ("POSIX", ("#include <unistd.h>", "read(iFd, sBuf, 1);"),
         ("Interface de sistema POSIX", "Depende de um ambiente que forneça POSIX."), VIOLET),
        ("GNU C", ("typeof(40) iValor = 40;",),
         ("Extensão GNU C fora do C89", "Depende de compilador e modo compatíveis."), GOLD),
    )
    for index, (origin, lines, dependency, color) in enumerate(cases):
        y = 208 + 233 * index
        s.card((72, y, 1848, y + 212), color)
        s.text(110, y + 37, origin, 36, color, "bold")
        s.code(411, y + 53, lines, size=30, step=54, right=996)
        s.text(1045, y + 48, dependency[0], 32, INK, "bold")
        s.note(1045, y + 108, dependency[1:], size=27)
    s.footer("PORTABILIDADE", "A escolha da interface determina o padrão e o ambiente exigidos pelo programa.")
    return s.image


def integrated(output):
    cases = (
        (None, 3, "Após a inicialização em main", "iTotal começa em 0.", "0", "—", 0),
        (2, 4, "Primeira chamada", "A soma 0 + 40 fica abaixo do limite.", "0", "0 + 40 = 40", 0),
        (None, 5, "Após o primeiro retorno e printf", "main grava 40 em seu iTotal.", "40", "retornou 40", 1),
        (2, 6, "Segunda chamada", "A função recebe total 40 e incremento 70.", "40", "40 + 70 = 110", 1),
        (4, 6, "Ramo de saturação", "110 excede LIMITE. O retorno selecionado é 100.", "40", "110 > 100", 1),
        (None, 7, "Após o segundo retorno e printf", "main grava 100 em seu iTotal.", "100", "retornou 100", 2),
    )
    frames = []
    for active_add, active_main, title, detail, total, calculation, count in cases:
        s = LibrarySlide(67)
        s.source((72, 205, 978, 575), "Constante e função", (LIMIT, "", *ADD),
                 size=24, step=27, active=None if active_add is None else active_add + 2)
        s.source((72, 591, 978, 931), "Chamador · main", ("#include <stdio.h>", *MONO_MAIN),
                 size=22, step=22, active=active_main)
        s.panel(RIGHT, "Estado e resultado da chamada")
        s.text(1044, 322, title, 31, CYAN, "bold")
        s.note(1044, 375, (detail,), size=27)
        s.slot((1044, 454, 1806, 569), "OBJETO iTotal EM main", total, CYAN, size=32)
        s.slot((1044, 606, 1806, 721), "CÁLCULO OU RETORNO DE iAdicionar", calculation, VIOLET, size=32)
        s.console(1044, 770, 762, output[:count])
        s.footer("DOMÍNIO DO EXEMPLO", "Total e incremento entre 0 e 100. A função recebe valores e main atualiza seu estado.")
        frames.append(s.image)
    return frames, [3600, 3900, 4300, 4000, 4400, 4800]


def modular(output):
    cases = (
        ("Ponto de partida · um arquivo", ("Em 15.67, main guarda o total.", "As duas chamadas são explícitas.")),
        ("Extrair a interface pública", ("pontos.h fornece o protótipo.", "O guard protege inclusões repetidas na unidade.")),
        ("Mover estado e implementação", ("iTotal tem linkage interno em pontos.c.", "O mesmo objeto existe durante toda a execução.")),
        ("Usar a interface em main", ("main inclui pontos.h.", "Cada chamada entrega apenas o incremento.")),
        ("Compilar unidades e ligar", ("main.o e pontos.o vêm de compilações separadas.", "A ligação resolve a referência a iAdicionar.")),
        ("Executar o programa ligado", ("O mesmo iTotal privado passa de 0 a 40 e a 100.", "A saída coincide para as duas adições do exemplo.")),
    )
    frames = []
    for index, (title, detail) in enumerate(cases):
        s = LibrarySlide(68)
        if index == 0:
            s.source((72, 205, 978, 931), "15.67 · fonte única (trechos)",
                     (LIMIT, *ADD, "", *MONO_MAIN), size=24, step=32)
            s.panel((1002, 205, 1848, 631), "Programa antes da extração")
            s.slot((1044, 342, 1806, 470), "LOCAL DO ESTADO", "iTotal em main", CYAN, size=32)
            s.note(1044, 509, ("A função recebe o total e o incremento.",), size=26)
        else:
            s.source((72, 205, 978, 453), "pontos.h · interface pública", HEADER,
                     size=25, step=29, active=2 if index == 1 else None)
            if index >= 3:
                s.source((72, 468, 978, 931), "main.c · usa a interface", MODULE_MAIN,
                         size=25, step=38, active=1 if index == 3 else None)
            else:
                s.panel((72, 468, 978, 931), "main.c · próxima etapa")
                s.note(117, 591, ("O chamador passará somente o incremento.",), size=27)
            if index >= 2:
                s.source((1002, 205, 1848, 631), "pontos.c · implementação e estado",
                         MODULE, size=23, step=26, active=2 if index == 2 else None)
            else:
                s.panel((1002, 205, 1848, 631), "pontos.c · próxima etapa")
                s.note(1047, 330, ("Aqui ficarão a implementação e o total.",), size=27)
        s.card((1002, 650, 1848, 931))
        s.text(1044, 674, title, 29, CYAN, "bold")
        s.note(1044, 722, detail, size=24, step=32)
        if index == 4:
            for x, label, color in ((1044, "main.o", CYAN), (1230, "pontos.o", VIOLET),
                                    (1608, "pontos", GREEN)):
                s.card((x, 809, x + 170, 878), color)
                s.center(x + 85, 830, label, 25, color, "mono")
            s.arrow(1424, 843, 1586, 843, GREEN)
            s.center(1505, 806, "ligação", 22, MUTED)
        if index in (0, 5):
            s.console(1044, 791, 762, output)
        s.footer("MESMO EXEMPLO", "O estado muda de lugar. Cada arquivo .c é compilado separadamente na versão modular.")
        frames.append(s.image)
    return frames, [4300, 4200, 5000, 4400, 4700, 5200]


def concept_map():
    s = LibrarySlide(69)
    groups = (
        ("Sintaxe, objetos e expressões", "representam dados e calculam valores",
         ("02 · Sistemas de Numeração", "03 · Operações Bitwise"), CYAN),
        ("Funções, parâmetros e recursão", "organizam entradas e decompõem problemas",
         ("04 · Argumentos CommandLine", "05 · Estruturas de Dados"), VIOLET),
        ("Biblioteca e interfaces", "conectam fluxos e funções variádicas",
         ("06 · Arquivos e Entrada/Saída", "07 · Tracing e Execução"), GREEN),
        ("Escopo e duração", "delimitam nomes e vida dos objetos",
         ("08 · Tipos e Memória C", "09 · Depuração C"), CYAN),
        ("Expressões e biblioteca", "ajudam a controlar fluxo e usar serviços",
         ("10 · Estruturas de Controle", "11 · Sistemas Operacionais"), VIOLET),
        ("Pré-processador, linkage e biblioteca", "organizam módulos e viabilizam interação",
         ("13 · Compilação e Makefile", "14 · Terminal I/O"), GREEN),
    )
    s.card((799, 495, 1121, 624), CYAN)
    s.center(960, 521, "Construir", 32, INK, "bold")
    s.center(960, 565, "programas", 32, INK, "bold")
    for index, (concept, relationship, destinations, color) in enumerate(groups):
        is_left = index % 2 == 0
        x = 72 if is_left else 1171
        y = 205 + 244 * (index // 2)
        side = 758 if is_left else 1162
        bend = 781 if is_left else 1139
        entry = 792 if is_left else 1128
        target_y = 515 + 43 * (index // 2)
        s.draw.line((side, y + 89, bend, y + 89, bend, target_y), fill=color, width=3)
        s.arrow(bend, target_y, entry, target_y, color)
        s.card((x, y, x + 677, y + 224), color)
        s.text(x + 29, y + 22, concept, 28, color, "bold")
        s.text(x + 29, y + 68, relationship, 24, INK)
        s.arrow(x + 44, y + 112, x + 44, y + 182, color)
        s.text(x + 77, y + 115, "APROFUNDAR NO ACERVO", 20, MUTED, "bold")
        s.note(x + 77, y + 150, destinations, color=INK, size=24, step=33)
    s.footer("RELAÇÕES", "Expressões operam sobre objetos. Funções organizam operações. Interfaces conectam módulos.")
    return s.image


def verify():
    cc = ["gcc", "-std=c89", "-pedantic-errors", "-Wall", "-Wextra", "-Werror"]
    env = {**os.environ, "LC_ALL": "C"}
    with TemporaryDirectory() as temp:
        cwd = Path(temp)

        def write(name, lines):
            (cwd / name).write_text("\n".join((*lines, "")), encoding="utf-8")

        def run(args, *, check=True, input=None):
            return subprocess.run(args, cwd=cwd, env=env, check=check, capture_output=True,
                                  text=True, input=input, timeout=15)

        def execute(name, expected, *, input=None, trace=""):
            result = run([f"./{name}"], input=input)
            if (result.stdout, result.stderr) != (expected, trace):
                raise ValueError(f"{name}: stdout={result.stdout!r}, stderr={result.stderr!r}")
            print(f"{name}: status 0, stdout={result.stdout!r}, stderr={result.stderr!r}")
            return result.stdout.splitlines()

        names = [header for _, group in HEADERS for header, _ in group]
        if len(names) != 15 or len(set(names)) != 15:
            raise ValueError("O mapa deve enumerar os quinze headers distintos.")
        write("headers.c", (*[f"#include <{name}>" for name in names],
                            *main_code()))
        run([*cc, "headers.c", "-o", "headers"])
        execute("headers", "")

        write("comprimento.c", ("#include <stdio.h>", "#include <string.h>", *main_code(
            '  const char sTexto[] = "C";', "  size_t nComprimento = strlen(sTexto);",
            '  if (nComprimento != 1 || strlen("C\\0ABC") != 1)', "    return 1;",
            r'  printf("%lu\n", (unsigned long)nComprimento);')))
        run([*cc, "comprimento.c", "-o", "comprimento"])
        length, = execute("comprimento", "1\n")

        write("ansi.c", ("#include <stdio.h>", *main_code(r'  printf("%d\n", 40);')))
        run([*cc, "ansi.c", "-o", "ansi"])
        execute("ansi", "40\n")
        write("posix.c", ("#include <stdio.h>", "#include <unistd.h>", *main_code(
            "  char sBuf[1];", "  int iFd = 0;", "  if (read(iFd, sBuf, 1) != 1)", "    return 1;",
            r'  printf("%c\n", sBuf[0]);')))
        run([*cc, "-D_POSIX_C_SOURCE=200809L", "posix.c", "-o", "posix"])
        execute("posix", "C\n", input="C")
        write("gnu.c", ("#include <stdio.h>", *main_code("  typeof(40) iValor = 40;",
                                                        r'  printf("%d\n", iValor);')))
        diagnostic = run([*cc, "-fsyntax-only", "gnu.c"], check=False)
        if diagnostic.returncode == 0 or "typeof" not in diagnostic.stderr:
            raise ValueError("typeof deveria ser rejeitado no modo C89 estrito.")
        run(["gcc", "-std=gnu89", "-Wall", "-Wextra", "-Werror", "gnu.c", "-o", "gnu"])
        execute("gnu", "40\n")
        print("15.66: typeof rejeitado no modo C89 estrito e verificado separadamente em GNU89")

        write("integrado.c", ("#include <stdio.h>", LIMIT, *ADD, *MONO_MAIN))
        run([*cc, "integrado.c", "-o", "integrado"])
        output = execute("integrado", "40\n100\n")
        instrumented = (*ADD[:3], r'  fprintf(stderr, "%d %d %d\n", iTotal, iIncremento, iSoma);', *ADD[3:])
        write("rastro.c", ("#include <stdio.h>", LIMIT, *instrumented, *MONO_MAIN))
        run([*cc, "rastro.c", "-o", "rastro"])
        execute("rastro", "40\n100\n", trace="0 40 40\n40 70 110\n")
        write("limites.c", (LIMIT, *ADD, *main_code(
            "  if (iAdicionar(0, 0) != 0 || iAdicionar(0, 100) != 100",
            "      || iAdicionar(100, 100) != 100)", "    return 1;")))
        run([*cc, "limites.c", "-o", "limites"])
        execute("limites", "")

        write("pontos.h", HEADER)
        write("pontos.c", MODULE)
        write("main.c", MODULE_MAIN)
        for unit in ("pontos", "main"):
            run([*cc, "-c", unit + ".c", "-o", unit + ".o"])
        run(["gcc", "main.o", "pontos.o", "-o", "pontos"])
        modular_output = execute("pontos", "40\n100\n")
        if output != modular_output:
            raise ValueError("Os programas divergem nas entradas da demonstração.")
        traced_module = (*MODULE[:7], r'  fprintf(stderr, "antes=%d\n", iTotal);',
                         *MODULE[7:10], r'  fprintf(stderr, "depois=%d\n", iTotal);', *MODULE[10:])
        write("rastro_modular.c", ("#include <stdio.h>", *traced_module))
        run([*cc, "-c", "rastro_modular.c", "-o", "rastro_modular.o"])
        run(["gcc", "main.o", "rastro_modular.o", "-o", "rastro_modular"])
        execute("rastro_modular", "40\n100\n", trace="antes=0\ndepois=40\nantes=40\ndepois=100\n")
        # Uma declaração externa noutra unidade não pode ligar ao objeto privado.
        write("privado.c", ("extern int iTotal;", *main_code("  return iTotal;")))
        run([*cc, "-c", "privado.c", "-o", "privado.o"])
        diagnostic = run(["gcc", "privado.o", "pontos.o", "-o", "privado"], check=False)
        if diagnostic.returncode == 0 or "iTotal" not in diagnostic.stderr:
            raise ValueError("Era esperado um diagnóstico de ligação de iTotal.")
        print("15.68: tentativa externa de ligação a iTotal rejeitada e não executada")
    return length, output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    length, output = verify()
    args.output.mkdir(parents=True, exist_ok=True)
    slides = (library(), interface(length), portability(), integrated(output), modular(output), concept_map())
    for number, ((_, filename), slide) in enumerate(zip(MEDIA, slides), 64):
        target = args.output / f"15_{number:02d}_{filename}"
        if target.suffix == ".gif":
            save_gif(target, *slide)
        else:
            slide.save(target, compress_level=9)


if __name__ == "__main__":
    main()

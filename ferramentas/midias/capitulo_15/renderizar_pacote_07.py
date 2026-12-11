#!/usr/bin/env python3
"""Renderiza 15.53–15.63 e confere as transformações e resultados em C89."""
import argparse
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw
from renderizar_pacote_01 import BG, CYAN, GOLD, GREEN, INK, LINE, MUTED, SIZE, VIOLET, font, save_gif
from renderizar_pacote_03 import FunctionSlide, main_code

MEDIA = (
    ("O papel do pré-processador", "papel_preprocessador.png"),
    ("Inclusão de headers", "inclusao_headers.gif"),
    ("Expansão de macros simbólicas", "macros_simbolicas.gif"),
    ("Macros parametrizadas", "macros_parametrizadas.gif"),
    ("Macros e precedência", "macros_precedencia.png"),
    ("Avaliação múltipla em macros", "macros_avaliacao_multipla.gif"),
    ("Macros versus funções", "macros_funcoes.png"),
    ("Compilação condicional", "compilacao_condicional.gif"),
    ("Include guards", "include_guards.gif"),
    ("Operadores # e ##", "operadores_preprocessador.png"),
    ("Macros predefinidas e diretivas", "macros_predefinidas.png"),
)
LEFT = (72, 205, 978, 931)
RIGHT = (1003, 205, 1848, 931)
PROTO = "int iSomar(int iA, int iB);"
HEADER_USE = ("int iExemplo(void)", "{", "  return iSomar(2, 3);", "}")
INCLUDE = '#include "exemplo.h"'
GUARD = ("#ifndef EXEMPLO_H", "#define EXEMPLO_H", PROTO, "#endif")
SYMBOL = ("#define LIMITE 10", "int iValor = LIMITE;", 'char sRotulo[] = "LIMITE";', "int iLIMITE = 1;")
SYMBOL_OUT = ("int iValor = 10;", *SYMBOL[2:])
DOUBLE = "#define DOBRO(x) ((x) * 2)"
DOUBLE_LOOSE = "#define DOBRO(x) x * 2"
DOUBLE_USE = "DOBRO(3 + 1)"
DOUBLE_OUT = "((3 + 1) * 2)"
SQUARE = "#define QUADRADO(x) ((x)*(x))"
SQUARE_USE = "QUADRADO(iValor++)"
SQUARE_UB = "((iValor++)*(iValor++))"
SQUARE_FN = ("int iQuadrado(int iX)", "{", "  return iX * iX;", "}")
FUNCTION_CASE = ("int iValor = 3;", "int iResultado;", "iResultado = iQuadrado(iValor++);")
COND_LEVEL = ("#if NIVEL > 0", "int iNivel = 1;", "#else", "int iNivel = 0;", "#endif")
COND_DEBUG = ("#ifdef DEBUG", "int iDepuracao = 1;", "#endif", "#ifndef DEBUG",
              "int iDepuracao = 0;", "#endif")
STR = "#define TEXTO(x) #x"
PASTE = "#define JUNTA(a,b) a##b"
PRINT = r'  printf("%d\n", {});'


class PreprocessorSlide(FunctionSlide):
    def __init__(self, number):
        self.image = Image.new("RGB", SIZE, BG)
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, 1919, 7), fill=CYAN)
        self.text(72, 49, f"15.{number}  /  FUNDAMENTOS DE C", 25, CYAN, "bold")
        self.text(72, 98, MEDIA[number - 53][0], 61, INK, "bold")
        self.rule(72, 1776, 175)

    def snippet(self, x, y, label, lines, *, width=765, size=31, step=50, active=(), color=CYAN, marks=()):
        self.text(x, y, label, 24, color, "bold")
        top = y + 52
        for i, line in enumerate(lines):
            yy = top + i * step
            if i in active:
                self.draw.rounded_rectangle((x - 12, yy - 5, x + width, yy + size + 5),
                                            radius=8, fill="#244663")
                self.draw.rectangle((x - 12, yy - 4, x - 7, yy + size + 4), fill=color)
            self.code(x, yy, [line], size=size, right=x + width - 6)
        for line_index, start, stop in marks:
            mono = font("mono", size)
            line = lines[line_index]
            left = x + round(mono.getlength(line[:start]))
            right = x + round(mono.getlength(line[:stop]))
            underline = top + line_index * step + size + 2
            self.draw.line((left, underline, right, underline), fill=GOLD, width=3)

    def phase(self, title, notes, *, x=1044, y=332, color=CYAN):
        self.text(x, y, title, 31, color, "bold")
        self.note(x, y + 54, notes, size=27, step=39)

    def result(self, label, value, *, y=756, x=1044, color=GREEN):
        self.slot((x, y, x + 763, y + 115), label, value, color, size=32)


def role(output):
    s = PreprocessorSlide(53)
    s.panel((72, 205, 1848, 430), "Da fonte ao programa em execução")
    stages = ("Fonte", "Pré-processar", "Unidade de", "Compilar", "Ligar", "Executar")
    for index, stage in enumerate(stages):
        x = 104 + index * 288
        color = CYAN if index == 1 else GREEN if index == 5 else LINE
        s.card((x, 321, x + 222, 395), color)
        s.center(x + 111, 334 if index == 2 else 345, stage, 24, INK, "bold")
        if index == 2:
            s.center(x + 111, 363, "tradução", 23, INK, "bold")
        if index < 5:
            s.arrow(x + 232, 358, x + 277, 358, CYAN if index < 2 else MUTED)
    s.panel((72, 460, 978, 931), "Entrada · trecho do fonte")
    s.panel((1003, 460, 1848, 931), "Saída · trecho pré-processado")
    s.snippet(124, 579, "DEFINIÇÃO E USO", SYMBOL[:2], active=(1,))
    s.snippet(1044, 579, "O TOKEN LIMITE FOI SUBSTITUÍDO", SYMBOL_OUT[:1], active=(0,), color=VIOLET)
    s.note(124, 817, ["O pré-processamento prepara os tokens."], size=28)
    s.note(1044, 817, ["Compilado e executado, o exemplo imprime " + output + "."], size=26)
    s.footer("ETAPAS CONCEITUAIS", "O fluxo mostra a ordem das operações. Uma ferramenta pode combinar várias etapas.")
    return s.image


def inclusion(guarded):
    if guarded:
        cases = (
            ((), (), "EXEMPLO_H ausente", "Antes de processar a primeira inclusão.", False),
            ((0,), (0, 1, 2), "Primeira inclusão", "Define EXEMPLO_H e emite o protótipo.", True),
            ((1,), (0,), "Segunda inclusão", "O teste encontra EXEMPLO_H já definido.", True),
            ((1,), (3,), "Corpo ignorado", "A segunda inclusão não emite outro protótipo.", True),
            ((), (), "Uma emissão na unidade", "Outra unidade faz seu próprio pré-processamento.", True),
        )
        times = [3500, 4200, 3900, 3900, 4500]
    else:
        cases = (
            ((), (), "Dois arquivos de entrada", "O header fornece a declaração de iSomar.", False),
            ((0,), (), "Diretiva encontrada", "O pré-processador localiza exemplo.h.", False),
            ((0,), (0,), "Conteúdo incorporado", "O protótipo ocupa o lugar da diretiva.", True),
            ((), (), "Unidade resultante", "A declaração aparece antes da chamada.", True),
        )
        times = [3600, 3500, 3900, 4400]
    frames = []
    for index, (source_active, header_active, title, detail, emitted) in enumerate(cases):
        s = PreprocessorSlide(61 if guarded else 54)
        s.panel(LEFT, "Arquivos de entrada")
        source = (INCLUDE, INCLUDE, *HEADER_USE) if guarded else (INCLUDE, *HEADER_USE)
        s.snippet(124, 318, "fonte.c", source, active=source_active, size=27, step=35)
        s.snippet(124, 608, "exemplo.h", GUARD if guarded else (PROTO,),
                  active=header_active, size=28, step=48, color=VIOLET)
        s.panel(RIGHT, "Pré-processamento · uma unidade")
        s.phase(title, [detail])
        if guarded:
            s.result("ESTADO NESTA UNIDADE", "EXEMPLO_H definido" if emitted else "EXEMPLO_H ausente",
                     y=453, color=VIOLET if emitted else LINE)
        result = (PROTO, *HEADER_USE) if emitted and index == len(cases)-1 else ((PROTO,) if emitted else ())
        s.snippet(1044, 636 if guarded else 550, "SAÍDA SIMPLIFICADA",
                  result, active=(0,) if emitted else (), size=27, step=38, color=VIOLET)
        footer = ("Cada unidade tem seu próprio estado de macros." if guarded else
                  "O protótipo declara a interface. A ligação à implementação ocorre depois da compilação.")
        s.footer("INCLUDE GUARD" if guarded else "INCLUSÃO", footer)
        frames.append(s.image)
    return frames, times


def symbolic():
    cases = (
        ("Definição registrada", ["LIMITE passa a ter a substituição 10."], (0,), False),
        ("Uso localizado", ["A ocorrência de LIMITE é um token isolado."], (1,), False),
        ("Troca de token", ["Entra o token 10 no lugar de LIMITE."], (1,), True),
        ("Trecho resultante", ["A string e o outro identificador são preservados."], (), True),
    )
    frames = []
    for index, (title, notes, active, expanded) in enumerate(cases):
        s = PreprocessorSlide(55)
        s.panel(LEFT, "Código original")
        marks = ((1, 13, 19),) if index in (1, 2) else ()
        s.snippet(124, 344, "fonte.c", SYMBOL, active=active, marks=marks)
        s.panel(RIGHT, "Pré-processamento · substituição")
        s.phase(title, notes)
        s.snippet(1044, 524, "SAÍDA SIMPLIFICADA", SYMBOL_OUT if index == 3 else SYMBOL_OUT[:1] if expanded else (),
                  active=(0,) if expanded else (), color=VIOLET, marks=((0, 13, 15),) if expanded else ())
        s.footer("MACRO SIMBÓLICA", "A macro fornece tokens. O objeto iValor será definido pela declaração resultante.")
        frames.append(s.image)
    return frames, [3400, 3500, 3600, 4700]


def parameterized(output):
    cases = (
        ("PRÉ-PROCESSAMENTO", "Argumento identificado", "A sequência 3 + 1 ocupa o lugar de x."),
        ("PRÉ-PROCESSAMENTO", "Substituir o parâmetro", "Os tokens do argumento entram entre parênteses."),
        ("PRÉ-PROCESSAMENTO", "Expressão expandida", "A expressão segue para a compilação."),
        ("EXECUÇÃO", "Avaliar a expressão", "A soma 3 + 1 é o operando da multiplicação."),
    )
    frames = []
    for index, (phase, title, detail) in enumerate(cases):
        s = PreprocessorSlide(56)
        s.panel(LEFT, "Definição e uso no código-fonte")
        marks = ((2, 6, 11),) if index == 0 else ((0, DOUBLE.rindex("x"), DOUBLE.rindex("x") + 1),)
        s.snippet(124, 344, "MACRO", (DOUBLE, "", DOUBLE_USE),
                  active=(2,) if index == 0 else (0,), marks=marks)
        s.result("TOKENS DO ARGUMENTO", "3 + 1", x=124, y=650, color=CYAN)
        s.panel(RIGHT, phase)
        s.phase(title, [detail], color=GREEN if index == 3 else CYAN)
        if index:
            s.snippet(1044, 532, "MODELO DE SUBSTITUIÇÃO" if index == 1 else "EXPANSÃO",
                      (DOUBLE_OUT,), active=(0,), color=VIOLET, marks=((0, 2, 7),) if index == 1 else ())
        if index == 3:
            s.result("SAÍDA DO EXEMPLO", output)
        s.footer("ARGUMENTO DA MACRO", "No pré-processamento, o argumento entra como tokens. A avaliação pertence à expressão C resultante.")
        frames.append(s.image)
    return frames, [3500, 3700, 3800, 4400]


def precedence(outputs):
    s = PreprocessorSlide(57)
    for box, title, definition, expansion, result, notes, color in (
        (LEFT, "Sem proteger o argumento", DOUBLE_LOOSE, "3 + 1 * 2", outputs[0],
         ["O * agrupa 1 e 2 primeiro.", "O 3 fica fora da multiplicação."], GOLD),
        (RIGHT, "Com parênteses", DOUBLE, DOUBLE_OUT, outputs[1],
         ["A soma inteira é o operando de *.", "O produto usa o valor 4."], CYAN),
    ):
        s.panel(box, title)
        x = box[0] + 43
        s.snippet(x, 318, "DEFINIÇÃO E INVOCAÇÃO",
                  (definition, DOUBLE_USE), size=31, active=(1,), color=color)
        s.snippet(x, 506, "EXPANSÃO", (expansion,), size=36, active=(0,), color=color)
        s.note(x, 641, notes, size=27, step=39)
        s.result("RESULTADO EM EXECUÇÃO", result, x=x, y=777, color=color)
    s.footer("PRECEDÊNCIA", "Parênteses controlam o agrupamento. Um parâmetro repetido ainda pode levar a avaliações múltiplas.")
    return s.image


def multiple(result):
    cases = (
        ("Argumento com efeito colateral", "O argumento contém a operação iValor++.", "", None),
        ("Primeiro lugar no modelo", "Primeira ocorrência de x substituída no esquema.", "((iValor++)*(x))", None),
        ("Segundo lugar no modelo", "A expansão repete os mesmos tokens.", SQUARE_UB, None),
        ("Comportamento indefinido", "Duas modificações entre pontos de sequência.", SQUARE_UB, None),
        ("Alternativa válida com função", "Uma avaliação do argumento antes da chamada.", SQUARE_UB, result),
    )
    frames = []
    for index, (title, note, expansion, valid) in enumerate(cases):
        s = PreprocessorSlide(58)
        s.panel(LEFT, "Macro · expansão ilustrada")
        s.snippet(124, 320, "DEFINIÇÃO E USO", (SQUARE, SQUARE_USE), active=(1,), size=32)
        if expansion:
            s.snippet(124, 524, "ESQUEMA PARCIAL" if index == 1 else "EXPANSÃO COMPLETA", (expansion,),
                      active=(0,), color=GOLD, marks=((0, 2, 10),) if index == 1 else ((0, 2, 10), (0, 13, 21)))
        if index >= 3:
            s.note(124, 695, ["Comportamento indefinido.",
                               "Exemplo não executado."], GOLD, size=28)
        else:
            s.note(124, 695, ["A ordem do esquema é didática.",
                               "Ela não indica ordem de avaliação."], size=27)
        s.panel(RIGHT, "Do argumento para a alternativa")
        s.phase(title, [note], color=GREEN if valid else GOLD if index == 3 else CYAN)
        if valid:
            s.snippet(1044, 447, "TRECHOS DA ALTERNATIVA EM C89",
                      (*SQUARE_FN, "", *FUNCTION_CASE), size=24, step=32)
            s.result("ESTADO FINAL OBSERVADO", valid, y=796)
        s.footer("EFEITO COLATERAL", "Argumentos de macro viram tokens. Na chamada válida, iX recebe o valor 3 antes da execução do corpo.")
        frames.append(s.image)
    return frames, [3500, 3500, 3700, 4700, 5700]


def versus(result):
    s = PreprocessorSlide(59)
    s.panel(LEFT, "Macro · substituição de tokens")
    s.panel(RIGHT, "Função · parâmetro recebe um valor")
    s.snippet(124, 331, "DEFINIÇÃO E USO", (SQUARE, "QUADRADO(3 + 1)"), size=34, active=(1,))
    s.snippet(124, 553, "EXPANSÃO", ("((3 + 1)*(3 + 1))",), size=36, active=(0,), color=VIOLET)
    s.snippet(1044, 331, "DEFINIÇÃO E CHAMADA", (*SQUARE_FN, "", "iQuadrado(3 + 1)"),
              size=29, step=40, active=(5,))
    s.note(124, 697, ["O argumento aparece em dois lugares."], size=28)
    s.note(1044, 697, ["3 + 1 é avaliado. O parâmetro iX recebe 4."], size=28)
    s.result("VALOR DA EXPRESSÃO", result, x=124)
    s.result("VALOR RETORNADO", result)
    s.footer("MECANISMOS", "O desempenho depende do contexto e da implementação, que pode otimizar uma chamada.")
    return s.image


def conditional():
    cases = (
        ("NIVEL=1 · DEBUG ausente", "Configuração recebida", "O teste #if usa o valor de NIVEL.", (), (), ()),
        ("NIVEL=1 · DEBUG ausente", "Ramo verdadeiro", "1 > 0 seleciona a primeira declaração.", (1,), (4,), (1, 0)),
        ("NIVEL=0 · DEBUG ausente", "Ramo alternativo", "0 > 0 é falso. Entra o ramo #else.", (3,), (4,), (0, 0)),
        ("NIVEL=0 · DEBUG=0", "DEBUG está definido", "Mesmo com valor 0, passa em #ifdef.", (3,), (1,), (0, 1)),
        ("NIVEL=0 · DEBUG ausente", "DEBUG está ausente", "Agora #ifndef passa e #ifdef falha.", (3,), (4,), (0, 0)),
        ("NIVEL=1 · DEBUG=0", "Síntese · testes independentes", "O primeiro testa valor. Os outros testam definição.",
         (1,), (1,), (1, 1)),
    )
    frames = []
    for config, title, note, level_active, debug_active, selected in cases:
        s = PreprocessorSlide(60)
        s.panel(LEFT, "Fonte fixa · diretivas e ramos")
        s.snippet(124, 313, "TESTE DE VALOR", COND_LEVEL, size=27, step=39, active=level_active)
        s.snippet(124, 589, "TESTES DE DEFINIÇÃO", COND_DEBUG, size=27, step=43, active=debug_active, color=VIOLET)
        s.panel(RIGHT, "Configuração do pré-processamento")
        s.result("MACROS DESTA TRADUÇÃO", config, y=322, color=CYAN)
        s.phase(title, [note], y=478)
        s.snippet(1044, 660, "SAÍDA SIMPLIFICADA", (f"int iNivel = {selected[0]};",
                  f"int iDepuracao = {selected[1]};") if selected else (),
                  active=(0, 1) if selected else (), color=VIOLET)
        s.footer("SELEÇÃO DE FONTE", "Cada configuração é uma nova tradução. Só os trechos selecionados seguem para a compilação.")
        frames.append(s.image)
    return frames, [3400, 3900, 3900, 4400, 4400, 4600]


def operators():
    s = PreprocessorSlide(62)
    for box, title, definition, use, value, notes, color in (
        (LEFT, "# · stringificação", STR, "TEXTO(ola)", '"ola"',
         ["O argumento fornece a grafia para a string.", "Aqui, o resultado é um literal entre aspas."], CYAN),
        (RIGHT, "## · concatenação de tokens", PASTE, "JUNTA(i,Valor)", "iValor",
         ["Os tokens i e Valor formam um só token.", "O resultado precisa ser um token válido."], VIOLET),
    ):
        x = box[0] + 43
        s.panel(box, title)
        s.snippet(x, 336, "DEFINIÇÃO E USO", (definition, use), active=(1,), color=color)
        s.result("RESULTADO DO PRÉ-PROCESSAMENTO", value, x=x, y=556, color=color)
        s.note(x, 719, notes, size=27, step=41)
    s.footer("OPERADORES DE MACRO", "Nessas posições, # e ## usam os tokens do argumento sem expandi-lo primeiro.")
    return s.image


def predefined():
    s = PreprocessorSlide(63)
    s.panel(LEFT, "Macros predefinidas")
    s.panel(RIGHT, "Diretivas e seus efeitos")
    s.text(124, 318, "MACRO", 23, CYAN, "bold")
    s.text(327, 318, "EXEMPLO", 23, CYAN, "bold")
    s.text(666, 318, "NATUREZA", 23, CYAN, "bold")
    rows = (
        ("__FILE__", '"fonte.c"', "Nome do arquivo", "String"),
        ("__LINE__", "12", "Linha corrente", "Inteiro decimal"),
        ("__DATE__", '"Dec 11 2026"', "Data da tradução", "String"),
        ("__TIME__", '"15:04:09"', "Hora da tradução", "String"),
        ("__STDC__", "1", "C conforme", "Inteiro decimal"),
    )
    for i, (macro, sample, kind, detail) in enumerate(rows):
        y = 365 + 98 * i
        s.card((112, y, 941, y + 82))
        s.text(124, y + 24, macro, 27, CYAN, "mono")
        s.text(327, y + 24, sample, 27, INK, "mono")
        s.text(666, y + 13, kind, 25, INK)
        s.text(666, y + 47, detail, 21, MUTED)
    s.note(124, 868, ["Arquivo, linha, data e hora ilustrativos."], size=25)
    s.snippet(1044, 325, "REMOVER UMA DEFINIÇÃO", ("#undef LIMITE",), active=(0,), color=VIOLET)
    s.note(1044, 450, ["Remove a definição atual de LIMITE, se existir."], size=27)
    s.rule(1044, 760, 544)
    s.snippet(1044, 579, "EXIGIR UM DIAGNÓSTICO", ("#error Configuracao invalida",),
              active=(0,), color=GOLD)
    s.note(1044, 713, ["Se processada, a diretiva exige diagnóstico.",
                       "O texto produzido depende da implementação."], size=27, step=41)
    s.footer("ANSI C89", "__STDC__ vale 1 em implementação conforme. Os valores dependentes do contexto acima são exemplos.")
    return s.image


def verify():
    """Valida recortes de pré-processamento, programas e o diagnóstico de #error."""
    cc = ["gcc", "-std=c89", "-pedantic-errors", "-Wall", "-Wextra", "-Werror"]
    env = {**os.environ, "LC_ALL": "C"}
    outputs = {}
    with TemporaryDirectory() as temp:
        directory = Path(temp)

        def write(path, lines):
            (directory / path).write_text("\n".join((*lines, "")), encoding="utf-8")

        def run(args, *, check=True):
            return subprocess.run(args, cwd=directory, env=env, check=check, capture_output=True,
                                  text=True, timeout=15)

        def preprocess(label, source, expected, flags=()):
            write("fonte.c", source)
            actual = run([*cc, *flags, "-E", "-P", "fonte.c"]).stdout
            normalized = [" ".join(line.split()) for line in actual.splitlines() if line.strip()]
            if normalized != [" ".join(line.split()) for line in expected]:
                raise ValueError(f"{label}: saída de -E inesperada: {actual!r}")
            print(f"{label}: gcc -E -P {flags!r} → {normalized!r}")

        def execute(label, source, expected):
            write("fonte.c", ("#include <stdio.h>", *source))
            run([*cc, "fonte.c", "-o", "exemplo"])
            result = run(["./exemplo"])
            if result.stdout != expected + "\n" or result.stderr:
                raise ValueError(f"{label}: stdout={result.stdout!r}, stderr={result.stderr!r}")
            outputs[label] = result.stdout.rstrip("\n")
            print(f"{label}: status 0, stdout={result.stdout!r}")

        preprocess("15.53", SYMBOL[:2], SYMBOL_OUT[:1])
        execute("15.53", (*SYMBOL[:2], *main_code(PRINT.format("iValor"))), "10")

        write("exemplo.h", (PROTO,))
        preprocess("15.54", (INCLUDE, *HEADER_USE), (PROTO, *HEADER_USE))
        implementation = "int iSomar(int iA, int iB) { return iA + iB; }"
        execute("15.54", (INCLUDE, *HEADER_USE, implementation, *main_code(PRINT.format("iExemplo()"))), "5")

        preprocess("15.55", SYMBOL, SYMBOL_OUT)
        execute("15.55", (*SYMBOL, *main_code(r'  printf("%d %s %d\n", iValor, sRotulo, iLIMITE);')), "10 LIMITE 1")

        for label, macro, expanded, expected in (("15.56", DOUBLE, DOUBLE_OUT, "8"),
                                                 ("15.57a", DOUBLE_LOOSE, "3 + 1 * 2", "5"),
                                                 ("15.57b", DOUBLE, DOUBLE_OUT, "8")):
            preprocess(label, (macro, DOUBLE_USE), (expanded,))
            execute(label, (macro, *main_code(PRINT.format(DOUBLE_USE))), expected)

        preprocess("15.58 UB · só expansão", (SQUARE, SQUARE_USE), (SQUARE_UB,))
        execute("15.58 função", (*SQUARE_FN, *main_code(
                *("  " + line for line in FUNCTION_CASE), r'  printf("%d %d\n", iResultado, iValor);')), "9 4")

        macro_use = "QUADRADO(3 + 1)"
        preprocess("15.59", (SQUARE, macro_use), ("((3 + 1)*(3 + 1))",))
        execute("15.59", (SQUARE, *SQUARE_FN, *main_code(
            r'  printf("%d %d\n", QUADRADO(3 + 1), iQuadrado(3 + 1));')), "16 16")

        for flags, level, debug in ((("-DNIVEL=1",), 1, 0), (("-DNIVEL=0",), 0, 0),
                                     (("-DNIVEL=0", "-DDEBUG=0"), 0, 1),
                                     (("-DNIVEL=1", "-DDEBUG=0"), 1, 1)):
            prefix = ("#define NIVEL " + str(level),) + (("#define DEBUG 0",) if debug else ())
            preprocess("15.60", (*COND_LEVEL, *COND_DEBUG),
                       (f"int iNivel = {level};", f"int iDepuracao = {debug};"), flags)
            execute(f"15.60 {flags!r}", (*prefix, *COND_LEVEL, *COND_DEBUG,
                    *main_code(r'  printf("%d %d\n", iNivel, iDepuracao);')), f"{level} {debug}")

        write("exemplo.h", GUARD)
        preprocess("15.61 duas inclusões", (INCLUDE, INCLUDE, *HEADER_USE), (PROTO, *HEADER_USE))
        preprocess("15.61 outra unidade", (INCLUDE,), (PROTO,))
        execute("15.61", (INCLUDE, INCLUDE, *HEADER_USE, implementation,
                          *main_code(PRINT.format("iExemplo()"))), "5")

        preprocess("15.62", (STR, PASTE, "TEXTO(ola)", "JUNTA(i,Valor)"), ('"ola"', "iValor"))
        execute("15.62", (STR, PASTE, "int iValor = 7;", *main_code(
            r'  printf("%s %d\n", TEXTO(ola), JUNTA(i,Valor));')), "ola 7")

        predefined_source = ("const char *sArquivo = __FILE__;", "int iLinha = __LINE__;",
                             "const char *sData = __DATE__;", "const char *sHora = __TIME__;",
                             "int iConforme = __STDC__;", "#define LIMITE 10", "#undef LIMITE",
                             "#ifdef LIMITE", "#error LIMITE ainda definido", "#endif")
        write("fonte.c", predefined_source)
        actual = run([*cc, "-E", "-P", "fonte.c"]).stdout
        expected = (r'const char \*sArquivo = "fonte\.c";\s+int iLinha = 2;\s+'
                    r'const char \*sData = "[A-Z][a-z]{2} [ 0-9][0-9] [0-9]{4}";\s+'
                    r'const char \*sHora = "[0-9]{2}:[0-9]{2}:[0-9]{2}";\s+int iConforme = 1;\s*')
        if not re.fullmatch(expected, actual):
            raise ValueError(actual)
        print("15.63: cinco expansões e #undef verificados (data e hora variáveis)")
        execute("15.63", (*predefined_source, *main_code(PRINT.format("iConforme"))), "1")
        write("fonte.c", ("#error Configuracao invalida",))
        diagnostic = run([*cc, "-E", "-P", "fonte.c"], check=False)
        if diagnostic.returncode == 0 or "#error" not in diagnostic.stderr:
            raise ValueError(diagnostic.stderr)
        print("15.63: diagnóstico de #error no pré-processamento, sem gerar executável")
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    outputs = verify()
    args.output.mkdir(parents=True, exist_ok=True)
    result, final = outputs["15.58 função"].split()
    slides = (role(outputs["15.53"]), inclusion(False), symbolic(), parameterized(outputs["15.56"]),
              precedence((outputs["15.57a"], outputs["15.57b"])),
              multiple(f"iResultado = {result}  /  iValor = {final}"),
              versus(outputs["15.59"].split()[0]), conditional(), inclusion(True), operators(), predefined())
    for number, ((_, filename), slide) in enumerate(zip(MEDIA, slides), 53):
        path = args.output / f"15_{number:02d}_{filename}"
        if path.suffix == ".gif":
            save_gif(path, *slide)
        else:
            slide.save(path, compress_level=9)


if __name__ == "__main__":
    main()

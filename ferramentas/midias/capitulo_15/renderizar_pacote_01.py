#!/usr/bin/env python3
"""Renderiza e verifica os exemplos do piloto 15.01–15.10."""
import argparse
from functools import cache
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

SIZE = (1920, 1080)
BG, PANEL, INSET = "#0b1424", "#122138", "#0b192b"
INK, MUTED, LINE = "#f3f7ff", "#b7c8df", "#385674"
CYAN, VIOLET, GREEN, GOLD, RED = "#76dff5", "#caafff", "#83e9bb", "#ffdb87", "#ffada9"
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
FONT_FILES = {"sans": "DejaVuSans.ttf", "bold": "DejaVuSans-Bold.ttf", "mono": "DejaVuSansMono.ttf"}
TITLES = [
    "Anatomia de um programa C", "Fluxo inicial de execução", "Elementos léxicos",
    "Instruções, expressões e blocos", "Comentários e organização",
    "Declaração e definição", "Inicialização e atribuição",
    "Variáveis não inicializadas", "Literais e constantes", "Constantes simbólicas",
]
NAMES = [
    "anatomia_programa.png", "fluxo_execucao.gif", "elementos_lexicos.png",
    "instrucoes_expressoes_blocos.png", "comentarios_organizacao.png",
    "declaracao_definicao.png", "inicializacao_atribuicao.gif",
    "variaveis_nao_inicializadas.png", "literais_constantes.png",
    "constantes_simbolicas.png",
]
DEMO = [
    "#include <stdio.h>", "", "int main(void)", "{", "  int iValor = 10;",
    r'  printf("%d\n", iValor);', "  return 0;", "}",
]
COMPACT = [DEMO[0], "", "int main(void){", "  int iValor=10;",
           r'  printf("%d\n",iValor);', "  return 0;}"]
COMMENTED = DEMO[:5] + ["", "  /* Exibe o valor inicial. */"] + DEMO[5:]
INIT = ["int main(void)", "{", "  int iValor = 10;", "", "  iValor = 20;", "", "  /* fim do trecho */", "}"]
BLOCK = ["{", "  int iValor = 2;", "  iValor = iValor + 3;", "}"]
USED = r'printf("%d\n", iValor);'
EXTERN = "extern int iTotal;"
DEFINITION = "int iTotal = 10;"
MACRO = "#define LIMITE 10"
CONST = "  const int iLimite = 10;"
MACRO_USE = r'  printf("%d\n", LIMITE);'
CONST_USE = r'  printf("%d\n", iLimite);'
TOKEN = re.compile(r'/\*.*?\*/|"(?:\\.|[^"\\])*"|\b(?:int|void|return|extern|const)\b|\b\d+(?:\.\d+)?\b|#[a-z]+')
LEFT, RIGHT = (72, 210, 990, 927), (1020, 210, 1848, 927)
HALVES = ((72, 210, 943, 837), (977, 210, 1848, 837))


@cache
def font(kind, size):
    return ImageFont.truetype(str(FONT_DIR / FONT_FILES[kind]), size)


class Slide:
    def __init__(self, number):
        self.image = Image.new("RGB", SIZE, BG)
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, 1919, 7), fill=CYAN)
        self.text(72, 49, f"15.{number:02d}  /  FUNDAMENTOS DE C", 25, CYAN, "bold")
        self.text(72, 99, TITLES[number - 1], 63, INK, "bold")
        self.rule(72, 1776, 179)

    def text(self, x, y, value, size=31, color=INK, kind="sans"):
        f = font(kind, size)
        bounds = self.draw.textbbox((x, y), value, font=f, anchor="lt")
        if bounds[2] > SIZE[0] - 28 or bounds[3] > SIZE[1] - 20:
            raise ValueError(f"Texto fora da margem: {value!r} @ {x}, {y}")
        self.draw.text((x, y), value, font=f, fill=color, anchor="lt")

    def rule(self, left, width, y, color=LINE):
        self.draw.line((left, y, left + width, y), fill=color, width=2)

    def panel(self, box, title, color=CYAN):
        x, y, r, _ = box
        self.draw.rounded_rectangle(box, radius=25, fill=PANEL, outline=LINE, width=2)
        self.text(x + 34, y + 30, title, 29, color, "bold")
        self.rule(x + 34, r - x - 68, y + 83)

    def card(self, box, color=LINE):
        self.draw.rounded_rectangle(box, radius=17, fill=INSET, outline=color, width=2)

    def footer(self, label, value, color=CYAN):
        self.card((72, 956, 1848, 1017))
        self.text(99, 974, label, 24, color, "bold")
        x = 128 + round(font("bold", 24).getlength(label))
        self.text(x, 975, value, 25)

    def code(self, x, y, lines, *, size=35, step=59, highlight=None, numbers=False, right=None,
             token_pattern=TOKEN, token_colors=None):
        f = font("mono", size)
        for i, line in enumerate(lines):
            top = y + i * step
            if right is not None and f.getlength(line) > right - x:
                raise ValueError(f"Linha excede painel: {line!r}")
            if i == highlight:
                self.draw.rounded_rectangle((x - 16, top - 11, right, top + size + 10),
                                            radius=9, fill="#244663")
                self.draw.rectangle((x - 16, top - 7, x - 11, top + size + 5), fill=CYAN)
            if numbers:
                self.text(x - 55, top + 4, str(i + 1).rjust(2), 25, MUTED, "mono")
            self.code_line(x, top + round(size * 0.8), line, f, token_pattern, token_colors)

    def code_line(self, x, baseline, line, f, token_pattern, token_colors):
        def draw_span(value, offset, color):
            self.draw.text((x + f.getlength(line[:offset]), baseline), value,
                           font=f, fill=color, anchor="ls")

        start = 0
        for match in token_pattern.finditer(line):
            draw_span(line[start:match.start()], start, INK)
            token = match[0]
            if token_colors is not None:
                color = token_colors[token]
            elif token.startswith("/*"):
                color = GREEN
            elif token.startswith('"') or token[0].isdigit():
                color = GOLD
            elif token.startswith("#"):
                color = VIOLET
            else:
                color = CYAN
            draw_span(token, match.start(), color)
            start = match.end()
        draw_span(line[start:], start, INK)

    def note(self, x, y, lines, color=MUTED, size=30, step=44):
        for i, line in enumerate(lines):
            self.text(x, y + i * step, line, size, color)


def anatomy(output):
    s = Slide(1)
    s.panel(LEFT, "Código C89 com numeração de linhas")
    s.panel(RIGHT, "Partes do programa")
    s.code(184, 339, DEMO, numbers=True)
    rows = [
        ("1", "Inclusão", "Disponibiliza as declarações de <stdio.h>."),
        ("3", "Assinatura de main", "Retorna int e não recebe argumentos."),
        ("4–8", "Bloco", "As chaves delimitam o corpo de main."),
        ("5", "Declaração", "Define iValor e o inicializa com 10."),
        ("6", "Chamada", "printf escreve 10 e uma quebra de linha."),
        ("7", "Retorno", "Encerra main com status de sucesso."),
    ]
    for i, (lineno, label, note) in enumerate(rows):
        y = 319 + i * 94
        s.card((1053, y, 1152, y + 62))
        s.text(1067, y + 17, lineno, 25, CYAN, "mono")
        s.text(1176, y, label, 29, INK, "bold")
        s.text(1176, y + 39, note, 24, MUTED)
    s.footer("SAÍDA OBSERVADA", f"{output}", GREEN)
    return s.image


def flow(output):
    frames = []
    states = [
        (2, "Entrada em main", "A execução começa em main.", ""),
        (4, "Inicialização", "iValor recebe seu valor inicial, 10.", ""),
        (5, "Chamada de printf", "A chamada é o próximo passo.", ""),
        (5, "Saída de printf", "O terminal recebe 10 e uma quebra de linha.", output),
        (6, "Término", "return 0 encerra main com sucesso.", output),
    ]
    for index, (active, title, explanation, terminal) in enumerate(states):
        s = Slide(2)
        s.panel(LEFT, "Código C89")
        s.panel((1020, 210, 1848, 605), "Terminal")
        s.panel((1020, 635, 1848, 927), "Fluxo de execução", VIOLET)
        s.code(184, 339, DEMO, numbers=True, highlight=active, right=949)
        s.card((1060, 331, 1808, 552))
        if terminal:
            s.text(1100, 384, terminal, 64, GREEN, "mono")
        else:
            s.draw.rectangle((1100, 386, 1104, 442), fill=CYAN)
        s.text(1056, 748, title, 38, CYAN, "bold")
        s.text(1056, 815, explanation, 29)
        notes = {
            0: "Início de um novo ciclo. O terminal está vazio.",
            4: "Fim do programa. O próximo ciclo começa com o terminal vazio.",
        }
        s.footer("LEITURA DA ANIMAÇÃO", notes.get(index, "A linha ativa está marcada no painel de código."))
        frames.append(s.image)
    return frames, [3000, 2700, 2500, 2800, 3600]


def lexical():
    s = Slide(3)
    s.panel(LEFT, "Fragmento de código")
    s.panel(RIGHT, "Categorias e exemplos")
    tokens = {
        "int": CYAN, "iValor": GREEN, "printf": GREEN, "10": GOLD, r'"%d\n"': GOLD,
        "=": VIOLET, "(": MUTED, ")": MUTED, ",": MUTED, ";": MUTED,
    }
    token_pattern = re.compile("|".join(re.escape(t) for t in tokens))
    s.note(109, 346, ["A legenda identifica os tokens do fragmento."])
    s.code(109, 501, [DEMO[4].strip(), USED], size=40, step=91, right=944,
           token_pattern=token_pattern, token_colors=tokens)
    s.note(109, 749, ["Espaços separam tokens quando necessário.", "A string entre aspas é um único token."], size=29)
    rows = [
        ("Palavra reservada", "int", CYAN),
        ("Identificador", "iValor    printf", GREEN),
        ("Literal", r'10    "%d\n"', GOLD),
        ("Operador de atribuição", "=", VIOLET),
        ("Pontuador", "(    )    ,    ;", MUTED),
    ]
    for i, (label, sample, color) in enumerate(rows):
        y = 328 + 112 * i
        s.text(1057, y, label, 31, color, "bold")
        s.text(1057, y + 46, sample, 35, INK, "mono")
        s.rule(1057, 747, y + 92)
    return s.image


def expressions():
    s = Slide(4)
    s.panel(LEFT, "Fragmento de código")
    s.panel(RIGHT, "Limites sintáticos")
    x, y, size, step = 153, 426, 36, 81
    cell = font("mono", size).getlength(" ")
    s.draw.rounded_rectangle((111, 390, 947, 774), 20, outline=CYAN, width=3)
    line_y = y + step * 2
    line = BLOCK[2]
    left = len(line) - len(line.lstrip())
    end = len(line)
    plus = line.index("iValor + 3")
    for l, r, top, bottom, color in [
        (left, end, 23, 58, GREEN),
        (left, end - 1, 15, 49, VIOLET),
        (plus, end - 1, 7, 40, GOLD),
    ]:
        s.draw.rounded_rectangle((x + l * cell - 4, line_y - top, x + r * cell, line_y + bottom),
                                 6, outline=color, width=2)
    s.code(x, y, BLOCK, size=size, step=step)
    for i, (name, example, color) in enumerate([
        ("Expressão de soma", "iValor + 3", GOLD),
        ("Expressão de atribuição", "iValor = iValor + 3", VIOLET),
        ("Instrução de expressão", "iValor = iValor + 3;", GREEN),
        ("Bloco", "{ … }", CYAN),
    ]):
        y = 326 + 132 * i
        s.draw.rounded_rectangle((1057, y, 1076, y + 80), radius=5, fill=color)
        s.text(1098, y, name, 31, color, "bold")
        s.text(1098, y + 45, example, 33, INK, "mono")
    s.footer("C89", "Declaração e instrução são elementos distintos em C89. A instrução de expressão termina em ; e o bloco termina em }.")
    return s.image


def comments(output):
    s = Slide(5)
    for box, title, program in zip(HALVES, ("Código compacto", "Código organizado"), (COMPACT, COMMENTED)):
        x = box[0]
        s.panel(box, title)
        s.code(x + 40, 324, program, size=32, step=45, right=box[2] - 34)
        if program is COMMENTED:
            s.note(x + 40, 785, ["O comentário descreve a ação e não é executado."], size=27)
    s.footer("SAÍDA OBSERVADA EM AMBOS", output, GREEN)
    return s.image


def declarations():
    s = Slide(6)
    s.panel(LEFT, "Declarações nos dois arquivos")
    s.panel(RIGHT, "Objetos representados")
    for i, (label, snippet, meaning) in enumerate([
        ("uso.c  /  dentro de um bloco", "int iValor;", "Declara e define um objeto local."),
        ("uso.c  /  escopo de arquivo", EXTERN, "Só declara iTotal neste exemplo."),
        ("total.c  /  escopo de arquivo", DEFINITION, "Declara e define o objeto iTotal."),
    ]):
        y = 320 + 188 * i
        s.text(107, y, label, 24, MUTED, "bold")
        s.code(107, y + 42, [snippet], size=34)
        s.text(107, y + 96, meaning, 29)
        if i < 2:
            s.rule(107, 848, y + 144)
    s.card((1058, 331, 1810, 532))
    s.text(1090, 361, "iValor", 40, CYAN, "mono")
    s.note(1090, 431, ["Objeto local declarado sem inicializador.", "O fragmento não lê seu valor."], size=27)
    s.card((1058, 566, 1810, 874), VIOLET)
    s.text(1090, 597, "iTotal", 40, VIOLET, "mono")
    s.text(1720, 597, "10", 40, GREEN, "mono")
    s.note(1090, 680, ["O objeto definido em total.c é o mesmo", "referido pela declaração extern em uso.c.", "extern antecipa um tópico posterior."], size=28)
    s.footer("REGRA", "Toda definição também é uma declaração. Uma declaração pode apenas referir-se a um objeto.")
    return s.image


def initialization():
    frames = []
    states = [
        (0, "Antes da definição", "—", "O traço marca a etapa anterior à definição."),
        (2, "Inicialização", "10", "A definição dá ao objeto seu valor inicial."),
        (4, "Atribuição prestes a ocorrer", "10", "O valor ainda é 10."),
        (4, "Atribuição concluída", "20", "O valor do mesmo objeto passa a ser 20."),
        (None, "Síntese", "20", "Inicialização: 10   •   Atribuição posterior: 20"),
    ]
    for i, (active, label, value, note) in enumerate(states):
        s = Slide(7)
        s.panel(LEFT, "Trecho de main em C89")
        s.panel(RIGHT, "Modelo abstrato do objeto")
        s.code(135, 352, INIT,
               highlight=active, right=951)
        s.card((1060, 352, 1808, 684), LINE if i == 0 else CYAN)
        s.text(1101, 392, "iValor", 39, CYAN, "mono")
        s.text(1101, 517, value, 102, MUTED if i == 0 else GREEN, "mono")
        s.text(1061, 732, label, 38, VIOLET, "bold")
        s.text(1061, 801, note, 29)
        footers = {
            0: "Reinício do ciclo. A caixa reserva a posição do objeto no diagrama.",
            4: "A repetição volta ao estado anterior à definição.",
        }
        s.footer("MODELO", footers.get(i, "A posição da caixa identifica o mesmo objeto ao longo da execução."))
        frames.append(s.image)
    return frames, [3300, 3200, 2900, 3000, 4000]


def uninitialized(output):
    s = Slide(8)
    for box, title, decl, color, value, details in [
        (HALVES[0], "Leitura perigosa", "int iValor;", RED, "indeterminado",
         ["A tentativa de leitura é perigosa.", "Exemplo ilustrativo, sem execução."]),
        (HALVES[1], "Leitura válida", "int iValor = 0;", GREEN, "0",
         [f"Saída observada no terminal: {output}", "A leitura usa o valor inicializado."]),
    ]:
        x = box[0]
        s.panel(box, title, color)
        s.code(x + 38, 332, [decl, USED], size=34, step=66)
        s.card((x + 38, 515, box[2] - 38, 643), color)
        s.text(x + 62, 537, "iValor  /  automático local", 24, MUTED, "mono")
        s.text(x + 62, 579, value, 34, color, "bold")
        s.note(x + 38, 700, details, size=28)
    s.footer("ESCOPO DA REGRA", "Objetos com duração de armazenamento estática são inicializados mesmo sem inicializador explícito.")
    return s.image


def literals():
    s = Slide(9)
    for i, (title, expr, typ, representation, color) in enumerate([
        ("Constante inteira", "42", "int", "Valor inteiro: 42", CYAN),
        ("Constante de ponto flutuante", "3.5", "double", "Valor de ponto flutuante: 3.5", VIOLET),
        ("Constante de caractere", "'A'", "int", "Valor de 'A' no conjunto de execução.", GOLD),
        ("Literal de string", '"A"', "array de char (char[2])", r"[ 'A' ][ '\0' ]", GREEN),
    ]):
        x, y = (72, 977)[i % 2], (210, 609)[i // 2]
        s.panel((x, y, x + 871, y + 365), title, color)
        s.text(x + 36, y + 104, expr, 73, color, "mono")
        s.text(x + 37, y + 207, typ, 30, INK, "bold")
        s.card((x + 35, y + 266, x + 835, y + 335))
        s.text(x + 55, y + 288, representation, 29, MUTED, "mono" if i == 3 else "sans")
        if i == 3:
            s.text(x + 361, y + 289, "terminador nulo", 26, GREEN)
    return s.image


def symbolic(output):
    s = Slide(10)
    texts = [
        ("Macro simbólica", MACRO, MACRO_USE.strip(), "Substituição no pré-processamento",
         MACRO_USE.replace("LIMITE", "10").strip(), "Expansão ilustrativa. A macro não é um objeto."),
        ("Objeto qualificado com const", CONST.strip(), CONST_USE.strip(), "Objeto no modelo abstrato",
         "iLimite  |  const int  |  10", "printf lê o valor do objeto."),
    ]
    for box, (title, decl, use, label, model, note) in zip(HALVES, texts):
        x = box[0]
        s.panel(box, title)
        s.code(x + 38, 323, [decl, "", use], size=32, step=53, right=box[2] - 36)
        s.card((x + 36, 541, box[2] - 36, 723))
        s.text(x + 61, 572, label, 27, VIOLET, "bold")
        s.code(x + 61, 640, [model], size=31)
        s.text(x + 39, 771, note, 27, MUTED)
    s.text(74, 877, "Em C89, const por si só não torna o objeto uma expressão constante inteira.", 30)
    s.footer("SAÍDA OBSERVADA EM AMBOS", output, GREEN)
    return s.image


def compile_examples():
    def program(body, header="#include <stdio.h>"):
        return [header, "", "int main(void)", "{", *body, "  return 0;", "}"]

    cases = {
        "15.01 / 15.02": ([DEMO], "10\n"),
        "15.03": ([program(DEMO[4:6])], "10\n"),
        "15.04": ([program(["  " + line for line in BLOCK[:-1]] +
                           ['    printf("%d\\n", iValor);', "  }"])], "5\n"),
        "15.05 compacto": ([COMPACT], "10\n"),
        "15.05 organizado": ([COMMENTED], "10\n"),
        "15.06": ([[EXTERN, "int main(void)", "{", "  int iValor;", "  (void)sizeof iValor;",
                    "  return iTotal == 10 ? 0 : 1;", "}"], [DEFINITION]], ""),
        "15.07": ([program([INIT[2], DEMO[5], INIT[4], DEMO[5]])], "10\n20\n"),
        "15.08 válido": ([program(["  int iValor = 0;", DEMO[5]])], "0\n"),
        "15.09": ([program(["  int iInteiro = 42;", "  double dReal = 3.5;",
                            "  int iCaractere = 'A';", '  char szTexto[] = "A";',
                            '  printf("%d %.1f %c %lu %d\\n", iInteiro, dReal, iCaractere,',
                            '    (unsigned long)sizeof szTexto, szTexto[1]);'])], "42 3.5 A 2 0\n"),
        "15.10 macro": ([program([MACRO_USE], "#include <stdio.h>\n" + MACRO)], "10\n"),
        "15.10 const": ([program([CONST, CONST_USE])], "10\n"),
    }
    outputs = {}
    with TemporaryDirectory() as temp:
        directory = Path(temp)
        for case, (sources, expected) in cases.items():
            paths = []
            for name, lines in zip(("uso.c", "total.c"), sources):
                path = directory / name
                path.write_text("\n".join(lines) + "\n", encoding="utf-8")
                paths.append(path.name)
            command = ["gcc", "-std=c89", "-Wall", "-Wextra", "-pedantic-errors", "-Werror", *paths, "-o", "exemplo"]
            subprocess.run(command, cwd=directory, check=True, timeout=15)
            proc = subprocess.run(["./exemplo"], cwd=directory, check=True, timeout=5,
                                  text=True, capture_output=True, env={"LC_ALL": "C"})
            if proc.stdout != expected or proc.stderr:
                raise ValueError(f"{case}: stdout={proc.stdout!r}, stderr={proc.stderr!r}")
            print(f"{case}: {' '.join(command)}; ./exemplo → status {proc.returncode}, stdout {proc.stdout!r}")
            outputs[case] = proc.stdout.rstrip("\n")
    return outputs


def save_gif(path, frames, durations):
    palette_source = Image.new("RGB", (SIZE[0], SIZE[1] * len(frames)))
    for i, frame in enumerate(frames):
        palette_source.paste(frame, (0, i * SIZE[1]))
    palette = palette_source.quantize(colors=256)
    indexed = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    indexed[0].save(path, save_all=True, append_images=indexed[1:], loop=0,
                    duration=durations, disposal=1, optimize=False)
    with Image.open(path) as decoded:
        if decoded.n_frames != len(frames) or decoded.info.get("loop") != 0:
            raise ValueError(f"Contagem ou loop GIF inválido: {path}")
        for i, expected in enumerate(indexed):
            decoded.seek(i)
            if decoded.info["duration"] != durations[i] or decoded.convert("RGB").tobytes() != expected.convert("RGB").tobytes():
                raise ValueError(f"Quadro decodificado difere da fonte indexada: {path} / {i}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Diretório de destino das dez mídias")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    outputs = compile_examples()
    artifacts = (
        anatomy(outputs["15.01 / 15.02"]), flow(outputs["15.01 / 15.02"]),
        lexical(), expressions(), comments(outputs["15.05 compacto"]),
        declarations(), initialization(), uninitialized(outputs["15.08 válido"]),
        literals(), symbolic(outputs["15.10 macro"]),
    )
    for i, (name, artifact) in enumerate(zip(NAMES, artifacts), 1):
        path = args.output / f"15_{i:02d}_{name}"
        if path.suffix == ".gif":
            save_gif(path, *artifact)
        else:
            artifact.save(path, compress_level=9)


if __name__ == "__main__":
    main()

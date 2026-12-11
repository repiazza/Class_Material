#!/usr/bin/env python3
"""Renderiza 15.37–15.45 e verifica os programas correspondentes em C89."""
import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw
from renderizar_pacote_01 import BG, SIZE, CYAN, GOLD, GREEN, INK, LINE, MUTED, VIOLET, font, save_gif
from renderizar_pacote_03 import FunctionSlide, main_code

MEDIA = (
    ("Escopo, duração e linkage", "escopo_duracao_linkage.png"),
    ("Duração de armazenamento automática", "duracao_automatica.gif"),
    ("Variável local static", "local_static.gif"),
    ("Variáveis em escopo de arquivo", "objetos_arquivo.png"),
    ("Linkage interno e externo", "linkage_interno_externo.png"),
    ("Utilização de extern", "extern.gif"),
    ("Funções static", "funcoes_static.png"),
    ("Classes auto e register", "auto_register.png"),
    ("Síntese das classes de armazenamento", "classes_armazenamento.png"),
)
LEFT = (72, 205, 979, 931)
RIGHT = (1001, 205, 1848, 931)
PRINT = r'  printf("%d\n", {});'
AUTO = ("int iCalcular(void)", "{", "  int iValor = 10;", "  ++iValor;", "  return iValor;", "}")
STATIC = ("int iContar(void)", "{", "  static int iContador = 0;", "  return ++iContador;", "}")
OBJECTS = ("int iTotal;", "static int iPrivado;")
SHARED_A = ("static int iPrivado;", "int iTotal = 10;")
SHARED_B = ("static int iPrivado;", "extern int iTotal;")
EXTERN_A = ("int iTotal = 10;", "void vAlterar(void);", "", *main_code(
    '  printf("Antes: %d\\n", iTotal);', "  vAlterar();", PRINT.format("iTotal")))
EXTERN_B = ("extern int iTotal;", "", "void vAlterar(void)", "{", "  iTotal = 20;", "}")
FUNCTION_A = ("static int iAuxiliar(void)", "{", "  return 7;", "}", "",
              "int iPublica(void)", "{", "  return iAuxiliar();", "}")
FUNCTION_B = ("int iPublica(void);", "", *main_code(PRINT.format("iPublica()")))
REGISTER = main_code("  auto int iA = 1;", "  register int iB = 2;", PRINT.format("iA + iB"))
PROPERTIES = ("static int iArquivo = 3;", "", "int iExemplo(void)", "{",
              "  int iAuto = 1;", "  static int iLocal = 2;", "  return iAuto + iLocal + iArquivo;", "}")


class StorageSlide(FunctionSlide):
    def __init__(self, number):
        self.image = Image.new("RGB", SIZE, BG)
        self.draw = ImageDraw.Draw(self.image)
        self.draw.rectangle((0, 0, 1919, 7), fill=CYAN)
        self.text(72, 49, f"15.{number:02d}  /  FUNDAMENTOS DE C", 25, CYAN, "bold")
        self.text(72, 98, MEDIA[number - 37][0], 61, INK, "bold")

        self.rule(72, 1776, 175)

    def label(self, x, y, title, lines, color=CYAN):
        self.text(x, y, title, 25, color, "bold")
        self.note(x, y + 43, lines, size=29, step=39)

    def table(self, title, headers, widths, rows, *, size=27):
        self.panel((72, 205, 1848, 931), title)
        x_positions = [103]
        for width in widths:
            x_positions.append(x_positions[-1] + width)
        top = 314
        row_height = 535 // len(rows)
        for index, header in enumerate(headers):
            self.text(x_positions[index] + 18, top, header, 25, CYAN, "bold")
        for row_index, row in enumerate(rows):
            y = 362 + row_height * row_index
            self.card((101, y, 1818, y + row_height - 10))
            for col, value in enumerate(row):
                lines = value.split("\n")
                kind = "mono" if col == 0 else "sans"
                color = (CYAN, VIOLET, GOLD)[row_index % 3] if col == 0 else INK
                offset = (row_height - 10 - (len(lines) - 1) * (size + 8) - size) // 2
                for line_index, line in enumerate(lines):
                    if font(kind, size).getlength(line) > widths[col] - 28:
                        raise ValueError(f"Célula excede a coluna: {line}")
                    self.text(x_positions[col] + 18, y + offset + line_index * (size + 8), line, size, color, kind)

    def snippet(self, box, title, lines, *, highlight=None, y=None, size=32, step=53):
        self.panel(box, title)
        self.code(box[0] + 52, box[1] + 121 if y is None else y, lines,
                  size=size, step=step, highlight=highlight, right=box[2] - 39)


def comparison():
    s = StorageSlide(37)
    s.table("Três perguntas para cada declaração",
            ("Declaração", "Escopo do nome", "Duração do objeto", "Linkage do nome"),
            (485, 321, 485, 421), (
                ("int iAuto = 1;", "Bloco", "Automática\nDa entrada à saída do bloco", "Nenhum"),
                ("static int iLocal = 2;", "Bloco", "Estática\nToda a execução", "Nenhum"),
                ("static int iArquivo = 3;", "Arquivo", "Estática\nToda a execução", "Interno"),
            ))
    s.footer("TRÊS PROPRIEDADES", "Escopo indica onde usar o nome. Duração indica quando o objeto existe. Linkage relaciona declarações.")
    return s.image


def object_state(s, y, name, value, detail, color):
    s.slot((1042, y, 1808, y + 113), name, value, color, size=34)
    s.text(1044, y + 127, detail, 25, color if color != LINE else MUTED)


def terminal(s, y, bottom, lines):
    s.card((1042, y, 1808, bottom), GREEN if lines else LINE)
    s.text(1064, y + 15, "TERMINAL  /  SAÍDA DE printf", 23, MUTED, "bold")
    for index, line in enumerate(lines or ["│"]):
        s.text(1064, y + 47 + 27 * index, line, 25, GREEN if lines else MUTED, "mono")


def durations(static, result):
    if static:
        cases = (
            (None, 0, "Antes de main", "O valor inicial 0 está pronto antes da execução.", 0),
            (3, 1, "1ª chamada · após ++", "O objeto passou de 0 a 1.", 0),
            (6, 1, "Após o primeiro retorno e printf", "O objeto conserva 1 entre chamadas.", 1),
            (3, 2, "2ª chamada · após ++", "O mesmo objeto passou de 1 a 2.", 1),
            (3, 3, "3ª chamada · após ++", "O mesmo objeto passou de 2 a 3.", 2),
            (8, 3, "Após o terceiro retorno e printf", "O objeto conserva 3 até o fim do programa.", 3),
        )
        times = [3600, 3200, 4200, 3300, 3300, 4300]
    else:
        cases = (
            (2, 10, "1ª chamada · após inicializar", "A duração iniciou na entrada do bloco.", 0),
            (3, 11, "1ª chamada · após ++", "O primeiro objeto passou de 10 a 11.", 0),
            (7, None, "Após o primeiro retorno e printf", "A saída do bloco encerrou a duração.", 1),
            (2, 10, "2ª chamada · após inicializar", "Nova invocação, novo objeto com valor 10.", 1),
            (3, 11, "2ª chamada · após ++", "O segundo objeto passou de 10 a 11.", 1),
            (8, None, "Após o segundo retorno e printf", "A duração do segundo objeto também terminou.", 2),
        )
        times = [3500, 3000, 4100, 3600, 3000, 4500]

    frames = []
    name = "iContador" if static else "iValor"
    fn = "iContar" if static else "iCalcular"
    calls = [PRINT.format(f"{fn}()") for _ in result]
    code = [*(STATIC if static else AUTO), "", *calls]
    for index, (line, value, title, detail, count) in enumerate(cases):
        s = StorageSlide(39 if static else 38)
        s.panel(LEFT, "Função e chamadas separadas em main")
        s.code(124, 324, code, size=31, step=49, highlight=line, right=938)
        s.panel(RIGHT, "Objeto e saída observada")
        s.label(1042, 320, title, [detail], CYAN)
        if static:
            visibility = {None: "Nome visível somente no bloco de iContar",
                          3: "Nome visível no ponto destacado"}.get(line, "Objeto persistente · nome fora de escopo em main")
            object_state(s, 437, "MESMO OBJETO  /  " + name, str(value), visibility, VIOLET)
        else:
            for which, row in enumerate((427, 593)):
                current = index // 3 == which
                active = current and value is not None
                status = ("Duração em curso" if active else "Duração encerrada" if
                          current or which == 0 else "Duração ainda não iniciada")
                object_state(s, row, f"{which + 1}ª INVOCAÇÃO  /  " + name,
                             str(value) if active else "—", status,
                             (CYAN, VIOLET)[which] if active else LINE)
        terminal(s, 767, 912, result[:count])
        s.footer("DURAÇÃO ESTÁTICA" if static else "DURAÇÃO AUTOMÁTICA",
                 "O nome tem escopo de bloco. O objeto tem duração estática, inclusive nos intervalos entre chamadas." if static else
                 "As caixas representam as invocações em momentos distintos. O modelo abstrai a alocação física.")
        frames.append(s.image)
    return frames, times


def file_objects(result):
    s = StorageSlide(40)
    s.snippet(LEFT, "Uma unidade de tradução", OBJECTS, y=367, size=38, step=90)
    s.label(125, 587, "DEFINIÇÕES TENTATIVAS", [
        "Ao fim desta unidade, sem outra definição,",
        "cada declaração vale como uma definição",
        "com inicializador zero.",
    ])
    s.panel(RIGHT, "Mesmo escopo e duração, linkage distinto")
    s.label(1042, 329, "iTotal  /  LINKAGE EXTERNO", [
        "Escopo de arquivo · duração estática",
        f"Valor inicial {result[0].split()[0]}, antes de main.",
    ], CYAN)
    s.rule(1042, 765, 505)
    s.label(1042, 555, "iPrivado  /  LINKAGE INTERNO", [
        "Escopo de arquivo · duração estática",
        f"Valor inicial {result[0].split()[1]}, antes de main.",
    ], VIOLET)
    s.note(1042, 766, ["Em outra unidade, o acesso a iTotal exige",
                        "uma declaração apropriada naquele contexto."], size=28)
    s.footer("ESCOPO DE ARQUIVO", "O escopo começa após o declarador e segue até o fim da unidade de tradução.")
    return s.image


def linkage():
    s = StorageSlide(41)
    for box, title, lines, color in ((LEFT, "Unidade A  /  a.c", SHARED_A, CYAN),
                                     (RIGHT, "Unidade B  /  b.c", SHARED_B, VIOLET)):
        s.snippet(box, title, lines, size=35, step=122)
        x = box[0] + 52
        s.label(x, 558, "iPrivado  /  OBJETO DESTA UNIDADE", ["Linkage interno · identidade própria"], color)
        s.label(x, 730, "iTotal  /  OBJETO COMPARTILHADO",
                ["Definição em A" if box == LEFT else "Declaração extern em B"], GREEN)
    s.draw.line((750, 820, 960, 820, 960, 890, 1270, 890, 1270, 820, 1460, 820), fill=GREEN, width=4)
    for x in (750, 1460):
        s.draw.ellipse((x - 7, 813, x + 7, 827), fill=GREEN)
    s.footer("IDENTIDADE", "Dois objetos privados. O traço verde liga as duas declarações do único objeto iTotal.")
    return s.image


def external(result):
    cases = (
        (None, None, "Código-fonte", "Uma definição e uma declaração", "A fornece a definição. B declara o nome.", None, 0),
        (None, None, "Ligação", "Uma identidade resolvida", "As duas declarações designam o mesmo objeto.", None, 0),
        (5, None, "Execução", "A lê o valor inicial", "Após a primeira impressão em main.", "10", 1),
        (None, 4, "Execução", "B altera o objeto compartilhado", "Após a atribuição em vAlterar.", "20", 1),
        (7, None, "Execução", "A lê o valor atualizado", "Após retornar a main e imprimir.", "20", 2),
    )
    frames = []
    for a, b, phase, title, note, value, count in cases:
        s = StorageSlide(42)
        for box, name, lines, active, step in (
            ((72, 205, 979, 655), "a.c", EXTERN_A, a, 34),
            ((1001, 205, 1848, 655), "b.c", EXTERN_B, b, 42),
        ):
            x, _, right, _ = box
            s.panel(box, f"Unidade {'A' if name == 'a.c' else 'B'}  /  {name}")
            if phase == "Ligação":
                s.card((x + 35, 312, right - 39, 354), VIOLET)
            if active is not None:
                top = 320 + step * active
                s.draw.rounded_rectangle((x + 35, top - 4, right - 39, top + 26),
                                         radius=6, fill="#244663")
                s.draw.rectangle((x + 35, top - 4, x + 39, top + 26), fill=CYAN)
            s.code(x + 52, 320, lines, size=27, step=step, right=right - 39)
        s.card((72, 675, 979, 931))
        s.label(108, 701, phase.upper(), [title, note], CYAN)
        s.slot((1042, 678, 1808, 792), "iTotal  /  IDENTIDADE COMPARTILHADA",
               value if value is not None else ("Um objeto" if phase == "Ligação" else "—"),
               VIOLET if phase != "Código-fonte" else LINE, size=32)
        terminal(s, 807, 931, result[:count])
        s.footer("extern", "A declaração em B participa da ligação. A leitura e a escrita acontecem durante a execução.")
        frames.append(s.image)
    return frames, [3800, 4500, 3600, 3600, 4400]


def static_function():
    s = StorageSlide(43)
    s.snippet(LEFT, "Unidade A  /  implementação", FUNCTION_A, size=31, step=43)
    s.snippet(RIGHT, "Unidade B  /  chamada pública", FUNCTION_B, size=29, step=46)
    s.label(130, 800, "CHAMADA INTERNA", ["iPublica chama iAuxiliar na unidade A."], VIOLET)
    s.label(1055, 800, "CHAMADA ENTRE UNIDADES", ["B chama iPublica com o protótipo."], CYAN)
    s.text(170, 721, "iAuxiliar()", 28, VIOLET, "mono")
    s.arrow(560, 738, 374, 738, VIOLET)
    s.text(581, 721, "iPublica()", 28, CYAN, "mono")
    s.arrow(1180, 738, 788, 738, CYAN)
    s.text(1202, 721, "main()", 28, CYAN, "mono")
    s.footer("LINKAGE DE FUNÇÕES", "Ambos os nomes têm escopo de arquivo. O linkage interno de iAuxiliar restringe a identidade à unidade A.")
    return s.image


def auto_register():
    s = StorageSlide(44)
    s.snippet(LEFT, "Duas declarações no corpo de main", REGISTER[2:5], y=354, size=33, step=69)
    s.label(126, 624, "DIAGNÓSTICO  /  EXEMPLO INVÁLIDO", ["O operador & não se aplica ao objeto register."], GOLD)
    s.code(126, 753, ["(void)&iB;"], size=40, right=920)
    s.panel(RIGHT, "O que as duas classes têm em comum")
    s.label(1042, 336, "auto int iA = 1", ["Escopo de bloco · duração automática", "Sem linkage"], CYAN)
    s.label(1042, 550, "register int iB = 2", ["Escopo de bloco · duração automática", "Sem linkage"], VIOLET)
    s.note(1042, 777, ["register não garante um registrador físico."], size=28)
    s.footer("CLASSES NO BLOCO", "auto explicita a duração automática. register também tem duração automática e restringe o uso de &.")
    return s.image


def synthesis():
    s = StorageSlide(45)
    s.table("Leia a classe junto com o contexto da declaração",
            ("Classe", "Contexto e escopo", "Duração do objeto", "Linkage", "Observação"),
            (296, 342, 286, 280, 509), (
                ("auto", "Objeto · bloco", "Automática", "Nenhum", "Duração automática explícita"),
                ("register", "Objeto · bloco", "Automática", "Nenhum", "Operador & vedado"),
                ("static", "Objeto · bloco", "Estática", "Nenhum", "Persiste entre chamadas"),
                ("static", "Objeto · arquivo", "Estática", "Interno", "Identidade na unidade"),
                ("extern", "Objeto · arquivo", "Estática", "Externo¹", "Sem inicializador: declaração"),
                ("static", "Função · arquivo", "Não se aplica", "Interno", "Identidade na unidade"),
            ), size=25)
    s.footer("¹ NESTE CASO", "Sem declaração anterior visível com ligação interna. Em escopo de arquivo, extern com inicializador define o objeto.")
    return s.image


def compile_examples():
    auto_main = main_code(PRINT.format("iCalcular()"), PRINT.format("iCalcular()"))
    static_main = main_code(PRINT.format("iContar()"), PRINT.format("iContar()"),
                            PRINT.format("iContar()"))
    file_main = main_code(r'  printf("%d %d\n", iTotal, iPrivado);')
    shared_b = (*SHARED_B, "int iB(void)", "{", "  ++iTotal;", "  iPrivado = 2;",
                "  return iPrivado;", "}")
    # Leia iTotal após a chamada, em uma expressão completa separada.
    shared_a = (*SHARED_A, "int iB(void);", *main_code(
        "  int iOutro;", "  iPrivado = 1;", "  iOutro = iB();",
        '  printf("%d %d %d\\n", iPrivado, iOutro, iTotal);'))
    cases = (
        (37, [(*PROPERTIES, *main_code(PRINT.format("iExemplo()")))], "6\n"),
        (38, [(*AUTO, *auto_main)], "11\n11\n"),
        (39, [(*STATIC, *static_main)], "1\n2\n3\n"),
        (40, [(*OBJECTS, *file_main)], "0 0\n"),
        (41, [shared_a, shared_b], "1 2 11\n"),
        (42, [EXTERN_A, EXTERN_B], "Antes: 10\n20\n"),
        (43, [FUNCTION_A, FUNCTION_B], "7\n"),
        (44, [REGISTER], "3\n"),
        (45, [("extern int iTotal;", "static int iPrivado = 2;",
               "static int iAuxiliar(void)", "{", "  auto int iA = 1;",
               "  register int iB = 2;", "  static int iLocal = 3;",
               "  return iA + iB + iLocal + iPrivado + iTotal;", "}",
               *main_code(PRINT.format("iAuxiliar()"))), ("int iTotal = 4;",)], "12\n"),
    )
    env = {**os.environ, "LC_ALL": "C"}
    cc = ["gcc", "-std=c89", "-pedantic-errors", "-Wall", "-Wextra", "-Werror"]

    def write(directory, units):
        names = []
        for name, unit in zip(("a.c", "b.c"), units):
            (directory / name).write_text("\n".join(("#include <stdio.h>", "", *unit, "")),
                                          encoding="utf-8")
            names.append(name)
        return names

    def run(args, directory):
        return subprocess.run(args, cwd=directory, text=True, capture_output=True,
                              timeout=15, env=env)

    results = {}
    with TemporaryDirectory() as temp:
        directory = Path(temp)
        for number, units, expected in cases:
            names = write(directory, units)
            build = run([*cc, *names, "-o", "exemplo"], directory)
            if build.returncode:
                raise ValueError(f"15.{number}: {build.stderr}")
            execute = run(["./exemplo"], directory)
            if execute.returncode or execute.stdout != expected or execute.stderr:
                raise ValueError(f"15.{number}: {execute}")
            results[number] = execute.stdout.splitlines()
            print(f"15.{number}: status 0, stdout {execute.stdout!r}")

        invalid = [*REGISTER[:4], "  (void)&iB;", *REGISTER[4:]]
        write(directory, [invalid])
        diagnostic = run([*cc, "-fsyntax-only", "a.c"], directory)
        if not diagnostic.returncode or "address of register variable" not in diagnostic.stderr:
            raise ValueError(diagnostic.stderr)
        print("15.44: &iB rejeitado na análise, sem execução")

        names = write(directory, [FUNCTION_A, ("int iAuxiliar(void);",
                      *main_code(PRINT.format("iAuxiliar()")))])
        diagnostic = run([*cc, *names, "-o", "invalido"], directory)
        if not diagnostic.returncode or "undefined reference" not in diagnostic.stderr or "iAuxiliar" not in diagnostic.stderr:
            raise ValueError(diagnostic.stderr)
        print("15.43: tentativa de ligar iAuxiliar externamente rejeitada, sem execução")

        names = write(directory, [("extern int iTotal = 4;",
                                   *main_code(PRINT.format("iTotal")))])
        # GCC emite um aviso para esta definição C89 válida com extern.
        build = run([*cc[:-1], *names, "-o", "extern_def"], directory)
        if build.returncode:
            raise ValueError(build.stderr)
        execute = run(["./extern_def"], directory)
        if execute.returncode or execute.stdout != "4\n" or execute.stderr:
            raise ValueError(execute)
        print("15.45 adicional: extern com inicializador em arquivo, stdout '4\\n'")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    results = compile_examples()
    args.output.mkdir(parents=True, exist_ok=True)
    items = (comparison(), durations(False, results[38]), durations(True, results[39]),
             file_objects(results[40]), linkage(), external(results[42]), static_function(),
             auto_register(), synthesis())
    for number, ((_, name), item) in enumerate(zip(MEDIA, items), 37):
        destination = args.output / f"15_{number:02d}_{name}"
        if destination.suffix == ".gif":
            save_gif(destination, *item)
        else:
            item.save(destination, compress_level=9)


if __name__ == "__main__":
    main()

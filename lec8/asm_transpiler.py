# gcc -c -g so_72135694.S 
# objdump so_72135694.o
# objdump -d -Mintel-syntax so_72135694.o
# objdump -dC -Mintel-syntax --no-show-raw-insn test.o


import re

def strip_lea(asm: str) -> str:
    """
    Replace Intel-syntax LEA instructions with equivalent arithmetic.

    Examples:
        lea rcx, [rdi-3]
        ->
        mov rcx, rdi
        sub rcx, 3
    """

    lea_re = re.compile(r'^(\s*)lea\s+([a-z0-9]+)\s*,\s*\[(.+)\]\s*$', re.I)

    def parse_expr(expr: str):
        """
        Parse expressions like:
            rdi-3
            rax+rbx*4-8
            rbx*8+16
        into ordered tokens.
        """
        expr = expr.replace(" ", "")
        expr = re.sub(r'(?<!^)-', '+-', expr)
        parts = expr.split('+')

        tokens = []
        for p in parts:
            if not p:
                continue
            if '*' in p:
                reg, scale = p.split('*')
                tokens.append(("scaled", reg, int(scale)))
            elif re.fullmatch(r'-?\d+', p):
                tokens.append(("imm", int(p)))
            else:
                tokens.append(("reg", p))
        return tokens

    def lower_lea(indent: str, dst: str, expr: str):
        tokens = parse_expr(expr)
        out = []

        started = False

        for tok in tokens:
            kind = tok[0]

            if kind == "reg":
                reg = tok[1]
                if not started:
                    out.append(f"{indent}mov\t{dst}, {reg}")
                    started = True
                else:
                    out.append(f"{indent}add\t{dst}, {reg}")

            elif kind == "scaled":
                reg, scale = tok[1], tok[2]

                if not started:
                    out.append(f"{indent}mov\t{dst}, {reg}")
                    if scale != 1:
                        out.append(f"{indent}imul\t{dst}, {scale}")
                    started = True
                else:
                    tmp = "r11" if dst != "r11" else "r10"
                    out.append(f"{indent}mov\t{tmp}, {reg}")
                    if scale != 1:
                        out.append(f"{indent}imul\t{tmp}, {scale}")
                    out.append(f"{indent}add\t{dst}, {tmp}")

            elif kind == "imm":
                imm = tok[1]
                if not started:
                    out.append(f"{indent}mov\t{dst}, {imm}")
                    started = True
                elif imm >= 0:
                    out.append(f"{indent}add\t{dst}, {imm}")
                else:
                    out.append(f"{indent}sub\t{dst}, {-imm}")

        return out

    result = []

    for line in asm.splitlines():
        m = lea_re.match(line)
        if not m:
            result.append(line)
            continue

        indent, dst, expr = m.groups()
        result.extend(lower_lea(indent, dst, expr))

    return "\n".join(result)


import svgwrite
from svg_truthtable import draw_table
from svg_code import draw_code
import subprocess

from lec9.asm_transpiler import strip_lea


import sys

if(len(sys.argv) != 3):
    print("Usage: q2.py <c_snippet_file> <outfile> <draw_memory=no>")
    exit()

subprocess.run(["gcc", "-fno-inline","-fno-asynchronous-unwind-tables","-O1", "-masm=intel","-fno-stack-protector", "-fno-pic", "-S", "-static", "-Werror", "-fcf-protection=none", sys.argv[1], "-o", "lec9/out.asm"])


# gcc -g -c test.c
# objdump -d -M intel -S test.o

# with open("lec9/out.asm", "w") as outfile:
#     subprocess.run(["gcc", "-g", "-c", sys.argv[1], "-o", "lec9/out.o"])
#     subprocess.run(["objdump", "-dC", "-M intel","--no-show-raw-insn", "-S", "lec9/out.o"], stdout=outfile)

if(len(sys.argv) < 4):
    sys.argv.append("no")

width = 600 + (200 if sys.argv[3] == "yes" else 0)
height = 240
dwg = svgwrite.Drawing(sys.argv[2], size=(width,height))

content = "test"
with open("lec9/out.asm", "r", encoding="utf-8") as file:
    content = file.read()

import re

print(content)

matches = re.findall(r"func:(?:.*\s)*ret", content)
print(matches)
content = matches[0]

content = strip_lea(content)

print(content)
draw_code(dwg,10,10,300,300, content, True, 500, 4)

draw_table(dwg, 320,20, 40,20, ["rip","rdi", "rax", "rsi", "rcx","rdx"], 10)

if(sys.argv[3] == "yes"):
    draw_table(dwg, 520,20, 40,20, ["addr", "data"], 10)


dwg.save()
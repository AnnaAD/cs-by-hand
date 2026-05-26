

import svgwrite
from svg_truthtable import draw_table
from svg_code import draw_code
import subprocess




import sys

if(len(sys.argv) != 3):
    print("Usage: q2.py <asm_snippet_file> <outfile>")
    exit()


width = 600
height = 240
dwg = svgwrite.Drawing(sys.argv[2], size=(width,height))

content = "test"
with open(sys.argv[1], "r", encoding="utf-8") as file:
    content = file.read()

import re

print(content)



draw_code(dwg,10,10,300,300, content, True,500,4)

draw_table(dwg, 320,20, 40,20, ["rip", "rax","rdx"], 3)

dwg.save()
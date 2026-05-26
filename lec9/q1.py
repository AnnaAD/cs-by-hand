import subprocess

subprocess.run(["gcc", "-g", "-S", "lec9/c_snippets/a1.c", "-o", "lec9/out.asm"])

all_questions:
	venv/bin/python3 -m lec0-1.q1
	venv/bin/python3 -m lec0-1.q2 not 4 outputs/lec0-1/q2-1.svg
	venv/bin/python3 -m lec0-1.q2 not 6 outputs/lec0-1/q2-2.svg
	venv/bin/python3 -m lec0-1.q2 negative 4 outputs/lec0-1/q2-3.svg
	venv/bin/python3 -m lec0-1.q2 negative 6 outputs/lec0-1/q2-4.svg
	venv/bin/python3 -m lec0-1.q3 outputs/lec0-1/q3-1.svg
	venv/bin/python3 -m lec0-1.q3 outputs/lec0-1/q3-2.svg
	venv/bin/python3 -m lec0-1.q4
	venv/bin/python3 -m lec0-1.q5 hex 8 outputs/lec0-1/q5-1.svg
	venv/bin/python3 -m lec0-1.q5 bin 8 outputs/lec0-1/q5-2.svg
	venv/bin/python3 -m lec0-1.q5 hex 16 outputs/lec0-1/q5-3.svg
	venv/bin/python3 -m lec0-1.q5 bin 16 outputs/lec0-1/q5-4.svg


	venv/bin/python3 -m lec2.q1
	venv/bin/python3 -m lec2.q2
	venv/bin/python3 -m lec2.q3
	venv/bin/python3 -m lec2.q4
	venv/bin/python3 -m lec2.q5
	venv/bin/python3 -m lec2.q6
	venv/bin/python3 -m lec2.q7

	venv/bin/python3 -m lec3.q2
	venv/bin/python3 -m lec3.q3
	venv/bin/python3 -m lec3.q4

	venv/bin/python3 -m lec4.q1
	venv/bin/python3 -m lec4.q2
	venv/bin/python3 -m lec4.q3
	venv/bin/python3 -m lec4.q4

	venv/bin/python3 -m lec5.q1
	venv/bin/python3 -m lec5.q2
	
	venv/bin/python3 -m lec9.q2 lec9/asm_snippets/a1.s outputs/lec9/q2-a1.svg
	venv/bin/python3 -m lec9.q1 lec9/c_snippets/a1.c outputs/lec9/q1.svg
	venv/bin/python3 -m lec9.q1 lec9/c_snippets/a2.c outputs/lec9/q1-a2.svg
	
output:
	venv/bin/python3 convert.py
	venv/bin/python3 export.py
	pdflatex output.tex
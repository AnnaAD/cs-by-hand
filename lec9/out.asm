	.file	"a3.c"
	.intel_syntax noprefix
	.text
	.globl	func
	.type	func, @function
func:
	lea	edx, [rdi-98]
	lea	eax, [rdi+65]
	cmp	dl, 24
	cmovnb	eax, edi
	ret
	.size	func, .-func
	.ident	"GCC: (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0"
	.section	.note.GNU-stack,"",@progbits

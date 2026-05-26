	.file	"a1.c"
	.intel_syntax noprefix
	.text
	.globl	func
	.type	func, @function
func:
	mov	rax, rsi
	lea	rcx, [rdi-3]
	mov	rdx, rsi
	sub	rdx, rcx
	cmp	rdi, 14
	cmovl	rax, rdx
	ret
	.size	func, .-func
	.ident	"GCC: (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0"
	.section	.note.GNU-stack,"",@progbits

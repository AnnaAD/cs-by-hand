# Assembly Code with Functions

A critical abstraction that programmers rely on today, is that of the function. You have likely written at least a handful of these yourself. A function to print, a function to sum some numbers together, the possibilities are limitless.

However, how can we write a function in assembly?
We have the starting blocks:

```
jmp label

label:
    add rax, 3 #my function body!
    # wait... what now??
```

But an open question remains, how should our functions **return** properly?

# q1.py Functions with Labels Hardcoded

- draw arrows of control flow with example program
- consider multiple calls of function...

# q2.py Functions With Register

- draw arrows of control flow with example program
- consider nested function calls

# q3.py The Stack

- return addresses in memory
- stack pointer register
- push / pop
- diagram of the stack, with rsp, with return addresses

- 3 questions with functions

# q4.py Recursion and Stack Tracing
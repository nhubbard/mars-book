.text
.globl main
main:
    li $t0, 7
    li $t1, 5
    daddu $t2, $t0, $t1
    # Keep the first sum while computing the next value.
    daddu $t3, $t2, $t0
    move $t1, $t3
observe:
    li $v0, 10
    syscall

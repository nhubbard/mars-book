.data
sample: .word 7
next:   .word 20

.text
.globl main
main:
    la $t0, sample
    lw $t1, 0($t0)
    li $t2, 9
    sw $t2, 0($t0)
    lw $t3, 0($t0)
    lw $t4, 4($t0)
observe:
    li $v0, 10
    syscall

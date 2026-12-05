.data
values: .word 3, 5, 7, 9

.text
.globl main
main:
    li $t0, 2
    dsll $t1, $t0, 2      # index times four bytes
    la $t2, values
    daddu $t3, $t2, $t1   # full-width element address
    lw $t4, 0($t3)
    addiu $t4, $t4, 10
    sw $t4, 0($t3)
observe:
    li $v0, 10
    syscall

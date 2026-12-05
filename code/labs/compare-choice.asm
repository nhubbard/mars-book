.text
.globl main
main:
    li $t0, 3
    li $t1, 5
    slt $t2, $t0, $t1
    beqzc $t2, use_a
    nop
    move $t3, $t1
    bc chosen
use_a:
    move $t3, $t0
chosen:
    li $v0, 10
    syscall

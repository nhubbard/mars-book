.text
.globl main
main:
    li $t0, 4
    move $t1, $zero
loop:
    beqzc $t0, finished
    nop
    daddu $t1, $t1, $t0
    daddiu $t0, $t0, -1
    bc loop
finished:
    li $v0, 10
    syscall

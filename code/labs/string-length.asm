.data
message: .asciiz "MARS"

.text
.globl main
main:
    la $t0, message
    move $t1, $zero
loop:
    lbu $t2, 0($t0)
    beqzc $t2, done
    nop
    daddiu $t0, $t0, 1
    addiu $t1, $t1, 1
    bc loop
done:
    li $v0, 10
    syscall

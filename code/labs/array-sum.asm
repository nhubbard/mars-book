.data
values: .word 3, 5, 7, 9
.align 3
sum:    .dword 0

.text
.globl main
main:
    la $t0, values
    li $t1, 4
    move $t2, $zero
loop:
    beqzc $t1, done
    nop
    lw $t3, 0($t0)
    daddu $t2, $t2, $t3
    daddiu $t0, $t0, 4
    addiu $t1, $t1, -1
    bc loop
done:
    la $t4, sum
    sd $t2, 0($t4)
    li $v0, 10
    syscall

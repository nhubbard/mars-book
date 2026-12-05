.data
values: .word 3, 5, 7, 9
copy:   .space 16

.text
.globl main
main:
    la $t0, values
    la $t1, copy
    li $t2, 4
copy_loop:
    beqzc $t2, search_setup
    nop
    lw $t3, 0($t0)
    sw $t3, 0($t1)
    daddiu $t0, $t0, 4
    daddiu $t1, $t1, 4
    addiu $t2, $t2, -1
    bc copy_loop
search_setup:
    la $t0, values
    li $t2, 4
    move $t4, $zero
    li $t5, -1
    li $t6, 7
search_loop:
    beqzc $t2, done
    nop
    lw $t3, 0($t0)
    bnec $t3, $t6, search_next
    nop
    move $t5, $t4
    bc done
search_next:
    daddiu $t0, $t0, 4
    addiu $t4, $t4, 1
    addiu $t2, $t2, -1
    bc search_loop
done:
    li $v0, 10
    syscall

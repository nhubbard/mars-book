.data
values: .word 3, 5, 7, 9

.text
.globl main
main:
    dli $t0, -16
    and $sp, $sp, $t0
    la $a0, values
    li $a1, 4
    balc sum_words
    move $s0, $v0
    move $a0, $zero      # no element may be loaded
    move $a1, $zero
    balc sum_words
    move $s1, $v0
    li $v0, 10
    syscall

sum_words:
    move $v0, $zero
    beqzc $a1, sum_done
    nop
sum_loop:
    lw $t0, 0($a0)
    daddu $v0, $v0, $t0
    daddiu $a0, $a0, 4
    addiu $a1, $a1, -1
    bnezc $a1, sum_loop
    nop
sum_done:
    jrc $ra

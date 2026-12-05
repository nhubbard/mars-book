.text
.globl main
main:
    dli $t0, -16
    and $sp, $sp, $t0
    li $a0, 4
    li $a1, 6
    balc twice_sum
observe:
    move $s0, $v0
    li $v0, 10
    syscall

twice_sum:
    daddiu $sp, $sp, -16
    sd $ra, 8($sp)
    balc add_two
    move $a0, $v0
    move $a1, $v0
    balc add_two
    ld $ra, 8($sp)
    daddiu $sp, $sp, 16
    jrc $ra

add_two:
    daddu $v0, $a0, $a1
    jrc $ra

.text
.globl main
main:
    dli $t0, -16
    and $sp, $sp, $t0
    li $a0, 7
    li $a1, 5
    balc add_two
    move $s0, $v0
    li $a0, 10
    li $a1, 2
    balc add_two
    move $s1, $v0
observe:
    li $v0, 10
    syscall

add_two:
    daddu $v0, $a0, $a1
    jrc $ra

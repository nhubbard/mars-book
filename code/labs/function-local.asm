.text
.globl main
main:
    dli $t0, -16
    and $sp, $sp, $t0
    li $a0, 7
    balc add_from_slot
    move $s0, $v0
    li $v0, 10
    syscall

add_from_slot:
    daddiu $sp, $sp, -16
    sd $a0, 0($sp)       # one local copy
    ld $t0, 0($sp)
    daddiu $v0, $t0, 1
    daddiu $sp, $sp, 16
    jrc $ra

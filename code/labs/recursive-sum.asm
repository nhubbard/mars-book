.data
.align 3
result: .dword 0

.text
.globl main
main:
    dli $t0, -16
    and $sp, $sp, $t0
    li $a0, 3
    balc sum_to
    la $t0, result
    sd $v0, 0($t0)
    li $v0, 10
    syscall

sum_to:
    beqzc $a0, base_case
    nop
    daddiu $sp, $sp, -16
    sd $ra, 8($sp)
    sd $a0, 0($sp)
    daddiu $a0, $a0, -1
    balc sum_to
    ld $t0, 0($sp)
    daddu $v0, $v0, $t0
    ld $ra, 8($sp)
    daddiu $sp, $sp, 16
    jrc $ra
base_case:
    move $v0, $zero
    jrc $ra

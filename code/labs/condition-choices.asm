.text
.globl main
main:
    li $t0, 3            # a
    li $t1, 5            # b
    move $t2, $zero      # positive flag
    slt $t3, $zero, $t0
    beqzc $t3, after_if
    nop
    li $t2, 1
after_if:
    slt $t3, $t0, $t1
    beqzc $t3, try_greater
    nop
    li $t4, -1
    bc ordered
try_greater:
    slt $t3, $t1, $t0
    beqzc $t3, equal
    nop
    li $t4, 1
    bc ordered
equal:
    move $t4, $zero
ordered:
    move $t5, $zero      # both positive flag
    slt $t3, $zero, $t0
    beqzc $t3, after_both
    nop
    slt $t3, $zero, $t1
    beqzc $t3, after_both
    nop
    li $t5, 1
after_both:
    li $v0, 10
    syscall

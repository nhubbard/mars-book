.data
.align 3
half_value: .half -2
half_guard: .half 0x2468
.align 3
wide_value: .dword 0x123456789abcdef0
wide_copy:  .dword 0

.text
.globl main
main:
    la $t0, half_value
    lh $t1, 0($t0)       # signed halfword: -2
    lhu $t2, 0($t0)      # unsigned halfword: 65534
    li $t3, 0x1357
    sh $t3, 0($t0)       # replace only the first two bytes
    lh $t4, 0($t0)
    lhu $t5, 2($t0)      # the guard is still 0x2468

    la $t6, wide_value
    ld $t7, 0($t6)       # retain all 64 bits
    sd $t7, 8($t6)       # copy all eight bytes
    lw $t8, 0($t6)       # low word, sign extended
    lwu $t9, 0($t6)      # low word, zero extended
observe:
    li $v0, 10
    syscall

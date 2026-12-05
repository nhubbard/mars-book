.data
first:  .byte -128
second: .byte 18

.text
.globl main
main:
    la $t0, first
    lbu $t1, 0($t0)
    lb $t2, 0($t0)
    li $t3, 0x7f
    sb $t3, 0($t0)
    lbu $t4, 0($t0)
    lbu $t5, 1($t0)
observe:
    li $v0, 10
    syscall

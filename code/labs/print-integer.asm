.text
.globl main
main:
    li $t0, 7
    li $t1, 5
    daddu $t2, $t0, $t1
    # Give the print service the calculated value.
    move $a0, $t2
    li $v0, 1
    syscall
    li $v0, 10
    syscall

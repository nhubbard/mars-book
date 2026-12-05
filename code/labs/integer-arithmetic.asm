.text
.globl main
main:
    li $t0, 23
    li $t1, 5
    daddu $t2, $t0, $t1
    dsubu $t3, $t0, $t1
    dmul $t4, $t0, $t1
    ddiv $t5, $t0, $t1
    dmod $t6, $t0, $t1
    daddiu $t7, $t0, -3
inspect:
    li $v0, 10
    syscall

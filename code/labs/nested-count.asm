.text
.globl main
main:
    move $t0, $zero      # row
    move $t2, $zero      # visits
outer_test:
    slti $t3, $t0, 2
    beqzc $t3, done
    nop
    move $t1, $zero      # reset column for this row
inner_test:
    slti $t3, $t1, 3
    beqzc $t3, next_row
    nop
    daddiu $t2, $t2, 1
    daddiu $t1, $t1, 1
    bc inner_test
next_row:
    daddiu $t0, $t0, 1
    bc outer_test
done:
    li $v0, 10
    syscall

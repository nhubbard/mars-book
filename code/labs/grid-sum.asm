.data
grid: .word 1, 2, 3, 4, 5, 6

.text
.globl main
main:
    la $t6, grid          # start of current row
    move $t0, $zero      # row index
    move $t4, $zero      # sum
row_test:
    slti $t3, $t0, 2
    beqzc $t3, grid_done
    nop
    move $t1, $zero      # column index
    move $t5, $t6        # cursor within this row
column_test:
    slti $t3, $t1, 3
    beqzc $t3, next_row
    nop
    lw $t2, 0($t5)
    daddu $t4, $t4, $t2
    daddiu $t5, $t5, 4
    daddiu $t1, $t1, 1
    bc column_test
next_row:
    daddiu $t6, $t6, 12  # three words per row
    daddiu $t0, $t0, 1
    bc row_test
grid_done:
    li $v0, 10
    syscall

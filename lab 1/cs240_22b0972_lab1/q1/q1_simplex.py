"""
Lab week 1: Question 1: Linear programs

Implement solvers to solve linear programs of the form:

max c^{T}x
subject to:
Ax <= b
x >= 0

(a) Firstly, implement simplex method covered in class from scratch to solve the LP

simplex reference:
https://www.youtube.com/watch?v=t0NkCDigq88
"""
import numpy
import pulp
import pandas as pd
import argparse


def parse_commandline_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser()
    parser.add_argument('--testDirectory', type=str, required=True, help='Directory of the test case files')
    arguments = parser.parse_args()
    return arguments


def simplex_solver(A_matrix: numpy.array, c: numpy.array, b: numpy.array) -> list:
    """
    Implement LP solver using simplex method.

    :param A_matrix: Matrix A from the standard form of LP
    :param c: Vector c from the standard form of LP
    :param b: Vector b from the standard form of LP
    :return: list of pivot values simplex method encountered in the same order
    """
    pivot_value_list = []
    ################################################################
    # %% Student Code Start
    # Implement here
    num_rows,num_columns=A_matrix.shape
    final_matrix=numpy.zeros((num_rows,2*num_columns+2))
    i=0
    while i<num_columns-1:
        j=0
        while j< num_rows-1:
            final_matrix[i][j]=A_matrix[i][j]
            j=j+1
        final_matrix[i][j+i+1]=1
        final_matrix[i][2*num_columns]=b[i]
        i=i+1
    # print(final_matrix[1][1])
    c_large=numpy.zeros(2*c.size)
    i=0
    while i<num_columns-1:
        c_large[i]=c[i]
        i=i+1
    # FIRST find max value in c to get piviotal column
    k=1
    g=1
    while k==1:
        max=0
        i=0
        while i<c_large.size-1:
            if c_large[i]>c_large[max]:
                max=i
            i=i+1
        # print(c_large[max])
        if c_large[max]>0:
            #find min of b/pivtoal column
            i=0
            while i<num_rows-1:
                if final_matrix[i][max]!=0:
                    final_matrix[i][2*num_columns+1]=final_matrix[i][2*num_columns]/final_matrix[i][max]
                else:
                    final_matrix[i][2*num_columns+1]=float('inf')
                i=i+1
            min=0
            i=0
            while i<num_rows-1:
                if final_matrix[i][2*num_columns+1]<final_matrix[min][2*num_columns+1]:
                    min=i
                i=i+1
            # print(max)
            # print(min)
            # if g==1:
            #     print(final_matrix[1][1])
            # g=g+1
            pivot_value_list.append(final_matrix[min][max])
            # print(final_matrix[min][max])
            i=0
            while i<2*num_columns+1:
                final_matrix[min][i]=final_matrix[min][i]/final_matrix[min][max]
                i=i+1
            i=0
            j=0
            while i<num_rows-1:
                if i!=min:
                    j=0
                    while j<2*num_columns+1:
                        final_matrix[i][j]=final_matrix[i][j]-(final_matrix[i][max])*final_matrix[min][j]
                        j=j+1
                i=i+1
            while j<2*num_columns+1:
                c_large[j]=c_large[j]-(c_large[max])*final_matrix[min][j]
                j=j+1
        else:
            break
    # %% Student Code End
    ################################################################

    # Transfer your pivot values to pivot_value_list variable and return
    return pivot_value_list


if __name__ == "__main__":
    # get command line args
    args = parse_commandline_args()
    if args.testDirectory is None:
        raise ValueError("No file provided")
    # Read the inputs A, b, c and run solvers
    # There are 2 test cases provided to test your code, provide appropriate command line args to test different cases.
    matrix_A = pd.read_csv("{}/A.csv".format(args.testDirectory), header=None, dtype=float).to_numpy()
    vector_c = pd.read_csv("{}/c.csv".format(args.testDirectory), header=None, dtype=float)[0].to_numpy()
    vector_b = pd.read_csv("{}/b.csv".format(args.testDirectory), header=None, dtype=float)[0].to_numpy()

    simplex_pivot_values = simplex_solver(matrix_A, vector_c, vector_b)
    for val in simplex_pivot_values:
        print(val)

Identify whether each of the following statements is true or false, and justify your answer.

1. If $$A$$ is upper triangular, then $$A$$ is diagonalizable.
1. Every $$13 \times 13$$ matrix has at least one real eigenvalue.
1. There exists a $$7 \times 7$$ matrix with an eigenvalue $$\lambda$$ with algebraic multiplicity $$\text{AM}(\lambda) = 3$$ and geometric multiplicity $$\text{GM}(\lambda) = 4$$.
1.  There exists a non-zero $$7 \times 7$$ matrix with an eigenvalue of $$0$$ with geometric multiplicity $$\text{GM}(0) = 7$$.
1. If two matrices have the same characteristic polynomial, then either they are both diagonalizable, or they are both not diagonalizable.

<details markdown="1"><summary>Solution</summary>

1. **False.** For example, $$\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$$ is upper triangular but not diagonalizable.
2. **True.** A $$13 \times 13$$ matrix has a degree-13 characteristic polynomial, and every odd-degree real polynomial has at least one real root. Remember that odd-degree polynomials have tails in opposite directions, so they must cross the x-axis at least once.
3. **False.** Geometric multiplicity can never exceed algebraic multiplicity.
4. **False.** If $$\text{GM}(0) = 7$$ for a $$7 \times 7$$ matrix, then $$\text{dim}(\text{nullsp}(A)) = 7$$, so $$A\vec x = \vec 0$$ for every vector $$\vec x$$. That forces $$A = 0_{7 \times 7}$$.
5. **False.** The matrices $$I = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$$ and $$\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$$ have the same characteristic polynomial, $$p(\lambda) = (1-\lambda)^2$$, but only the first is diagonalizable.

</details>

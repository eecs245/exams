Suppose $$A$$ and $$B$$ are both $$2 \times 2$$ matrices with an eigenvalue of $$5$$.

1. Is $$AB$$ also guaranteed to have an eigenvalue of $$5$$?
2. Is $$A + B$$ also guaranteed to have an eigenvalue of $$5$$?

<details markdown="1"><summary>Solution</summary>

1. **No.** For example, let

    $$A = 5I = \begin{bmatrix} 5 & 0 \\ 0 & 5 \end{bmatrix}, \qquad B = \begin{bmatrix} 5 & 0 \\ 0 & 0 \end{bmatrix}$$

    Both matrices have eigenvalue $$5$$, but
    $$AB = \begin{bmatrix} 25 & 0 \\ 0 & 0 \end{bmatrix}$$
    whose eigenvalues are $$25$$ and $$0$$.

2. **No.** Take $$A = B = 5I$$. Then $$A + B = 10I$$, whose only eigenvalue is 10.

</details>

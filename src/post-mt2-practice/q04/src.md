Let

$$A = \begin{bmatrix} 3 & -1 & 1 \\ 0 & 5 & 4 \\ 0 & 0 & 5 \end{bmatrix}$$

Find the eigenvalues and eigenvectors of $$A$$. If $$A$$ is diagonalizable, write it in the form $$A = V \Lambda V^{-1}$$, and if it is not, explain why not.

<details markdown="1"><summary>Solution</summary>

Since $$A$$ is upper triangular, its eigenvalues are the entries on its diagonal: $$3$$, $$5$$, and $$5$$.

For $$\lambda = 3$$,

$$A - 3I = \begin{bmatrix} 0 & -1 & 1 \\ 0 & 2 & 4 \\ 0 & 0 & 2 \end{bmatrix}$$

We're looking for vectors in the null space of $$A - 3I$$. $$\text{rank}(A - 3I) = 2$$, so $$\text{dim}(\text{nullsp}(A - 3I)) = 1$$; since $$A - 3I$$'s first column is $$\vec 0$$, the null space is spanned by $$\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$$.

$$\text{nullsp}(A - 3I) = \text{span}\left(\left\{ \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix} \right\} \right)$$

For $$\lambda = 5$$,

$$A - 5I = \begin{bmatrix} -2 & -1 & 1 \\ 0 & 0 & 4 \\ 0 & 0 & 0 \end{bmatrix}$$

Again, $$\text{rank}(A - 5I) = 2$$, so $$\text{dim}(\text{nullsp}(A - 5I)) = 1$$. Since $$A$$'s first column is double its second column, $$\text{nullsp}(A - 5I)$$ is spanned by $$\begin{bmatrix} 1 \\ -2 \\ 0 \end{bmatrix}$$.

$$\text{nullsp}(A - 5I) = \text{span}\left(\left\{ \begin{bmatrix} 1 \\ -2 \\ 0 \end{bmatrix} \right\}\right)$$

The eigenvalue $$5$$ has algebraic multiplicity 2 but geometric multiplicity 1, so $$A$$ is **not** diagonalizable.

</details>

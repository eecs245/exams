Let $$A = \begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$$.

1. What is the name of the theorem that guarantees that $$A$$ is diagonalizable?
1. What does that theorem say about the eigenvectors of $$A$$?

<details markdown="1"><summary>Solution</summary>

The theorem is the **spectral theorem**.

It says that every real symmetric matrix is diagonalizable by an orthogonal matrix, i.e.

$$A = Q \Lambda Q^T$$
where $$Q$$ is an orthogonal matrix and $$\Lambda$$ is a diagonal matrix with the eigenvalues of $$A$$ on the diagonal.

The key is that eigenvectors of $$A$$ corresponding to different eigenvalues are orthogonal. (For the same eigenvalue, eigenvectors are not necessarily orthogonal, but they can be chosen to be, using Gram-Schmidt for instance.)

This means that for any real-valued symmetric matrix $$A$$, there exists an orthogonal matrix $$Q$$ whose columns are the eigenvectors of $$A$$.

</details>

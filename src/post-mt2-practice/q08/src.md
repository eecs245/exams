Suppose $$A$$ is a $$2 \times 2$$ matrix with characteristic polynomial $$p(\lambda)$$, where $$p(0) = 0$$ and $$p(1) = -5$$.

Find two possible matrices $$A$$.

<details markdown="1"><summary>Solution</summary>

For a $$2 \times 2$$ matrix,

$$p(\lambda) = \lambda^2 - \text{trace}(A)\lambda + \det(A)$$

Notice this means that $$p(0) = \text{det}(A)$$. Since we were told that $$p(0) = 0$$, we have $$\text{det}(A) = 0$$, meaning $$A$$ is not invertible, and 0 is one of its eigenvalues.

Furthermore,

$$p(1) = 1 - \text{trace}(A) + \text{det}(A) = 1 - \text{trace}(A) + \text{det}(A) = -5$$

so for this matrix, $$\text{trace}(A) = 6$$.

That means we just need a non-invertible $$2 \times 2$$ matrix with $$\text{trace}(A) = 6$$. Here are two possible answers:

$$A = \begin{bmatrix} 6 & 0 \\ 0 & 0 \end{bmatrix}, \qquad A = \begin{bmatrix} 1 & 5 \\ 1 & 5 \end{bmatrix}$$

There are plenty of other possible answers too.

</details>

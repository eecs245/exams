Suppose $$X$$ is a symmetric $$n \times n$$ matrix with singular value decomposition $$X = U \Sigma V^T$$. (Note that we are assuming $$X$$ is square, which isn't typically the case for the singular value decomposition.)

Show that the diagonal entries of $$\Sigma$$ are the **absolute values** of the eigenvalues of $$X$$, i.e. $$\sigma_i = \mid \lambda_i \mid$$ for all $$i = 1, 2, ..., \text{rank}(X)$$.

<details markdown="1"><summary>Solution</summary>

Since $$X$$ is symmetric, $$X^T = X$$, so

$$X^T X = X^2$$

If $$\lambda_i$$ is an eigenvalue of $$X$$ with eigenvector $$\vec v_i$$, then

$$X^2 \vec v_i = X(\lambda_i \vec v_i) = \lambda_i X \vec v_i = \lambda_i^2 \vec v_i$$

So the eigenvalues of $$X^T X$$ are the squares of the eigenvalues of $$X$$.

But the singular values of $$X$$ are defined by

$$\sigma_i = \sqrt{\text{eigenvalue}_i(X^T X)}$$

Therefore,

$$\sigma_i = \sqrt{\lambda_i^2} = |\lambda_i|$$

That is exactly what we wanted to show.

</details>

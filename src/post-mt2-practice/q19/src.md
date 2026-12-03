To find the singular values of $$X$$, we take the square roots of the non-zero eigenvalues of $$X^TX$$ (which are the same as the non-zero eigenvalues of $$XX^T$$).

$$\sigma_i = \sqrt{\lambda_i}$$

Why is it guaranteed that the eigenvalues of $$X^TX$$ are non-negative? (Hint: What does this have to do with [Problem 13](#problem-13)?)

<details markdown="1"><summary>Solution</summary>

The matrix $$X^T X$$ is always symmetric. Also, for any vector $$\vec v$$,

$$\vec v^T X^T X \vec v = (X\vec v)^T (X\vec v) = \|X\vec v\|^2 \geq 0$$

So $$X^T X$$ is positive semidefinite.

By Problem 13, every positive semidefinite matrix has non-negative eigenvalues. That is why taking square roots here is always possible.

</details>

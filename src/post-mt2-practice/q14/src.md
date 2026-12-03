Prove that if $$\vec u$$ and $$\vec v$$ are eigenvectors of the symmetric matrix $$S$$ corresponding to different eigenvalues, then $$\vec u$$ and $$\vec v$$ are orthogonal. This is the essence of the spectral theorem.

<details markdown="1"><summary>Solution</summary>

Suppose

$$S\vec u = \lambda \vec u, \qquad S\vec v = \mu \vec v,$$

with $$\lambda \neq \mu$$. Since $$S$$ is symmetric, $$S^T = S$$. Now compute $$\vec u^T S \vec v$$ in two ways:

$$\vec u^T S \vec v = \vec u^T (\mu \vec v) = \mu \vec u^T \vec v,$$

and also

$$\vec u^T S \vec v = (S\vec u)^T \vec v = (\lambda \vec u)^T \vec v = \lambda \vec u^T \vec v$$

So

$$\lambda \vec u^T \vec v = \mu \vec u^T \vec v$$

Rearranging gives

$$(\lambda - \mu)\vec u^T \vec v = 0$$

Since $$\lambda \neq \mu$$, it must be the case that $$\vec u^T \vec v = 0$$. Therefore, $$\vec u$$ and $$\vec v$$ are orthogonal.

This proof was also in [Chapter 9.5](https://notes.eecs245.org/eigenvalues-and-eigenvectors/symmetric-matrices-spectral-theorem/#the-spectral-theorem).

</details>

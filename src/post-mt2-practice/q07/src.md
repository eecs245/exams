Suppose $$A$$ is an $$n \times n$$ matrix with characteristic polynomial $$p(\lambda) = \lambda^3 (2 - \lambda)(4 - \lambda)$$.

Fill in the blank: $$A$$ is diagonalizable if and only if $$\text{rank}(A) = \_\_\_\_$$.

<details markdown="1"><summary>Solution</summary>

<center><iframe loading="lazy" width="560" height="315" src="https://www.loom.com/embed/16e913f28c0140999769f34d52cf719e" title="Problem 4 walkthrough" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe></center>

The eigenvalue $$0$$ has algebraic multiplicity 3, while $$2$$ and $$4$$ each have algebraic multiplicity 1. So $$A$$ is diagonalizable if and only if the eigenspace for $$\lambda = 0$$ has dimension 3, since this would mean the geometric multiplicity of each eigenvalue is equal to its algebraic multiplicity.

But the eigenspace for $$\lambda = 0$$ is just $$\text{nullsp}(A)$$. So we need

$$\text{dim}(\text{nullsp}(A)) = 3$$

By rank-nullity, that means

$$\text{rank}(A) = 5 - 3 = 2$$

So, $$A$$ is invertible if and only if $$\text{rank}(A) = 2$$, and the blank is $$\boxed{2}$$.

</details>

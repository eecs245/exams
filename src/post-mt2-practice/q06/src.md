In each part, answer the following questions about the $$n \times n$$ matrix $$A$$:

- What is the value of $$n$$?
- Is $$A$$ invertible?
- Is $$A$$ diagonalizable, or is it impossible to tell?

1. $$A$$ has characteristic polynomial $$p(\lambda) = \lambda^3 - 16\lambda$$.

2. $$A$$ has characteristic polynomial $$p(\lambda) = (2 - \lambda)(4 - \lambda)(5 - \lambda)^2$$.

<details markdown="1"><summary>Solution</summary>

**Part 1**

$$p(\lambda) = \lambda^3 - 16\lambda = \lambda(\lambda - 4)(\lambda + 4)$$

So:

- $$n = 3$$, since the characteristic polynomial has degree 3.
- $$A$$ is **not** invertible, since $$0$$ is an eigenvalue.
- $$A$$ **is** diagonalizable, since it has 3 distinct eigenvalues.

<br>

**Part 2**

$$p(\lambda) = (2 - \lambda)(4 - \lambda)(5 - \lambda)^2$$

So:

- $$n = 4$$, since the characteristic polynomial has degree 4.
- $$A$$ **is** invertible, since none of its eigenvalues are 0.
- It is **impossible to tell** whether $$A$$ is diagonalizable. The repeated eigenvalue $$5$$ has algebraic multiplicity 2, but its eigenspace could be either 1-dimensional or 2-dimensional.

</details>

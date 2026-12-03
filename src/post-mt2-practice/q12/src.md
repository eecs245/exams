1. Suppose $$A$$ has an eigenvalue of $$\lambda$$. Show that $$A^k$$ has an eigenvalue of $$\lambda^k$$ with the same eigenvector.
1. The converse of the statement above is false --- that is, just because $$A^k$$ has an eigenvalue of $$\lambda^k$$, it does not mean $$A$$ has an eigenvalue of $$\lambda$$. Find a counterexample, by finding a matrix $$A$$ such that $$A^2$$ has an eigenvalue of $$-1$$ such that $$A$$ has no real eigenvalues. Is $$A$$ diagonalizable?

<details markdown="1"><summary>Solution</summary>

**Part 1**

If $$A\vec v = \lambda \vec v$$, then

$$A^2 \vec v = A(A\vec v) = A(\lambda \vec v) = \lambda A\vec v = \lambda^2 \vec v$$

Repeating this same argument gives

$$A^k \vec v = \lambda^k \vec v$$

So $$A^k$$ has eigenvalue $$\lambda^k$$ with the same eigenvector.

<br>

**Part 2**

Now, we need to show that the converse of the statement in Part 1 is false. That is, we need to find a matrix $$A$$ such that $$A^2$$ has an eigenvalue of $$-1$$, but $$A$$ has no real eigenvalues.

For a counterexample, take

$$A = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$$

Then

$$A^2 = \begin{bmatrix} -1 & 0 \\ 0 & -1 \end{bmatrix} = -I,$$

so $$A^2$$ has eigenvalue $$-1$$. But $$A$$ has no real eigenvalues; its eigenvalues are $$i$$ and $$-i$$.

The source of the issue is that $$A$$ is not diagonalizable, since it does not even have a real eigenvector. (What linear transformation does $$A$$ represent?)

</details>

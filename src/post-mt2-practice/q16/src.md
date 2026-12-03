Recall, a symmetric matrix $$A$$ is positive semidefinite if $$\vec v^T A \vec v \geq 0$$ for all $$\vec v \in \mathbb{R}^n$$.

1. Are all positive semidefinite matrices invertible?
1. Are all positive semidefinite matrices diagonalizable?
1. If we change positive semidefinite to positive definite, how do the answers to the previous statements change?
1. Fill in the blanks: A symmetric matrix $$A$$ is positive semidefinite if and only if all of its eigenvalues are ________.
1. Draw a Venn diagram of the relationship between the following sets of square matrices: positive semidefinite, positive definite, symmetric, diagonalizable, and invertible.

<details markdown="1"><summary>Solution</summary>

<center><iframe loading="lazy" width="560" height="315" src="https://www.loom.com/embed/aea647a2947c4fefa5439afe0fc6acb5" title="Problem 13 walkthrough" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe></center>

1. Are all positive semidefinite matrices invertible? **No.** The zero matrix is positive semidefinite, since $$\vec v^T 0_{n \times n} \vec v = 0 \geq 0$$ for all $$\vec v \in \mathbb{R}^n$$, but it is not invertible.
2. Are all positive semidefinite matrices diagonalizable? **Yes.** Positive semidefinite matrices are symmetric, and every real symmetric matrix is diagonalizable.
3. If we strengthen this to positive definite, then both answers become **yes**. Positive definite matrices are symmetric, hence diagonalizable, and all of their eigenvalues are strictly positive, so they are invertible (because 0 is guaranteed to not be an eigenvalue).
4. A symmetric matrix $$A$$ is positive semidefinite if and only if all of its eigenvalues are **non-negative**.
5. The video above draws the Venn diagram.

</details>

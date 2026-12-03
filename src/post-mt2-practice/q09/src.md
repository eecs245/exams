Suppose $$A$$ is a diagonalizable $$3 \times 3$$ matrix with eigenvalue decomposition $$A = V \Lambda V^{-1}$$.

Suppose $$\vec v_1$$, $$\vec v_2$$, and $$\vec v_3$$ are the columns of $$V$$, and suppose $$\vec x \in \mathbb{R}^3$$ is some other vector such that

$$x = 3 \vec v_1 - 2 \vec v_2 + 4 \vec v_3, \qquad A \vec x = 15 \vec v_1 - 8 \vec v_3$$

1. Why is it guaranteed that no other linear combination of $$\vec v_1$$, $$\vec v_2$$, and $$\vec v_3$$ can equal $$\vec x$$?

2. Find $$V^{-1} \vec x$$.

3. What are the eigenvalues of $$A$$?

<details markdown="1"><summary>Solution</summary>

<center><iframe loading="lazy" width="560" height="315" src="https://www.loom.com/embed/ffc2db21fe4a4c0892d8de7ec5dfbde5" title="Problem 6 walkthrough" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe></center>

Since $$A$$ is diagonalizable, the columns of $$V$$ – which are the eigenvectors of $$A$$ – are linearly independent. So $$\vec v_1, \vec v_2, \vec v_3$$ form a basis for $$\mathbb{R}^3$$, and coordinates in a basis are unique (i.e, the linear combinations of linearly independent vectors are unique). That is why no other linear combination of these three vectors can equal $$\vec x$$.

Because $$V$$ has columns $$\vec v_1, \vec v_2, \vec v_3$$, the vector $$V^{-1}\vec x$$ contains the coefficients on the basis vectors $$\vec v_1, \vec v_2, \vec v_3$$ that sum to $$\vec x$$:

$$V^{-1}\vec x = \begin{bmatrix} 3 \\ -2 \\ 4 \end{bmatrix}$$

Now, note that

$$
\begin{align*}
A \vec x &= A(3 \vec v_1 - 2 \vec v_2 + 4 \vec v_3) \\
         &= 3A\vec v_1 - 2A\vec v_2 + 4A\vec v_3 \\
         &= 3\lambda_1 \vec v_1 - 2\lambda_2 \vec v_2 + 4\lambda_3 \vec v_3
\end{align*}
$$

But we were also told that

$$A \vec x = 15 \vec v_1 - 8 \vec v_3$$

Matching coefficients gives

$$3\lambda_1 = 15,\qquad -2\lambda_2 = 0,\qquad 4\lambda_3 = -8,$$

so

$$\lambda_1 = 5,\qquad \lambda_2 = 0,\qquad \lambda_3 = -2$$

</details>

Consider the matrix $$X$$ whose singular value decomposition is given by

$$X = \underbrace{\begin{bmatrix} 1/2 & 1/2 & 1/2 & 1/2
\\ 1/2 & 1/2 & -1/2 & -1/2
\\ 1/2 & -1/2 & 1/2 & -1/2
\\ 1/2 & -1/2 & -1/2 & 1/2 \end{bmatrix}}_{U} \underbrace{\begin{bmatrix} 8 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}}_{\Sigma} \underbrace{\begin{bmatrix} \sqrt{2}/2 & \sqrt{2}/2 & 0 \\ -\sqrt{2}/2 & \sqrt{2}/2 & 0 \\ 0 & 0 & 1 \end{bmatrix}}_{V^T}$$

1. Find the best rank-one approximation of $$X$$.
2. Let $$X_1$$ be the matrix you found in the previous part. In [Homework 11, Problem 2](https://eecs245.org/wn26/resources/homeworks/hw11/#problem-2-svd-fundamentals-18-pts), you were introduced to the Frobenius norm of a matrix, which can be thought of as the length of the norm of the matrix, if you think of it as one long $$n \times d$$ vector. Explain why the Frobenius norm of $$X - X_1$$ is equal to $$\sqrt{3^2 + 1^2} = \sqrt{10}$$.
3. Find the best rank-two approximation of $$X$$. There's no need to work out the entire calculation, but make sure you know how to do it.

<details markdown="1"><summary>Solution</summary>

1. The best rank-one approximation keeps only the largest singular value:
    $$X_1 = \sigma_1 \vec u_1 \vec v_1^T$$

    Here,

    $$\vec u_1 = \begin{bmatrix} 1/2 \\ 1/2 \\ 1/2 \\ 1/2 \end{bmatrix}, \qquad
    \vec v_1^T = \begin{bmatrix} \sqrt{2}/2 & \sqrt{2}/2 & 0 \end{bmatrix}, \qquad
    \sigma_1 = 8$$

    So

    $$X_1 = 8 \vec u_1 \vec v_1^T
    = \begin{bmatrix}
    2\sqrt{2} & 2\sqrt{2} & 0 \\
    2\sqrt{2} & 2\sqrt{2} & 0 \\
    2\sqrt{2} & 2\sqrt{2} & 0 \\
    2\sqrt{2} & 2\sqrt{2} & 0
    \end{bmatrix}$$

2. Now, $$X - X_1 = 3\vec u_2 \vec v_2^T + 1 \vec u_3 \vec v_3^T$$.

    Think of $$3 \vec u_2 \vec v_2^T + 1 \vec u_3 \vec v_3^T$$ itself as a rank-two matrix, made up of a sum of two rank-one matrices, broken into its SVD summation form.

    Using that logic, and the fact from [Homework 11, Problem 3](https://eecs245.org/wn26/resources/homeworks/hw11/#problem-3-frobenius-norm-and-low-rank-approximation-22-pts), that the Frobenius norm of a matrix is equal to the sum of the squares of its singular values, we have

    $$\|X - X_1\|_F^2 = 3^2 + 1^2 = 10$$

    which means

    $$\|X - X_1\|_F = \sqrt{10}$$

3. The best rank-two approximation is

    $$X_2 = \sigma_1 \vec u_1 \vec v_1^T + \sigma_2 \vec u_2 \vec v_2^T = 8 \begin{bmatrix} 1/2 \\ 1/2 \\ 1/2 \\ 1/2 \end{bmatrix} \begin{bmatrix} \sqrt{2}/2 & \sqrt{2}/2 & 0 \end{bmatrix} + 3 \begin{bmatrix} 1/2 \\ 1/2 \\ -1/2 \\ -1/2 \end{bmatrix} \begin{bmatrix} -\sqrt{2}/2 & \sqrt{2}/2 & 0 \end{bmatrix}$$

</details>

Let $$X = U \Sigma V^T$$ be singular value decomposition of some $$n \times d$$ matrix $$X$$, and let $$P = U \Sigma$$. Suppose we compute the singular value decomposition of $$P$$ into

$$P = U_P \Sigma_P V_P^T$$

What is $$V_P^T$$? Think about your answer **conceptually**, not just algebraically. *Hint: What is $$P^TP$$ in terms of $$U$$ and $$\Sigma$$?*

<details markdown="1"><summary>Solution</summary>

$$P^TP = (U \Sigma)^T (U \Sigma) = \Sigma^T U^T U \Sigma = \Sigma^T \Sigma$$

$$P^TP$$ is a diagonal matrix! The values along the diagonal are the squares of the singular values of $$X$$. In

$$P = U_P \Sigma_P V_P^T$$

the matrix $$V_P$$ contains the eigenvectors of $$P^TP$$ in its columns. But the eigenvectors of a diagonal matrix are the standard basis vectors - $$\vec v_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \\ \vdots \\ 0 \end{bmatrix}, \vec v_2 = \begin{bmatrix} 0 \\ 1 \\ 0 \\ \vdots \\ 0 \end{bmatrix}, \ldots, \vec v_d = \begin{bmatrix} 0 \\ 0 \\ 0 \\ \vdots \\ 1 \end{bmatrix}$$. So,

$$V_P = I = V_P^T$$

Note that there are actually several possible answers. For instance, if we negate the first column of $$V_P$$ (replacing the top-left value with $$-1$$), we could get the same decomposition of $$P = U_P \Sigma_P V_P^T$$ as long as we also negative the first column of $$U_P$$, maintaining the relationship that

$$P V_P = U_P \Sigma_P$$

It is also possible to shuffle some of the columns of $$V_P$$, in the event there are repeated singular values in the diagonal of $$\Sigma_P$$. The fact that $$V_P^T = I$$ is the most natural choice though.

</details>

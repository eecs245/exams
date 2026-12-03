Suppose $$\tilde X$$ is a mean-centered $$n \times d$$ matrix, and let $$\tilde X = U \Sigma V^T$$ be the singular value decomposition of $$\tilde X$$. All we are given is that

$$
\Sigma = \begin{bmatrix} 10 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 0.1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}
$$

1. What is the variance of the second principal component?
2. What proportion of the total variance in $$\tilde X$$ is accounted for by the first principal component? The second? The first and second together?

<details markdown="1"><summary>Solution</summary>

1. The variance of the $$j$$-th principal component is $$\sigma_j^2/n$$. Since $$\Sigma$$ is $$5 \times 3$$, we have $$n = 5$$. So the variance of the second principal component is

    $$\frac{3^2}{5} = \frac{9}{5}$$

2. For the proportions of variance explained, use the squared singular values:

    $$10^2 = 100, \qquad 3^2 = 9, \qquad 0.1^2 = 0.01$$

    So the total variance is proportional to

    $$100 + 9 + 0.01 = 109.01$$

    Therefore:

    - First principal component: $$\frac{100}{109.01} \approx 91.7\%$$
    - Second principal component: $$\frac{9}{109.01} \approx 8.3\%$$
    - First and second together: $$\frac{109}{109.01} \approx 99.99\%$$

</details>

Let $$X$$ be a $$20 \times 3$$ matrix, let $$\tilde X$$ be the centered version of $$X$$, and let $$\tilde X = U \Sigma V^T$$ be the singular value decomposition of $$\tilde X$$.

Suppose the variances of the 3 columns of $$\tilde X$$ are $$125$$, $$20$$, and $$5$$, respectively. What is the **smallest possible value** of $$\sigma_1$$, the largest singular value of $$\tilde X$$?

<details markdown="1"><summary>Solution</summary>

<center><iframe loading="lazy" width="560" height="315" src="https://www.youtube.com/embed/M5pWddThZEo" title="Problem 22 walkthrough" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></center>

Remember that $$\sigma_1$$ is the largest singular value of $$\tilde X$$, meaning it is the square root of the largest eigenvalue of $$\tilde X^T \tilde X$$. It is defined such that

$$\frac{\sigma_1^2}{n}$$

is the variance of the first principal component (new feature). What this question is really asking is **what is the lower bound on the variance of the first principal component?**

The "base case", if you will, is when the first principal component (new feature) is just the column of $$\tilde X$$ with the largest variance. This would correspond to $$\vec v_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}$$. If this is the case, then the variance of the first principal component is $$125$$, and so

$$\frac{\sigma_1^2}{n} = 125 \implies \sigma_1^2 = 125 \cdot 20 \implies \sigma_1 = \sqrt{2500} = 50$$

But since this is the naïve solution, we know for sure that whatever $$\vec v_1$$ actually is cannot lead to a smaller $$\sigma_1$$ than this. So, the smallest possible value of $$\sigma_1$$ is $$\boxed{50}$$.
</details>

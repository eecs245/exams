Suppose $$X$$ is a $$51 \times 5$$ matrix, whose **first 3 rows** are given by

$$\text{first 3 rows of } X = \begin{bmatrix} 3 & 12 & 5 & 1 & 5 \\ 3 & 4 & 8 & 2 & 1 \\ 1 & 2 & 7 & 2 & 1 \end{bmatrix}$$

Consider the following information about the columns of $$X$$.

| | Column 1 | Column 2 | Column 3 | Column 4 | Column 5 |
|---|---|---|---|---|---|
| Mean | 2 | 3 | 10 | 5 | 1 |
| Variance | 0.3 | 0.3 | _ | 0.3 | 0.3 |

Let $$\tilde X$$ be the mean-centered version of $$X$$, and let $$\tilde X = U \Sigma V^T$$ be the singular value decomposition of $$\tilde X$$.

Suppose the values along the diagonal of $$\Sigma$$ are $$9$$, $$4$$, $$2$$, $$1$$, and $$0$$.

1. What is $$\text{rank}(\tilde X)$$? (Note: $$\text{rank}(\tilde X)$$ is not necessarily equal to $$\text{rank}(X)$$: it is possible for $$\text{rank}(\tilde X)$$ to equal $$\text{rank}(X) - 1$$. Think about why this is the case!)
2. We want to choose the first $$k$$ principal components, such that at least $$95\%$$ of the variance in $$X$$ is accounted for. What is the smallest possible value of $$k$$ that we can choose?
3. Notice that the table provided does not include the variance of column $$3$$. Given all the information above, what is the variance of column $$3$$?
4. Suppose $$\vec v_3 = \begin{bmatrix}  0 \\ 0 \\ 0 \\ 4/5 \\ 3/5 \end{bmatrix}$$ is the third column of $$V$$. What is the **first entry** of $$\vec u_3$$, the third column of $$U$$? *Hint: Remember that $$U \Sigma V^T$$ is the singular value decomposition of $$\tilde X$$, not $$X$$.*
5. Prove that the entries of $$\tilde X \vec w$$ sum to 0, for any $$\vec w \in \mathbb{R}^5$$.
6. Which of these four plots visualizes principal component 2 vs. principal component 1?

<center><img src="imgs/pc-4-plots.png" alt="Principal component 2 vs. principal component 1" style="width: 50%; height: auto;"></center>

<details markdown="1"><summary>Solution</summary>

<center><iframe loading="lazy" width="560" height="315" src="https://www.loom.com/embed/c1db77f7a58e4d58add90e555409bab3" title="Problem 21 walkthrough" frameborder="0" webkitallowfullscreen mozallowfullscreen allowfullscreen></iframe></center>

1. Since the non-zero singular values are $$9, 4, 2, 1$$, the rank is

    $$\text{rank}(\tilde X) = 4$$

2. The proportion of variance explained by the first $$k$$ principal components comes from the squared singular values. Here,

    $$9^2 + 4^2 + 2^2 + 1^2 = 81 + 16 + 4 + 1 = 102$$

    Using the first principal component alone gives

    $$\frac{81}{102} \approx 79.4\%$$

    Using the first two gives

    $$\frac{81 + 16}{102} = \frac{97}{102} \approx 95.1\%$$

    So the smallest possible value of $$k$$ is $$\boxed{2}$$.

3. Now use the fact that the total variance in $$X$$ equals

    $$\frac{1}{n}\sum_{j=1}^r \sigma_j^2 = \frac{102}{51} = 2$$

    So the five column variances must add to 2. Four of them are already given:

    $$0.3 + 0.3 + 0.3 + 0.3 = 1.2$$

    Therefore, the missing variance is

    $$2 - 1.2 = 0.8$$

4. The first row of $$\tilde X$$ is

    $$\begin{bmatrix} 3-2 & 12-3 & 5-10 & 1-5 & 5-1 \end{bmatrix} \\
    = \begin{bmatrix} 1 & 9 & -5 & -4 & 4 \end{bmatrix}$$

    Since $$\tilde X \vec v_3 = \sigma_3 \vec u_3$$ and $$\sigma_3 = 2$$, the first entry of $$\vec u_3$$ should be

    $$\frac{1}{2}\begin{bmatrix} 1 & 9 & -5 & -4 & 4 \end{bmatrix}
    \begin{bmatrix} 0 \\ 0 \\ 0 \\ 4/5 \\ 3/5 \end{bmatrix}
    = \frac{1}{2}\left(-16/5 + 12/5\right)
    = -2/5$$

    So, the answer is $$\boxed{-2/5}$$. **Note that these numbers are slightly different than in the video.**

5. Let $$\vec 1$$ be the length-51 vector of all 1s. Since $$\tilde X$$ is mean-centered, each of its columns sums to 0, which means

    $$\vec 1^T \tilde X = \vec 0^T$$

    So for any $$\vec w \in \mathbb{R}^5$$,

    $$\vec 1^T (\tilde X \vec w) = (\vec 1^T \tilde X)\vec w = \vec 0^T \vec w = 0$$

    But $$\vec 1^T (\tilde X \vec w)$$ is exactly the sum of the entries of $$\tilde X \vec w$$, so those entries sum to 0.

6. The correct plot is **Plot D**.

    First, since principal components are computed from the mean-centered matrix $$\tilde X$$, the plot should be centered at the origin. Also, since the two axes are principal component directions, PC1 and PC2 should be uncorrelated, rather than having a clear positive or negative correlation.

    Now compare the spread along the two axes. The variance of PC1 is $$\sigma_1^2/n$$, and the variance of PC2 is $$\sigma_2^2/n$$. But when we visually compare the spread of points in a plot, we are comparing standard deviations, not variances. Standard deviations are in the same units as the original data; variance is in squared units.

    So the standard deviation of PC1 is $$\sigma_1/\sqrt{n}$$, while the standard deviation of PC2 is $$\sigma_2/\sqrt{n}$$. Their ratio is therefore

    $$\frac{\sigma_1/\sqrt{n}}{\sigma_2/\sqrt{n}} = \frac{\sigma_1}{\sigma_2} = \frac{9}{4}$$

    So PC1 should look a little more than twice as spread out as PC2, not about five times as spread out. Plot D is centered at the origin, shows no correlation between PC1 and PC2, and has roughly this ratio of spreads, so Plot D is the best match.

</details>

Suppose $$A$$ is a $$3 \times 3$$ matrix such that the eigenspace for $$\lambda = 1$$ is the line spanned by $$\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$$, and the eigenspace for $$\lambda = -5$$ is the plane $$2x - 3y + 4z = 0$$.

1. Why is $$A$$ diagonalizable?
2. Find matrices $$V$$ and $$\Lambda$$ such that $$A = V \Lambda V^{-1}$$.

<details markdown="1"><summary>Solution</summary>

<center><iframe loading="lazy" width="560" height="315" src="https://www.youtube.com/embed/tGyqgj-378U?si=J5ydwrAqTIiZuKAF" title="Problem 2 walkthrough" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></center>

The eigenspace for $$\lambda = 1$$ is 1-dimensional, and the eigenspace for $$\lambda = -5$$ is a plane, so it is 2-dimensional. That gives us 3 linearly independent eigenvectors in $$\mathbb{R}^3$$, which is exactly what we need for diagonalizability.

One eigenvector for $$\lambda = 1$$ is

$$\vec v_1 = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}$$

To find two eigenvectors in the plane $$2x - 3y + 4z = 0$$, we can choose convenient values:

- If $$y = 2$$ and $$z = 0$$, then $$x = 3$$, so one choice is $$\vec v_2 = \begin{bmatrix} 3 \\ 2 \\ 0 \end{bmatrix}$$
- If $$y = 0$$ and $$z = 1$$, then $$x = -2$$, so another choice is $$\vec v_3 = \begin{bmatrix} -2 \\ 0 \\ 1 \end{bmatrix}$$

So one valid answer is

$$V = \begin{bmatrix} 1 & 3 & -2 \\ 2 & 2 & 0 \\ 2 & 0 & 1 \end{bmatrix}, \qquad \Lambda = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -5 & 0 \\ 0 & 0 & -5 \end{bmatrix}$$

</details>

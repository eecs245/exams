Consider the function

$$f(x, y) = \frac{8xy + 15y^2}{x^2 + y^2}$$

visualized [here on Desmos](https://www.desmos.com/3d/qzawsle26j).

The goal of this problem is to find the minimum and maximum values of $$f(x, y)$$, **without** taking any partial derivatives. You might want to review [Chapter 9.6](https://notes.eecs245.org/eigenvalues-and-eigenvectors/rayleigh-quotient/).

1. Write the numerator of $$f(x, y)$$ as a quadratic form, $$\vec x^T A \vec x$$, where $$\vec x = \begin{bmatrix} x \\ y \end{bmatrix}$$ and $$A$$ is a $$2 \times 2$$ matrix.
1. Using the quadratic form, find the minimum and maximum values of $$f(x, y)$$.
1. There are infinitely many points that minimize $$f(x, y)$$ and infinitely many points that maximize $$f(x, y)$$. Where do these points lie?

<details markdown="1"><summary>Solution</summary>

We want

$$\vec x^T A \vec x = 8xy + 15y^2$$

So we can take

$$A = \begin{bmatrix} 0 & 4 \\ 4 & 15 \end{bmatrix}$$

since

$$
\begin{align*}
\vec x^T A \vec x = \begin{bmatrix} x & y \end{bmatrix}
\begin{bmatrix} 0 & 4 \\ 4 & 15 \end{bmatrix}
\begin{bmatrix} x \\ y \end{bmatrix}
&= \begin{bmatrix} x & y \end{bmatrix}
\begin{bmatrix} 0x + 4y \\ 4x + 15y \end{bmatrix} \\
&= 4xy + 4xy + 15y^2 \\
&= 8xy + 15y^2
\end{align*}
$$

That means

$$f(x, y) = \frac{\vec x^T A \vec x}{\vec x^T \vec x}$$

which is a Rayleigh quotient. So its maximum and minimum values are the largest and smallest eigenvalues of $$A$$, as discussed in [Chapter 9.6](https://notes.eecs245.org/eigenvalues-and-eigenvectors/rayleigh-quotient/).

What are those eigenvalues? The characteristic polynomial of $$A$$ is

$$\det(A - \lambda I) = \begin{vmatrix} -\lambda & 4 \\ 4 & 15 - \lambda \end{vmatrix}
= \lambda^2 - 15\lambda - 16$$

so the eigenvalues are

$$\lambda = \frac{15 \pm 17}{2}$$

meaning

$$\lambda_{\max} = 16, \qquad \lambda_{\min} = -1$$

So the maximum value of $$f(x, y)$$ is $$\boxed{16}$$ and the minimum value is $$\boxed{-1}$$. The graph on Desmos corroborates this.

The maximizing points lie on the eigenspace for $$\lambda = 16$$, which is the line $$y = 4x$$ (i.e. the span of the vector $$\begin{bmatrix} 1 \\ 4 \end{bmatrix}$$). The minimizing points lie on the eigenspace for $$\lambda = -1$$, which is the line $$y = -x/4$$ (i.e. the span of the vector $$\begin{bmatrix} 4 \\ -1 \end{bmatrix}$$). Excluding $$ (0,0) $$, every point on those lines gives the corresponding extremum.

</details>

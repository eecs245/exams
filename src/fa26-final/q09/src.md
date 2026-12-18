<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">8 pts</span> Consider the matrix

<div class="math-display">
$$
A=\begin{bmatrix}5&a\\\\2&b\end{bmatrix}
$$
</div>

 Each column of <span class="math-inline">\\(A\\)</span> sums to 7, and <span class="math-inline">\\(\begin{bmatrix}-3\\\\1\end{bmatrix}\\)</span> is an eigenvector of <span class="math-inline">\\(A\\)</span> with eigenvalue <span class="math-inline">\\(\lambda&#95;1\\)</span>.

Find <span class="math-inline">\\(\lambda&#95;1\\)</span> and <span class="math-inline">\\(\lambda&#95;2\\)</span>, the two eigenvalues of <span class="math-inline">\\(A\\)</span>. Give your answers as numbers with no variables.

<details markdown="1"><summary>Solution</summary>

The second column sums to 7, so <span class="math-inline">\\(a+b=7\\)</span>. Since we're also given an eigenvector, let's write out the eigenvector equation.

<div class="math-display">
$$
\begin{bmatrix}5&a\\\\2&b\end{bmatrix}\begin{bmatrix}-3\\\\1\end{bmatrix}
=\begin{bmatrix}-15+a\\\\-6+b\end{bmatrix}
=\lambda_1\begin{bmatrix}-3\\\\1\end{bmatrix}
=\begin{bmatrix}-3\lambda_1\\\\\lambda_1\end{bmatrix}
$$
</div>

 Equating the corresponding components gives us two equations.

<div class="math-display">
$$
\begin{align*}
-15+a&=-3\lambda_1\\\\
-6+b&=\lambda_1
\end{align*}
$$
</div>

We know <span class="math-inline">\\(a+b\\)</span>, so let's **add** the two equations!

<div class="math-display">
$$
-21+\underbrace{a+b}_{7}=-3\lambda_1+\lambda_1
\quad\Longrightarrow\quad -14=-2\lambda_1
\quad\Longrightarrow\quad \boxed{\lambda_1=7}
$$
</div>

 The second equation now gives <span class="math-inline">\\(-6+b=7\\)</span>, so <span class="math-inline">\\(b=13\\)</span>. The trace is the sum of the eigenvalues, so

<div class="math-display">
$$
5+13=7+\lambda_2\quad\Longrightarrow\quad\boxed{\lambda_2=11}
$$
</div>

 We can check both answers. Since <span class="math-inline">\\(a=7-13=-6\\)</span>, we have

<div class="math-display">
$$
A=\begin{bmatrix}5&-6\\\\2&13\end{bmatrix}
\qquad\qquad
\det(A)=5(13)-(-6)(2)=77=7\cdot 11
$$
</div>

 As expected, the determinant is the product of the eigenvalues.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">6 pts</span> Below are the characteristic polynomials of three different <span class="math-inline">\\(3\times 3\\)</span> matrices. For each characteristic polynomial, determine whether the corresponding matrix is invertible and/or diagonalizable, or state whether it is impossible to determine given the information provided.

(By *diagonalizable*, we mean that the matrix has an eigenvalue decomposition <span class="math-inline">\\(A=V\Lambda V^{-1}\\)</span> in which both <span class="math-inline">\\(V\\)</span> and <span class="math-inline">\\(\Lambda\\)</span> have real-valued entries.)

<ol class="roman">
<li markdown="1">
<span class="math-inline">\\(p(\lambda)=-\lambda(3-\lambda)(-3-\lambda)\\)</span>
</li>
<li markdown="1">
<span class="math-inline">\\(p(\lambda)=(-3-\lambda)(3-\lambda)^2\\)</span>
</li>
<li markdown="1">
<span class="math-inline">\\(p(\lambda)=-\lambda(3+\lambda^2)\\)</span>
</li>
</ol>

<details markdown="1"><summary>Solution</summary>

Recall that a matrix is invertible if and only if 0 isn't an eigenvalue. For diagonalizability, we're looking for three linearly independent real eigenvectors.

<ol class="roman">
<li markdown="1">
The eigenvalues are <span class="math-inline">\\(0\\)</span>, <span class="math-inline">\\(3\\)</span>, and <span class="math-inline">\\(-3\\)</span>. The 0 makes the matrix **non-invertible**. The three distinct real eigenvalues guarantee three linearly independent eigenvectors, so it's **diagonalizable**.
</li>
<li markdown="1">
The eigenvalues are <span class="math-inline">\\(-3\\)</span>, <span class="math-inline">\\(3\\)</span>, and <span class="math-inline">\\(3\\)</span>, so the matrix is **invertible**. The algebraic multiplicity of 3 is 2. Is its geometric multiplicity 1 or 2? Consider

<div class="math-display">
$$
B=\begin{bmatrix}-3&0&0\\\\0&3&0\\\\0&0&3\end{bmatrix}
```python
\qquad\qquad
C=\begin{bmatrix}-3&0&0\\\\0&3&1\\\\0&0&3\end{bmatrix}
```
$$
</div>

 Both are triangular with the same diagonal, so they have the same characteristic polynomial. <span class="math-inline">\\(B\\)</span> is already diagonal. To see what happens with <span class="math-inline">\\(C\\)</span>, let's find its 3-eigenspace.

<div class="math-display">
$$
(C-3I)\vec x
    =\begin{bmatrix}-6&0&0\\\\0&0&1\\\\0&0&0\end{bmatrix}
    \begin{bmatrix}x_1\\\\x_2\\\\x_3\end{bmatrix}
    =\begin{bmatrix}-6x_1\\\\x_3\\\\0\end{bmatrix}=\vec 0
$$
</div>

 This forces <span class="math-inline">\\(x&#95;1=x&#95;3=0\\)</span>, leaving only <span class="math-inline">\\(x&#95;2\\)</span> free. So the geometric multiplicity of 3 is 1, which is less than its algebraic multiplicity of 2. Hence, <span class="math-inline">\\(C\\)</span> isn't diagonalizable. It's **impossible to tell** which case we're in from the polynomial alone.
</li>
<li markdown="1">
Again, 0 is an eigenvalue, so the matrix is **non-invertible**. The equation <span class="math-inline">\\(\lambda^2+3=0\\)</span> has no real solutions. We can't fill a real diagonal matrix <span class="math-inline">\\(\Lambda\\)</span> with all three eigenvalues, so the matrix **isn't diagonalizable** under the given definition.
</li>
</ol>

</details>

</div>
</div>

</div>

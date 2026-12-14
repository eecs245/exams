Let <span class="math-inline">\\(S\\)</span> be a <span class="math-inline">\\(3 \times 3\\)</span> **symmetric** matrix with eigenvectors <span class="math-inline">\\(\vec v&#95;1\\)</span>, <span class="math-inline">\\(\vec v&#95;2\\)</span>, and <span class="math-inline">\\(\vec v&#95;3\\)</span> corresponding to eigenvalues <span class="math-inline">\\(5\\)</span>, <span class="math-inline">\\(2\\)</span>, and <span class="math-inline">\\(-1\\)</span>, respectively. Assume that each <span class="math-inline">\\(\vec v&#95;i\\)</span> is a unit vector.

Suppose <span class="math-inline">\\(\vec x \in \mathbb{R}^3\\)</span> and that

<div class="math-display">
$$
\vec x = 3\vec v_1 - 4\vec v_2 + \vec v_3
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">6 pts</span> Write <span class="math-inline">\\(S^2 \vec x\\)</span> as a linear combination of <span class="math-inline">\\(\vec v&#95;1\\)</span>, <span class="math-inline">\\(\vec v&#95;2\\)</span>, and <span class="math-inline">\\(\vec v&#95;3\\)</span>. Fill in each box with a number with no variables.

<span class="math-inline">\\(S^2 \vec x = \&#95;\&#95;\&#95;\&#95;\&#95;\&#95;  \vec v&#95;1 + \&#95;\&#95;\&#95;\&#95;\&#95;\&#95;  \vec v&#95;2 + \&#95;\&#95;\&#95;\&#95;\&#95;\&#95;  \vec v&#95;3\\)</span>

<details markdown="1"><summary>Solution</summary>

**Approach 1 -- Using the definition of an eigenvector.**

Let's start by multiplying <span class="math-inline">\\(\vec x\\)</span> by <span class="math-inline">\\(S\\)</span> just once.

<div class="math-display">
$$
\begin{align*}
S\vec x
&= S(3\vec v_1-4\vec v_2+\vec v_3) \\\\
&= 3(S\vec v_1)-4(S\vec v_2)+S\vec v_3 \\\\
&= 3(5\vec v_1)-4(2\vec v_2)+(-\vec v_3) \\\\
&= 15\vec v_1-8\vec v_2-\vec v_3
\end{align*}
$$
</div>

In the third step, we used the fact that <span class="math-inline">\\(S\vec v&#95;i=\lambda&#95;i\vec v&#95;i\\)</span>, by definition of an eigenvector.

What happens if we multiply both sides by <span class="math-inline">\\(S\\)</span> **again**? Each eigenvector gets multiplied by its corresponding eigenvalue again!

<div class="math-display">
$$
\begin{align*}
S^2\vec x
&= 15(S\vec v_1)-8(S\vec v_2)-S\vec v_3 \\\\
&= 15(5\vec v_1)-8(2\vec v_2)-(-\vec v_3) \\\\
&= \boxed{75\vec v_1-16\vec v_2+\vec v_3}
\end{align*}
$$
</div>

Notice that we haven't yet used the fact that <span class="math-inline">\\(S\\)</span> is symmetric, or that the <span class="math-inline">\\(\vec v&#95;i\\)</span>'s are unit vectors!

**Approach 2 -- Using the Spectral Theorem.**

Since <span class="math-inline">\\(S\\)</span> is symmetric, its eigenvectors corresponding to **different eigenvalues** are orthogonal. Since we're also told that they're unit vectors, we can write <span class="math-inline">\\(S=Q\Lambda Q^T\\)</span>, where

<div class="math-display">
$$
Q=\begin{bmatrix}
| & | & | \\\\
\vec v_1 & \vec v_2 & \vec v_3 \\\\
| & | & |
\end{bmatrix},
\qquad
\Lambda=\begin{bmatrix}
5 & 0 & 0 \\\\
0 & 2 & 0 \\\\
0 & 0 & -1
\end{bmatrix}.
$$
</div>

Now, here's the key observation. We're told that <span class="math-inline">\\(\vec x\\)</span> is a linear combination of the eigenvectors of <span class="math-inline">\\(S\\)</span>. But the eigenvectors of <span class="math-inline">\\(S\\)</span> are precisely the columns of <span class="math-inline">\\(Q\\)</span>! So,

<div class="math-display">
$$
\vec x=3\vec v_1-4\vec v_2+\vec v_3
=Q\begin{bmatrix}3\\\\-4\\\\1\end{bmatrix}.
$$
</div>

Putting everything together,

<div class="math-display">
$$
\begin{align*}
S^2\vec x
&=(Q\Lambda Q^T)^2Q\begin{bmatrix}3\\\\-4\\\\1\end{bmatrix} \\\\
&=Q\Lambda\underbrace{Q^TQ}_{I}\Lambda\underbrace{Q^TQ}_{I}
\begin{bmatrix}3\\\\-4\\\\1\end{bmatrix} \\\\
&=Q\Lambda^2\begin{bmatrix}3\\\\-4\\\\1\end{bmatrix} \\\\
&=Q\begin{bmatrix}
25 & 0 & 0 \\\\
0 & 4 & 0 \\\\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix}3\\\\-4\\\\1\end{bmatrix} \\\\
&=Q\begin{bmatrix}75\\\\-16\\\\1\end{bmatrix} \\\\
&=\boxed{75\vec v_1-16\vec v_2+\vec v_3}
\end{align*}
$$
</div>

In the last step, we again used the fact that a matrix-vector product is a linear combination of the columns of the matrix.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> What is the value of <span class="math-inline">\\(\lVert S\vec x \rVert^2\\)</span>?

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(24\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(26\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(218\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(290\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(5882\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> Not enough information</span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(24\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(26\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(218\\)</span></span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> <span class="math-inline">\\(290\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(5882\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> Not enough information</span></div>

**Approach 1 -- Using the definition of length.**

Conveniently, we already found <span class="math-inline">\\(S\vec x\\)</span> as an intermediate step in part (a)! So,

<div class="math-display">
$$
\begin{align*}
\lVert S\vec x\rVert^2
&=\lVert15\vec v_1-8\vec v_2-\vec v_3\rVert^2 \\\\
&=(15\vec v_1-8\vec v_2-\vec v_3)\cdot(15\vec v_1-8\vec v_2-\vec v_3)
\end{align*}
$$
</div>

If we were to expand this dot product, we'd end up with nine terms. Luckily, **six of them are 0**! Why?

-   Since <span class="math-inline">\\(S\\)</span> is symmetric and its three eigenvalues are distinct, its three eigenvectors are orthogonal to one another, by the Spectral Theorem. So, <span class="math-inline">\\(\vec v&#95;i\cdot\vec v&#95;j=0\\)</span> whenever <span class="math-inline">\\(i\neq j\\)</span>.

-   Since each eigenvector is a unit vector, <span class="math-inline">\\(\vec v&#95;i\cdot\vec v&#95;i=1\\)</span>.

So, for instance,

<div class="math-display">
$$
(15\vec v_1)\cdot(-8\vec v_2)
=-120\underbrace{(\vec v_1\cdot\vec v_2)}_{0}=0.
$$
</div>

The only terms that survive are the ones in which we dot an eigenvector with itself!

<div class="math-display">
$$
\begin{align*}
\lVert S\vec x\rVert^2
&=15^2\underbrace{(\vec v_1\cdot\vec v_1)}_{1}
+(-8)^2\underbrace{(\vec v_2\cdot\vec v_2)}_{1}
+(-1)^2\underbrace{(\vec v_3\cdot\vec v_3)}_{1} \\\\
&=225+64+1 \\\\
&=\boxed{290}
\end{align*}
$$
</div>

Notice that the question **never explicitly told us that the eigenvectors were orthogonal**. We had to deduce that using the fact that <span class="math-inline">\\(S\\)</span> is symmetric!

**Approach 2 -- Using the result from part (a).**

Alternatively, notice that

<div class="math-display">
$$
\begin{align*}
\lVert S\vec x\rVert^2
&=(S\vec x)^T(S\vec x) \\\\
&=\vec x^TS^TS\vec x \\\\
&=\vec x^TS^2\vec x
\end{align*}
$$
</div>

where the last equality follows from the fact that <span class="math-inline">\\(S\\)</span> is symmetric.

But we already know both <span class="math-inline">\\(\vec x\\)</span> and <span class="math-inline">\\(S^2\vec x\\)</span> from part (a)! So,

<div class="math-display">
$$
\begin{align*}
\lVert S\vec x\rVert^2
&=\left(Q\begin{bmatrix}3\\\\-4\\\\1\end{bmatrix}\right)^T
Q\begin{bmatrix}75\\\\-16\\\\1\end{bmatrix} \\\\
&=\begin{bmatrix}3 & -4 & 1\end{bmatrix}
\underbrace{Q^TQ}_{I}
\begin{bmatrix}75\\\\-16\\\\1\end{bmatrix} \\\\
&=3(75)+(-4)(-16)+1(1) \\\\
&=\boxed{290}
\end{align*}
$$
</div>

</details>

</div>
</div>

</div>

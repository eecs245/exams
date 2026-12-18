Suppose <span class="math-inline">\\(S\\)</span> is a <span class="math-inline">\\(2\times 2\\)</span> symmetric matrix with eigenvalues 3 and <span class="math-inline">\\(-3\\)</span>. For some unknown vector <span class="math-inline">\\(\vec x\in\mathbb R^2\\)</span>, we know that

<div class="math-display">
$$
S^2\vec x=\begin{bmatrix}27\\\\18\end{bmatrix}
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">5 pts</span> Find <span class="math-inline">\\(S^2\\)</span>. Write your answer as a matrix with no variables.

<em>Hint: What decomposition does the Spectral Theorem tell us <span class="math-inline">\\(S\\)</span> has? Also, <span class="math-inline">\\(A(cB)=cAB\\)</span> if <span class="math-inline">\\(A\\)</span> and <span class="math-inline">\\(B\\)</span> are matrices and <span class="math-inline">\\(c\\)</span> is a scalar.</em>

<details markdown="1"><summary>Solution</summary>

Since <span class="math-inline">\\(S\\)</span> is symmetric, the Spectral Theorem tells us we can choose an orthonormal basis of eigenvectors. Put these vectors in the columns of <span class="math-inline">\\(Q\\)</span>, in the same order as their eigenvalues along the diagonal of <span class="math-inline">\\(\Lambda\\)</span>. Then

<div class="math-display">
$$
S=Q\Lambda Q^T\qquad\qquad
\Lambda=\begin{bmatrix}3&0\\\\0&-3\end{bmatrix}
$$
</div>

 How can we possibly find <span class="math-inline">\\(S^2\\)</span> if we don't know <span class="math-inline">\\(Q\\)</span>? Let's square <span class="math-inline">\\(S\\)</span> and see what happens.

<div class="math-display">
$$
\begin{align*}
S^2&=(Q\Lambda Q^T)(Q\Lambda Q^T)
=Q\Lambda\underbrace{Q^TQ}_{I}\Lambda Q^T
=Q\Lambda^2Q^T\\\\
&=Q\begin{bmatrix}3^2&0\\\\0&(-3)^2\end{bmatrix}Q^T
=Q(9I)Q^T
=9QIQ^T
=9\underbrace{QQ^T}_{I}
=\boxed{\begin{bmatrix}9&0\\\\0&9\end{bmatrix}}
\end{align*}
$$
</div>

Intuitively, applying <span class="math-inline">\\(S\\)</span> twice scales one eigenvector by <span class="math-inline">\\(3\cdot 3\\)</span> and the other by <span class="math-inline">\\((-3)(-3)\\)</span>. Both get scaled by 9, so every linear combination of them does, too!
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">2 pts</span> Find <span class="math-inline">\\(\vec x\\)</span>.

<details markdown="1"><summary>Solution</summary>

From part (a), <span class="math-inline">\\(S^2\vec x=9I\vec x=9\vec x\\)</span>. So,

<div class="math-display">
$$
9\vec x=\begin{bmatrix}27\\\\18\end{bmatrix}
\quad\Longrightarrow\quad
\vec x=\frac{1}{9}\begin{bmatrix}27\\\\18\end{bmatrix}
=\boxed{\begin{bmatrix}3\\\\2\end{bmatrix}}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">3 pts</span> How many different matrices <span class="math-inline">\\(S\\)</span> satisfy **all** of the information above?

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 1</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 2</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 3</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 4</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> Infinitely many</span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 1</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 2</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 3</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 4</span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> Infinitely many</span></div>

**Infinitely many.** We know exactly what <span class="math-inline">\\(S^2\\)</span> is. What information about <span class="math-inline">\\(S\\)</span> did we lose when we squared it? We can no longer tell which directions got scaled by 3 and which got scaled by <span class="math-inline">\\(-3\\)</span>.

Pick **any** line through the origin in <span class="math-inline">\\(\mathbb R^2\\)</span> to be the 3-eigenspace. Take a unit vector along that line and a unit vector perpendicular to it as the two columns of <span class="math-inline">\\(Q\\)</span>. Then <span class="math-inline">\\(S=Q\Lambda Q^T\\)</span> is symmetric with the required eigenvalues. By part (a), its square is <span class="math-inline">\\(9I\\)</span>, so the same <span class="math-inline">\\(\vec x\\)</span> from part (b) works every time.

There are infinitely many choices of this line. Each gives a different matrix because it changes the eigenspace corresponding to 3.
</details>

</div>
</div>

</div>

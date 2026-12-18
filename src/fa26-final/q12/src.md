Suppose <span class="math-inline">\\(\tilde X\\)</span> is a **centered** <span class="math-inline">\\(16\times 2\\)</span> matrix in which each column has a mean of 0. The two columns give the centered scores of 16 students on Quizzes 1 and 2, respectively.

Let <span class="math-inline">\\(\tilde X=U\Sigma V^T\\)</span> be the SVD of <span class="math-inline">\\(\tilde X\\)</span>, and let <span class="math-inline">\\(\vec u&#95;i\\)</span> and <span class="math-inline">\\(\vec v&#95;i\\)</span> be the <span class="math-inline">\\(i\\)</span>th columns of <span class="math-inline">\\(U\\)</span> and <span class="math-inline">\\(V\\)</span>, respectively. We're given that

<div class="math-display">
$$
\sigma_1=6\qquad\qquad\sigma_2=2
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Express <span class="math-inline">\\(\tilde X(-4\vec v&#95;1+3\vec v&#95;2)\\)</span> as a linear combination of <span class="math-inline">\\(\vec u&#95;1\\)</span> and <span class="math-inline">\\(\vec u&#95;2\\)</span>.

<div class="math-display">
$$
\_\_\_\_\_\_\,\vec u_1+\_\_\_\_\_\_\,\vec u_2
$$
</div>

<details markdown="1"><summary>Solution</summary>

Recall that <span class="math-inline">\\(\tilde X\vec v&#95;i=\sigma&#95;i\vec u&#95;i\\)</span>. So,

<div class="math-display">
$$
\begin{align*}
\tilde X(-4\vec v_1+3\vec v_2)
&=-4\tilde X\vec v_1+3\tilde X\vec v_2\\\\
&=-4(\sigma_1\vec u_1)+3(\sigma_2\vec u_2)\\\\
&=-4(6\vec u_1)+3(2\vec u_2)\\\\
&=\boxed{-24\vec u_1+6\vec u_2}
\end{align*}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Let <span class="math-inline">\\(\tilde X&#95;1\\)</span> be the rank-1 approximation of <span class="math-inline">\\(\tilde X\\)</span> obtained from its SVD.

True or false: <span class="math-inline">\\(\vec v&#95;2\\)</span> is in <span class="math-inline">\\(\text{nullsp}(\tilde X&#95;1)\\)</span>. Justify your answer.
<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> True</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> False</span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> True</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> False</span></div>

**True.** The rank-1 approximation keeps only the first term in the outer product expansion, so <span class="math-inline">\\(\tilde X&#95;1=\sigma&#95;1\vec u&#95;1\vec v&#95;1^T\\)</span>. Since <span class="math-inline">\\(\vec v&#95;1\\)</span> and <span class="math-inline">\\(\vec v&#95;2\\)</span> are orthogonal,

<div class="math-display">
$$
\tilde X_1\vec v_2=6\vec u_1\underbrace{(\vec v_1^T\vec v_2)}_{0}=\vec 0
$$
</div>

 So <span class="math-inline">\\(\vec v&#95;2\in\text{nullsp}(\tilde X&#95;1)\\)</span>, even though <span class="math-inline">\\(\tilde X\vec v&#95;2=2\vec u&#95;2\neq\vec 0\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">3 pts</span> What proportion of the total variance in <span class="math-inline">\\(\tilde X\\)</span> does <span class="math-inline">\\(\text{PC}&#95;1\\)</span> explain?

<details markdown="1"><summary>Solution</summary>

The variance of <span class="math-inline">\\(\text{PC}&#95;i\\)</span> is <span class="math-inline">\\(\frac{\sigma&#95;i^2}{n}\\)</span>. Divide the variance of <span class="math-inline">\\(\text{PC}&#95;1\\)</span> by the sum of both variances. The common factor of <span class="math-inline">\\(\frac{1}{16}\\)</span> cancels.

<div class="math-display">
$$
\frac{6^2/16}{6^2/16+2^2/16}=\frac{36}{36+4}
=\frac{36}{40}=\boxed{\frac{9}{10}}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">3 pts</span> Suppose <span class="math-inline">\\(\vec v&#95;1=\dfrac{1}{\sqrt 2}\begin{bmatrix}1\\\\1\end{bmatrix}\\)</span>. Before centering, the mean scores on Quizzes 1 and 2 were 6 and 8, respectively. A new student scores 9 on Quiz 1 and 7 on Quiz 2. Find their value of the first principal component. <em>Hint: Don't forget to center first!</em>

<details markdown="1"><summary>Solution</summary>

Subtract the two quiz means, then take the dot product with <span class="math-inline">\\(\vec v&#95;1\\)</span>. The student is 3 points above the mean on Quiz 1 and 1 point below it on Quiz 2.

<div class="math-display">
$$
\begin{bmatrix}9-6\\\\7-8\end{bmatrix}\cdot
\left(\frac{1}{\sqrt 2}\begin{bmatrix}1\\\\1\end{bmatrix}\right)
=\frac{3(1)+(-1)(1)}{\sqrt 2}=\frac{2}{\sqrt 2}=\boxed{\sqrt 2}
$$
</div>

</details>

</div>
</div>

</div>

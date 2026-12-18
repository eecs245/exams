Let <span class="math-inline">\\(A\\)</span> be a <span class="math-inline">\\(d\times d\\)</span> matrix, where <span class="math-inline">\\(d\geq 2\\)</span>, and let <span class="math-inline">\\(f:\mathbb R^d\to\mathbb R\\)</span> be defined by

<div class="math-display">
$$
f(\vec x)=\log\left(1+\|A\vec x\|^2\right)
\qquad\text{(Here, }\log\text{ is the natural logarithm.)}
$$
</div>

 Which of the following is equal to <span class="math-inline">\\(\nabla f(\vec x)\\)</span> for **every** <span class="math-inline">\\(A\\)</span> and <span class="math-inline">\\(\vec x\\)</span>?

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(2A^TA\vec x\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{A^TA\vec x}{1+\|A\vec x\|^2}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{2A^TA\vec x}{1+\|A\vec x\|^2}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{2AA^T\vec x}{1+\|A\vec x\|^2}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{2A^TA\vec x}{(1+\|A\vec x\|^2)^2}\\)</span></span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(2A^TA\vec x\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{A^TA\vec x}{1+\|A\vec x\|^2}\\)</span></span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{2A^TA\vec x}{1+\|A\vec x\|^2}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{2AA^T\vec x}{1+\|A\vec x\|^2}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{2A^TA\vec x}{(1+\|A\vec x\|^2)^2}\\)</span></span></div>

Let's start with the expression inside the logarithm. Write the squared norm as a quadratic form.

<div class="math-display">
$$
\|A\vec x\|^2=(A\vec x)^T(A\vec x)=\vec x^T A^TA\vec x
$$
</div>

 Recall that <span class="math-inline">\\(\nabla(\vec x^TB\vec x)=(B+B^T)\vec x\\)</span>. Here <span class="math-inline">\\(B=A^TA\\)</span> is symmetric, so the gradient of <span class="math-inline">\\(1+\|A\vec x\|^2\\)</span> is <span class="math-inline">\\(2A^TA\vec x\\)</span>. By the chain rule,

<div class="math-display">
$$
\nabla f(\vec x)=\left(\frac{1}{1+\|A\vec x\|^2}\right)\left(2A^TA\vec x\right)
=\boxed{\frac{2A^TA\vec x}{1+\|A\vec x\|^2}}
$$
</div>

</details>

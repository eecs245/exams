Suppose <span class="math-inline">\\(\vec x\in\mathbb R^{10}\\)</span> is a vector with components <span class="math-inline">\\(x&#95;1,x&#95;2,\ldots,x&#95;{10}\\)</span> such that

<div class="math-display">
$$
x_1+x_2+\dots+x_{10}=12
\qquad\qquad
\|\vec x\|=6
$$
</div>

 How few **non-zero** components can <span class="math-inline">\\(\vec x\\)</span> have? Let's investigate! Let <span class="math-inline">\\(k\\)</span> be the number of non-zero components of <span class="math-inline">\\(\vec x\\)</span>. Define <span class="math-inline">\\(\vec v\in\mathbb R^{10}\\)</span> as follows:

<div class="math-display">
$$
v_i=\begin{cases}
1 & \text{if }x_i\neq 0\\\\
0 & \text{if }x_i=0
\end{cases}
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Find <span class="math-inline">\\(\vec x\cdot\vec v\\)</span> and <span class="math-inline">\\(\|\vec v\|\\)</span>. Give your answers in terms of <span class="math-inline">\\(k\\)</span> and/or constants.

<details markdown="1"><summary>Solution</summary>

What does multiplying <span class="math-inline">\\(x&#95;i\\)</span> by <span class="math-inline">\\(v&#95;i\\)</span> do? If <span class="math-inline">\\(x&#95;i\\)</span> is non-zero, we multiply it by 1. If <span class="math-inline">\\(x&#95;i\\)</span> is 0, we multiply it by 0, and the result is still 0. Either way, <span class="math-inline">\\(x&#95;iv&#95;i=x&#95;i\\)</span>. So,

<div class="math-display">
$$
\vec x\cdot\vec v=\sum_{i=1}^{10}x_iv_i=\sum_{i=1}^{10}x_i=\boxed{12}
$$
</div>

 Also, <span class="math-inline">\\(\vec v\\)</span> has exactly <span class="math-inline">\\(k\\)</span> ones and <span class="math-inline">\\(10-k\\)</span> zeros. Grouping like terms gives

<div class="math-display">
$$
\begin{align*}
\|\vec v\|&=\sqrt{v_1^2+\dots+v_{10}^2}\\\\
&=\sqrt{\underbrace{1^2+1^2+\dots+1^2}_{k\text{ ones}}+\underbrace{0^2+0^2+\dots+0^2}_{10-k\text{ zeros}}}\\\\
&=\sqrt{k\cdot 1^2+(10-k)\cdot 0^2}=\boxed{\sqrt{k}}
\end{align*}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">5 pts</span> Apply the Cauchy--Schwarz inequality to <span class="math-inline">\\(\vec x\\)</span> and <span class="math-inline">\\(\vec v\\)</span>. Then, fill in the blank with the largest possible integer that makes the statement true.

<span class="math-inline">\\(\vec x\\)</span> must have at least   <span class="math-inline">\\(\&#95;\&#95;\&#95;\&#95;\&#95;\&#95;\\)</span>   non-zero components.

<details markdown="1"><summary>Solution</summary>

The Cauchy--Schwarz inequality tells us that

<div class="math-display">
$$
|\vec x\cdot\vec v|\leq \|\vec x\|\|\vec v\|
$$
</div>

 This is exactly why we picked <span class="math-inline">\\(\vec v\\)</span> the way we did. Its length depends on how many non-zero components <span class="math-inline">\\(\vec x\\)</span> has, and its dot product with <span class="math-inline">\\(\vec x\\)</span> is the sum we're given. Substituting the results from part (a) gives

<div class="math-display">
$$
12\leq 6\sqrt{k}\quad\Longrightarrow\quad 2\leq \sqrt{k}
\quad\Longrightarrow\quad \boxed{k\geq 4}
$$
</div>

 Though it wasn't necessary to answer the question, let's verify that there actually exists an <span class="math-inline">\\(\vec x\\)</span> with just four non-zero components that satisfies the constraints in the problem.

Can we actually get away with just four non-zero components? For equality in Cauchy--Schwarz, we'd like <span class="math-inline">\\(\vec x\\)</span> to be a scalar multiple of <span class="math-inline">\\(\vec v\\)</span>. That means all four non-zero components should be equal. To get a sum of 12, make each one <span class="math-inline">\\(\frac{12}{4}=3\\)</span>.

Sure enough, if the first four components are 3 and the remaining six are 0, then

<div class="math-display">
$$
x_1+\dots+x_{10}=4\cdot 3=12\qquad\qquad
\|\vec x\|=\sqrt{4\cdot 3^2}=6
$$
</div>

 So 4 works, and we can't replace it with a larger integer.
</details>

</div>
</div>

</div>

Consider the function <span class="math-inline">\\(f:\mathbb R^2\to\mathbb R\\)</span> defined by <span class="math-inline">\\(f(\vec x)=(x&#95;1x&#95;2-1)^2\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">1 pt</span> True or false: <span class="math-inline">\\(f\\)</span> is convex. <em>Hint: Consider <span class="math-inline">\\(\begin{bmatrix}1\\\\1\end{bmatrix}\\)</span>, <span class="math-inline">\\(\begin{bmatrix}-1\\\\-1\end{bmatrix}\\)</span>, and their midpoint.</em>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> True</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> False</span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> True</span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> False</span></div>

**False.** If <span class="math-inline">\\(f\\)</span> were convex, its value at the midpoint of the two points would be at most the average of its values at the two points. We'd need

<div class="math-display">
$$
f\left(\frac12\begin{bmatrix}1\\\\1\end{bmatrix}
+\frac12\begin{bmatrix}-1\\\\-1\end{bmatrix}\right)
\leq \frac12 f\left(\begin{bmatrix}1\\\\1\end{bmatrix}\right)
+\frac12 f\left(\begin{bmatrix}-1\\\\-1\end{bmatrix}\right)
$$
</div>

 The midpoint is <span class="math-inline">\\(\vec 0\\)</span>, and at both endpoints <span class="math-inline">\\(x&#95;1x&#95;2=1\\)</span>. Plugging in gives

<div class="math-display">
$$
(0-1)^2\leq \frac12(1-1)^2+\frac12(1-1)^2
\quad\Longleftrightarrow\quad 1\leq 0
$$
</div>

 This inequality is false, so <span class="math-inline">\\(f\\)</span> isn't convex.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">3 pts</span> Find the gradient of <span class="math-inline">\\(f\\)</span>.

<details markdown="1"><summary>Solution</summary>

When taking the partial derivative with respect to <span class="math-inline">\\(x&#95;1\\)</span>, we treat <span class="math-inline">\\(x&#95;2\\)</span> as a constant, so the derivative of <span class="math-inline">\\(x&#95;1x&#95;2-1\\)</span> is <span class="math-inline">\\(x&#95;2\\)</span>. The roles reverse for <span class="math-inline">\\(x&#95;2\\)</span>. Applying the chain rule gives

<div class="math-display">
$$
\frac{\partial f}{\partial x_1}=2(x_1x_2-1)x_2
\qquad
\frac{\partial f}{\partial x_2}=2(x_1x_2-1)x_1
$$
</div>

 Stacking the two partial derivatives gives

<div class="math-display">
$$
\boxed{\nabla f(\vec x)=2(x_1x_2-1)\begin{bmatrix}x_2\\\\x_1\end{bmatrix}}
$$
</div>

</details>

Recall that <span class="math-inline">\\(f(\vec x)=(x&#95;1x&#95;2-1)^2\\)</span>.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">3 pts</span> We run gradient descent on <span class="math-inline">\\(f\\)</span> with learning rate <span class="math-inline">\\(\alpha\\)</span> and initial guess <span class="math-inline">\\(\vec x^{(0)}=\begin{bmatrix}k\\\\-k\end{bmatrix}\\)</span>. Which of the following is equal to <span class="math-inline">\\(\vec x^{(1)}\\)</span> for **all** <span class="math-inline">\\(k\in\mathbb R\\)</span> and <span class="math-inline">\\(\alpha&gt;0\\)</span>?

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\big(k+2\alpha k(k^2+1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\big(k-2\alpha k(k^2-1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span></span></div>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\big(k-2\alpha k(k^2+1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\big(k-\alpha k(k^2+1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span></span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\big(k+2\alpha k(k^2+1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\big(k-2\alpha k(k^2-1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span></span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> <span class="math-inline">\\(\big(k-2\alpha k(k^2+1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\big(k-\alpha k(k^2+1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span></span></div>

Plug <span class="math-inline">\\(x&#95;1=k\\)</span> and <span class="math-inline">\\(x&#95;2=-k\\)</span> into the gradient from part (b).

<div class="math-display">
$$
\begin{align*}
\nabla f(\vec x^{(0)})
&=2(-k^2-1)\begin{bmatrix}-k\\\\k\end{bmatrix}\\\\
&=-2(k^2+1)(-k)\begin{bmatrix}1\\\\-1\end{bmatrix}
=2k(k^2+1)\begin{bmatrix}1\\\\-1\end{bmatrix}
\end{align*}
$$
</div>

Now we take one step of gradient descent.

<div class="math-display">
$$
\begin{align*}
\vec x^{(1)}
&=\vec x^{(0)}-\alpha\nabla f(\vec x^{(0)})\\\\
&=k\begin{bmatrix}1\\\\-1\end{bmatrix}-2\alpha k(k^2+1)\begin{bmatrix}1\\\\-1\end{bmatrix}\\\\
&=\boxed{\big(k-2\alpha k(k^2+1)\big)\begin{bmatrix}1\\\\-1\end{bmatrix}}
\end{align*}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">2 pts</span> Starting at <span class="math-inline">\\(\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span>, gradient descent can reach <span class="math-inline">\\(f(\vec x)=0\\)</span> for some <span class="math-inline">\\(\alpha&gt;0\\)</span>.

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> True</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> False</span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> True</span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> False</span></div>

Now, think back to part (c). We start at <span class="math-inline">\\(\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span>, so our next guess is a scalar multiple of <span class="math-inline">\\(\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span>. Applying part (c) again tells us that the following guess is also a scalar multiple of <span class="math-inline">\\(\begin{bmatrix}1\\\\-1\end{bmatrix}\\)</span>, as are all future guesses. The scalar <span class="math-inline">\\(k\\)</span> can change, but the two components are always opposites. So their product is <span class="math-inline">\\(k(-k)=-k^2\leq 0\\)</span>. It can never equal <span class="math-inline">\\(1\\)</span>.

![image](imgs/tikz-0facd0a9f15d.svg)

The line containing the gradient descent guesses never intersects the dashed curve <span class="math-inline">\\(x&#95;1x&#95;2=1\\)</span> (which is where <span class="math-inline">\\(f(\vec x)\\)</span> is minimized).
</details>

</div>
</div>

</div>

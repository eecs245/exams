Consider the subspace <span class="math-inline">\\(S=\text{span}(\lbrace \vec s&#95;1,\vec s&#95;2\rbrace )\\)</span>, where

<div class="math-display">
$$
\vec s_1=\begin{bmatrix}1\\\\0\\\\1\\\\2\end{bmatrix},
\qquad
\vec s_2=\begin{bmatrix}0\\\\1\\\\1\\\\-1\end{bmatrix}
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">3 pts</span> What is the projection of <span class="math-inline">\\(\vec s&#95;1\\)</span> onto <span class="math-inline">\\(\vec s&#95;2\\)</span>?

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\vec 0\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(-\vec s&#95;2\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(-\dfrac{1}{6}\vec s&#95;1\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(-\dfrac{1}{3}\vec s&#95;2\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{1}{3}\vec s&#95;2\\)</span></span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\vec 0\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(-\vec s&#95;2\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(-\dfrac{1}{6}\vec s&#95;1\\)</span></span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> <span class="math-inline">\\(-\dfrac{1}{3}\vec s&#95;2\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(\dfrac{1}{3}\vec s&#95;2\\)</span></span></div>

The projection of <span class="math-inline">\\(\vec s&#95;1\\)</span> onto <span class="math-inline">\\(\vec s&#95;2\\)</span> has to be a scalar multiple of <span class="math-inline">\\(\vec s&#95;2\\)</span>. To find the scalar, we compute

<div class="math-display">
$$
\begin{align*}
\vec s_1\cdot\vec s_2&=1(0)+0(1)+1(1)+2(-1)=-1\\\\
\vec s_2\cdot\vec s_2&=0^2+1^2+1^2+(-1)^2=3
\end{align*}
$$
</div>

So the projection is

<div class="math-display">
$$
\frac{\vec s_1\cdot\vec s_2}{\vec s_2\cdot\vec s_2}\vec s_2
=\boxed{-\frac{1}{3}\vec s_2}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Suppose <span class="math-inline">\\(\vec u\in S\\)</span>. The first two components of <span class="math-inline">\\(\vec u\\)</span> are 3 and 2, respectively. Find <span class="math-inline">\\(a\\)</span> and <span class="math-inline">\\(b\\)</span>, the last two components of <span class="math-inline">\\(\vec u\\)</span>.

<div class="math-display">
$$
\vec u=\begin{bmatrix}3\\\\2\\\\a\\\\b\end{bmatrix}
$$
</div>

<details markdown="1"><summary>Solution</summary>

Since <span class="math-inline">\\(\vec u\in S\\)</span>, we can write <span class="math-inline">\\(\vec u=c&#95;1\vec s&#95;1+c&#95;2\vec s&#95;2\\)</span> for some scalars <span class="math-inline">\\(c&#95;1\\)</span> and <span class="math-inline">\\(c&#95;2\\)</span>. Let's see what this linear combination looks like.

<div class="math-display">
$$
\begin{bmatrix}3\\\\2\\\\a\\\\b\end{bmatrix}
=c_1\begin{bmatrix}1\\\\0\\\\1\\\\2\end{bmatrix}
+c_2\begin{bmatrix}0\\\\1\\\\1\\\\-1\end{bmatrix}
=\begin{bmatrix}c_1\\\\c_2\\\\c_1+c_2\\\\2c_1-c_2\end{bmatrix}
$$
</div>

 Only <span class="math-inline">\\(\vec s&#95;1\\)</span> contributes to the first component, and only <span class="math-inline">\\(\vec s&#95;2\\)</span> contributes to the second. So we can read off <span class="math-inline">\\(c&#95;1=3\\)</span> and <span class="math-inline">\\(c&#95;2=2\\)</span> right away! The last two components are then

<div class="math-display">
$$
a=3+2=\boxed{5}\qquad\qquad b=2(3)-2=\boxed{4}
$$
</div>

</details>

</div>
</div>

</div>

Consider the plane in <span class="math-inline">\\(\mathbb R^3\\)</span> given by the equation <span class="math-inline">\\(z=x+y\\)</span>.

Suppose <span class="math-inline">\\(T:\mathbb R^3\to\mathbb R^3\\)</span> is a linear transformation that leaves the first two components of its input alone and sets the third component so that the output is on the plane. For instance,

<div class="math-display">
$$
T\left(\begin{bmatrix}4\\\\-1\\\\7\end{bmatrix}\right)=\begin{bmatrix}4\\\\-1\\\\3\end{bmatrix}
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">2 pts</span> Find the matrix <span class="math-inline">\\(A\\)</span> such that <span class="math-inline">\\(T(\vec x)=A\vec x\\)</span> for all <span class="math-inline">\\(\vec x\in\mathbb R^3\\)</span>.

<details markdown="1"><summary>Solution</summary>

For an input with components <span class="math-inline">\\(x\\)</span>, <span class="math-inline">\\(y\\)</span>, and <span class="math-inline">\\(z\\)</span>, the first two components of the output are <span class="math-inline">\\(x\\)</span> and <span class="math-inline">\\(y\\)</span>. To land on the plane, the third component has to be <span class="math-inline">\\(x+y\\)</span>. So,

<div class="math-display">
$$
T\left(\begin{bmatrix}x\\\\y\\\\z\end{bmatrix}\right)
=\begin{bmatrix}x\\\\y\\\\x+y\end{bmatrix}
=\underbrace{\begin{bmatrix}1&0&0\\\\0&1&0\\\\1&1&0\end{bmatrix}}_{A}
\begin{bmatrix}x\\\\y\\\\z\end{bmatrix}
$$
</div>

 The last column of <span class="math-inline">\\(A\\)</span> is all zeros since changing <span class="math-inline">\\(z\\)</span> doesn't change the output.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">1 pt</span> Find the rank of <span class="math-inline">\\(A\\)</span>. <span class="math-inline">\\(\text{rank}(A)=\&#95;\&#95;\&#95;\&#95;\&#95;\&#95;\\)</span>

<details markdown="1"><summary>Solution</summary>

The first two columns are linearly independent, and the third is <span class="math-inline">\\(\vec 0\\)</span>. So the column space is two-dimensional, just as we'd expect since it's the plane <span class="math-inline">\\(z=x+y\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Give **one** basis for each of the following subspaces. (i) <span class="math-inline">\\(\text{nullsp}(A)\\)</span>(ii) <span class="math-inline">\\(\text{nullsp}(A^T)\\)</span>

<details markdown="1"><summary>Solution</summary>

<span class="math-inline">\\(A\\)</span> and <span class="math-inline">\\(A^T\\)</span> are both <span class="math-inline">\\(3\times 3\\)</span> and both have rank 2. By the Rank--Nullity Theorem, each null space has dimension <span class="math-inline">\\(3-2=1\\)</span>, so each basis needs just **one** non-zero vector.

What linear combination of the columns of each matrix gives <span class="math-inline">\\(\vec 0\\)</span>?

<ol class="roman">
<li markdown="1">
The last column of <span class="math-inline">\\(A\\)</span> is already the zero vector, so we can use just that column.

<div class="math-display">
$$
A\begin{bmatrix}0\\\\0\\\\1\end{bmatrix}=\vec 0
    \qquad\Longrightarrow\qquad
    \boxed{\left\{\begin{bmatrix}0\\\\0\\\\1\end{bmatrix}\right\}}
    \text{ is a basis for }\text{nullsp}(A)
$$
</div>
</li>
<li markdown="1">
The first two columns of <span class="math-inline">\\(A^T\\)</span> add up to the third. So,

<div class="math-display">
$$
A^T=\begin{bmatrix}1&0&1\\\\0&1&1\\\\0&0&0\end{bmatrix}
    \qquad
    \begin{bmatrix}1\\\\0\\\\0\end{bmatrix}
    +\begin{bmatrix}0\\\\1\\\\0\end{bmatrix}
    -\begin{bmatrix}1\\\\1\\\\0\end{bmatrix}=\vec 0
$$
</div>

 The coefficients of this linear combination are 1, 1, and <span class="math-inline">\\(-1\\)</span>. Hence,

<div class="math-display">
$$
A^T\begin{bmatrix}1\\\\1\\\\-1\end{bmatrix}=\vec 0
    \qquad\Longrightarrow\qquad
    \boxed{\left\{\begin{bmatrix}1\\\\1\\\\-1\end{bmatrix}\right\}}
    \text{ is a basis for }\text{nullsp}(A^T)
$$
</div>
</li>
</ol>

</details>

Recall that the plane in <span class="math-inline">\\(\mathbb R^3\\)</span> is given by <span class="math-inline">\\(z=x+y\\)</span>. The linear transformation <span class="math-inline">\\(T\\)</span> leaves the first two components of its input alone and sets the third component so that the output is on the plane.

<div class="math-display">
$$
T(\vec x)=A\vec x
\qquad\qquad
T\left(\begin{bmatrix}4\\\\-1\\\\7\end{bmatrix}\right)=\begin{bmatrix}4\\\\-1\\\\3\end{bmatrix}
$$
</div>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">2 pts</span> Identify whether each statement is true or false.

<ol class="roman">
<li markdown="1">
(1 pt) <span class="math-inline">\\(A^2=A\\)</span>.
<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> True</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> False</span></div>
</li>
<li markdown="1">
(1 pt) <span class="math-inline">\\(A^TA\\)</span> is invertible.
<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> True</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> False</span></div>
</li>
</ol>

<details markdown="1"><summary>Solution</summary>


<ol class="roman">
<li markdown="1">
**True.** After we apply <span class="math-inline">\\(T\\)</span> once, the third component is already the sum of the first two. What happens if we apply <span class="math-inline">\\(T\\)</span> again? Nothing changes! So <span class="math-inline">\\(A^2\vec x=A\vec x\\)</span> for every <span class="math-inline">\\(\vec x\\)</span>, which means <span class="math-inline">\\(A^2=A\\)</span>.
</li>
<li markdown="1">
**False.** From part (c), we know that <span class="math-inline">\\(A\vec e&#95;3=\vec 0\\)</span>, where <span class="math-inline">\\(\vec e&#95;3\\)</span> is the third standard basis vector. Then

<div class="math-display">
$$
A^TA\vec e_3=A^T(A\vec e_3)=A^T\vec 0=\vec 0
$$
</div>

 Since <span class="math-inline">\\(A^TA\\)</span> sends a non-zero vector to <span class="math-inline">\\(\vec 0\\)</span>, it can't be invertible.
</li>
</ol>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">e)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">5 pts</span> Show that the following statement is false:

> *For every <span class="math-inline">\\(\vec x\in\mathbb R^3\\)</span>, <span class="math-inline">\\(A\vec x\\)</span> is the orthogonal projection of <span class="math-inline">\\(\vec x\\)</span> onto the plane.*

You may do so by providing a counterexample or by making an argument about orthogonality.

<em>Hint: In the example above, if <span class="math-inline">\\(A\vec x\\)</span> were the orthogonal projection of <span class="math-inline">\\(\vec x\\)</span> onto the plane, what would <span class="math-inline">\\(\vec x-A\vec x\\)</span> have to be orthogonal to?</em>

<details markdown="1"><summary>Solution</summary>

If <span class="math-inline">\\(A\vec x\\)</span> were the orthogonal projection of <span class="math-inline">\\(\vec x\\)</span> onto the plane, the error vector <span class="math-inline">\\(\vec x-A\vec x\\)</span> would be orthogonal to **every** vector in the plane. In particular, it would be orthogonal to <span class="math-inline">\\(A\vec x\\)</span> itself!

Let's use the example in the question. The error vector is

<div class="math-display">
$$
\vec x-A\vec x
=\begin{bmatrix}4\\\\-1\\\\7\end{bmatrix}-\begin{bmatrix}4\\\\-1\\\\3\end{bmatrix}
=\begin{bmatrix}0\\\\0\\\\4\end{bmatrix}
$$
</div>

 Taking the dot product with <span class="math-inline">\\(A\vec x\\)</span> gives

<div class="math-display">
$$
(\vec x-A\vec x)\cdot A\vec x
=\begin{bmatrix}0\\\\0\\\\4\end{bmatrix}\cdot\begin{bmatrix}4\\\\-1\\\\3\end{bmatrix}
=0(4)+0(-1)+4(3)=12\neq 0
$$
</div>

 So the statement is **false**.

Geometrically, <span class="math-inline">\\(T\\)</span> only changes the third coordinate. An *orthogonal* projection would move the point along a normal to the plane. From <span class="math-inline">\\(x+y-z=0\\)</span>, we see that a normal is <span class="math-inline">\\(\begin{bmatrix}1\\\\1\\\\-1\end{bmatrix}\\)</span>, so moving along it changes all three coordinates.
</details>

</div>
</div>

</div>

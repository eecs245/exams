We'd like to predict the price <span class="math-inline">\\(y&#95;i\\)</span>, in dollars, of latte <span class="math-inline">\\(i\\)</span> at a coffee shop in Ann Arbor.

<span class="math-inline">\\(\texttt{oat}&#95;i\\)</span> is 1 if latte <span class="math-inline">\\(i\\)</span> is made with oat milk and 0 otherwise.

<div class="math-display">
$$
\begin{array}{c|cc|c}
  i&\texttt{size}_i&\texttt{oat}_i&y_i\\\\\hline
  1&\text{small}&0&3\\\\
  2&\text{small}&1&5\\\\
  3&\text{large}&1&7\\\\
  4&\text{large}&0&5
  \end{array}
$$
</div>

First, we use **only** `size`. We one-hot encode it, keep both categories, and minimize MSE.

<div class="math-display">
$$
h(\vec x_i)=w_0+w_1\cdot\texttt{small}_i+w_2\cdot\texttt{large}_i
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Write the design matrix <span class="math-inline">\\(X\\)</span>.

<details markdown="1"><summary>Solution</summary>

The columns correspond to the intercept, `small`, and `large`, respectively. The first two lattes are small and the last two are large, so

<div class="math-display">
$$
\boxed{X=\begin{bmatrix}1&1&0\\\\1&1&0\\\\1&0&1\\\\1&0&1\end{bmatrix}}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Find the vector of predictions <span class="math-inline">\\(\vec p\\)</span>.

<em>Hint: Can two lattes of the same size have different predictions? Think of the constant model.</em>

<details markdown="1"><summary>Solution</summary>

Both small lattes get the prediction <span class="math-inline">\\(w&#95;0+w&#95;1\\)</span> and both large lattes get <span class="math-inline">\\(w&#95;0+w&#95;2\\)</span>. We can choose these independently by setting <span class="math-inline">\\(w&#95;0=0\\)</span> and picking <span class="math-inline">\\(w&#95;1\\)</span> and <span class="math-inline">\\(w&#95;2\\)</span> however we like. So we're really fitting **two constant models**! For squared loss, the best constant prediction in each group is its mean.

<div class="math-display">
$$
\begin{aligned}
\text{Small}\quad &\frac{3+5}{2}=4\\\\
\text{Large}\quad &\frac{7+5}{2}=6
\end{aligned}
\qquad\Longrightarrow\qquad
\boxed{\vec p=\begin{bmatrix}4\\\\4\\\\6\\\\6\end{bmatrix}}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Now, we add `oat`. Give **one** parameter vector <span class="math-inline">\\(\vec w^{\ast}&#95;{\text{new}}\\)</span> that **predicts all four prices exactly**.

<div class="math-display">
$$
h(\vec x_i)=w_0+w_1\cdot\texttt{small}_i+w_2\cdot\texttt{large}_i+w_3\cdot\texttt{oat}_i
$$
</div>

<details markdown="1"><summary>Solution</summary>

Pick <span class="math-inline">\\(w&#95;0=0\\)</span>. Without oat milk, the two sizes cost 3 dollars and 5 dollars, so <span class="math-inline">\\(w&#95;1=3\\)</span> and <span class="math-inline">\\(w&#95;2=5\\)</span>. Oat milk adds 2 dollars to either price, so <span class="math-inline">\\(w&#95;3=2\\)</span>.

<div class="math-display">
$$
\boxed{\vec w^*_{\text{new}}=\begin{bmatrix}0\\\\3\\\\5\\\\2\end{bmatrix}}
\qquad
X=\begin{bmatrix}1&1&0&0\\\\1&1&0&1\\\\1&0&1&1\\\\1&0&1&0\end{bmatrix}
$$
</div>

 This isn't the only solution! Column 1 is the sum of columns 2 and 3, and the last three columns are independent. So <span class="math-inline">\\(\text{rank}(X)=3\\)</span> and <span class="math-inline">\\(\dim(\text{nullsp}(X))=4-3=1\\)</span>. This gives us infinitely many solutions!

Adding <span class="math-inline">\\(\vec v\\)</span> preserves all predictions exactly when <span class="math-inline">\\(X\vec v=\vec 0\\)</span>. Using the column relationship above,

<div class="math-display">
$$
\text{nullsp}(X)=\text{span}\left\{\begin{bmatrix}1\\\\-1\\\\-1\\\\0\end{bmatrix}\right\}
\quad\Longrightarrow\quad
\vec w^*_{\text{new}}=\begin{bmatrix}0\\\\3\\\\5\\\\2\end{bmatrix}+t\begin{bmatrix}1\\\\-1\\\\-1\\\\0\end{bmatrix}
=\begin{bmatrix}t\\\\3-t\\\\5-t\\\\2\end{bmatrix},\quad t\in\mathbb R
$$
</div>

</details>

</div>
</div>

</div>

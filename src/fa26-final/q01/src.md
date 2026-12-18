Consider a dataset of four values <span class="math-inline">\\(y&#95;1,y&#95;2,y&#95;3,y&#95;4\\)</span>, sorted in non-decreasing order:

<div class="math-display">
$$
y_1\leq y_2\leq y_3\leq y_4
$$
</div>

 Suppose we know the following about the constant model <span class="math-inline">\\(h(x&#95;i)=w\\)</span>:

-   The smallest possible mean absolute error is 3.

-   The set of **all** values of <span class="math-inline">\\(w\\)</span> that minimize mean absolute error is the interval <span class="math-inline">\\([4,7]\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">2 pts</span> Find <span class="math-inline">\\(y&#95;2\\)</span> and <span class="math-inline">\\(y&#95;3\\)</span>.

<div class="math-display">
$$
y_2=\_\_\_\_\_\_\qquad y_3=\_\_\_\_\_\_
$$
</div>

<details markdown="1"><summary>Solution</summary>

Recall that the median minimizes mean absolute error. With four sorted values, the set of **all** minimizers is the entire interval between the two middle values, <span class="math-inline">\\([y&#95;2,y&#95;3]\\)</span>. We're told this interval is <span class="math-inline">\\([4,7]\\)</span>, so <span class="math-inline">\\(\boxed{y&#95;2=4}\\)</span> and <span class="math-inline">\\(\boxed{y&#95;3=7}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Find <span class="math-inline">\\(y&#95;4-y&#95;1\\)</span>, the difference between the largest and smallest values.

<details markdown="1"><summary>Solution</summary>

Any <span class="math-inline">\\(w\\)</span> in <span class="math-inline">\\([4,7]\\)</span> gives us a mean absolute error of 3. Let's pick <span class="math-inline">\\(w=4\\)</span> so one of the four absolute errors is 0.

<div class="math-display">
$$
\begin{align*}
3&=\frac{1}{4}\big(|y_1-4|+|4-4|+|7-4|+|y_4-4|\big)\\\\
12&=(4-y_1)+0+3+(y_4-4)\\\\
12&=3+y_4-y_1
\end{align*}
$$
</div>

Here we used <span class="math-inline">\\(y&#95;1\leq 4\leq y&#95;4\\)</span>. So, <span class="math-inline">\\(\boxed{y&#95;4-y&#95;1=9}\\)</span>.

Just to illustrate, we'd get the same answer if we computed the mean absolute error from <span class="math-inline">\\(w=5\\)</span> (which is also a minimizer):

<div class="math-display">
$$
\begin{align*}
3&=\frac{1}{4}\big(|y_1-5|+|4-5|+|7-5|+|y_4-5|\big)\\\\
12&=(5-y_1)+1+2+(y_4-5)\\\\
12&=3+y_4-y_1\qquad\Longrightarrow\qquad \boxed{y_4-y_1=9}
\end{align*}
$$
</div>

In both cases, the distances from <span class="math-inline">\\(w\\)</span> to <span class="math-inline">\\(y&#95;1\\)</span> and <span class="math-inline">\\(y&#95;4\\)</span> add up to <span class="math-inline">\\(y&#95;4-y&#95;1\\)</span>. That's why we can find the difference without knowing either value!
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> Now, also suppose <span class="math-inline">\\(w=6\\)</span> minimizes mean **squared** error on this dataset. Find <span class="math-inline">\\(y&#95;4\\)</span>.

<details markdown="1"><summary>Solution</summary>

The constant prediction that minimizes mean **squared** error is the mean. So,

<div class="math-display">
$$
6=\frac{y_1+4+7+y_4}{4}
\quad\Longrightarrow\quad y_1+y_4=24-11=13
$$
</div>

 Adding the equation from part (b) eliminates <span class="math-inline">\\(y&#95;1\\)</span>.

<div class="math-display">
$$
(y_1+y_4)+(y_4-y_1)=13+9
\quad\Longrightarrow\quad 2y_4=22
\quad\Longrightarrow\quad \boxed{y_4=11}
$$
</div>

 As a check, the four values are <span class="math-inline">\\(2,4,7,11\\)</span>. Their mean is 6, and predicting 4 gives a mean absolute error of <span class="math-inline">\\(\frac{2+0+3+7}{4}=3\\)</span>.
</details>

</div>
</div>

</div>

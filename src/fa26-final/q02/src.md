Consider a dataset of <span class="math-inline">\\(n\\)</span> points, <span class="math-inline">\\((x&#95;1,y&#95;1),\ldots,(x&#95;n,y&#95;n)\\)</span>. The mean and standard deviation of the <span class="math-inline">\\(x\\)</span>-values are 0 and 1, respectively. That is,

<div class="math-display">
$$
\bar x=0\qquad\qquad\sigma_x=\sqrt{\frac{1}{n}\sum_{i=1}^n (x_i-\bar x)^2}=1
$$
</div>

 The line that minimizes mean squared error (MSE) is <span class="math-inline">\\(h(x&#95;i)=2+3x&#95;i\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">6 pts</span> Find the following quantities. Give your answers as numbers with no variables.

<div class="math-display">
$$
\bar y=\_\_\_\_\_\_\qquad\qquad\qquad
\frac{1}{n}\sum_{i=1}^n x_i^2=\_\_\_\_\_\_
$$
</div>

<details markdown="1"><summary>Solution</summary>

The regression line passes through <span class="math-inline">\\((\bar x,\bar y)\\)</span>, so <span class="math-inline">\\(\bar y=h(\bar x)=2+3(0)=\boxed{2}\\)</span>.

For the second quantity, let's start with the standard deviation we're given.

<div class="math-display">
$$
\sigma_x=\sqrt{\frac{1}{n}\sum_{i=1}^n (x_i-\bar x)^2}=1
$$
</div>

 Plugging in <span class="math-inline">\\(\bar x=0\\)</span> and squaring both sides gives

<div class="math-display">
$$
\sqrt{\frac{1}{n}\sum_{i=1}^n (x_i-0)^2}=1
\quad\Longrightarrow\quad
\frac{1}{n}\sum_{i=1}^n x_i^2=1^2=\boxed{1}
$$
</div>

</details>

Now, we move each point **halfway** to the regression line. We replace <span class="math-inline">\\((x&#95;i,y&#95;i)\\)</span> with <span class="math-inline">\\((x&#95;i,z&#95;i)\\)</span>, where

<div class="math-display">
$$
z_i=\frac{y_i+h(x_i)}{2}
$$
</div>

 For instance, if <span class="math-inline">\\((-1,3)\\)</span> was in the original dataset, we'd replace it with <span class="math-inline">\\((-1,1)\\)</span>.

It turns out that the line <span class="math-inline">\\(g\\)</span> that minimizes MSE on the new dataset is **the same line as before**! That is, <span class="math-inline">\\(g(x&#95;i)=h(x&#95;i)=2+3x&#95;i\\)</span>.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">4 pts</span> The MSE of <span class="math-inline">\\(h\\)</span> on the original dataset is 20. Find the MSE of <span class="math-inline">\\(g\\)</span> on the new dataset.

<em>Hint: How does <span class="math-inline">\\(z&#95;i-g(x&#95;i)\\)</span> compare to <span class="math-inline">\\(y&#95;i-h(x&#95;i)\\)</span>?</em>

<details markdown="1"><summary>Solution</summary>

The prediction stays put, so moving halfway to it cuts each error in half.

<div class="math-display">
$$
z_i-g(x_i)=\frac{y_i+h(x_i)}2-h(x_i)=\frac{y_i-h(x_i)}2
$$
</div>

 When we **square** the errors, the factor of <span class="math-inline">\\(\frac12\\)</span> becomes <span class="math-inline">\\(\frac14\\)</span>. So,

<div class="math-display">
$$
\frac1n\sum_{i=1}^n\big(z_i-g(x_i)\big)^2
=\frac14\cdot\frac1n\sum_{i=1}^n\big(y_i-h(x_i)\big)^2
=\frac14\cdot20=\boxed{5}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
<span class="badge badge-points">2 pts</span> Let <span class="math-inline">\\(r\\)</span> be the correlation between <span class="math-inline">\\(x\\)</span> and <span class="math-inline">\\(y\\)</span>, and <span class="math-inline">\\(r'\\)</span> the correlation between <span class="math-inline">\\(x\\)</span> and <span class="math-inline">\\(z\\)</span>. Given the information in part (b), which of the following is true?

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(r'&lt;r\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(r'=r\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(r'&gt;r\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> Impossible to tell</span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options" markdown="span"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(r'&lt;r\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> <span class="math-inline">\\(r'=r\\)</span></span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> <span class="math-inline">\\(r'&gt;r\\)</span></span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> Impossible to tell</span></div>

**We intended for you to answer this one intuitively, without using a formula!** The points are now more tightly clustered around the same upward-sloping line. So the correlation gets closer to 1, i.e., <span class="math-inline">\\(\boxed{r'&gt;r}\\)</span>.

Here's what this looks like for one possible dataset. The two plots use the same scale. In blue, we've highlighted the point <span class="math-inline">\\((-1,3)\\)</span> from the example and its new location, <span class="math-inline">\\((-1,1)\\)</span>.

![image](imgs/tikz-539bd98653c1.svg)

If you'd like to see why this works algebraically, recall two relationships from Chapter 2.5 of the notes.

<div class="math-display">
$$
w_1^*=r\frac{\sigma_y}{\sigma_x}\qquad\qquad
\text{minimum MSE}=\sigma_y^2(1-r^2)
$$
</div>

 Both regression lines have slope 3, and <span class="math-inline">\\(\sigma&#95;x=1\\)</span>. So the first relationship tells us that

<div class="math-display">
$$
3=r\frac{\sigma_y}{1}=r\sigma_y\qquad\qquad 3=r'\frac{\sigma_z}{1}=r'\sigma_z
$$
</div>

 From part (b), the MSEs are 20 and 5, respectively. Substituting into the second relationship gives

<div class="math-display">
$$
\begin{align*}
20&=(1-r^2)\sigma_y^2=\sigma_y^2-(r\sigma_y)^2=\sigma_y^2-3^2 &&\Longrightarrow\quad \sigma_y^2=29\\\\
5&=(1-(r')^2)\sigma_z^2=\sigma_z^2-(r'\sigma_z)^2=\sigma_z^2-3^2 &&\Longrightarrow\quad \sigma_z^2=14
\end{align*}
$$
</div>

Solving for the two correlations gives

<div class="math-display">
$$
r'=\frac{3}{\sigma_z}=\frac{3}{\sqrt{14}}>\frac{3}{\sqrt{29}}=\frac{3}{\sigma_y}=r
$$
</div>

</details>

</div>
</div>

</div>
